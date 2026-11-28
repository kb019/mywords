#!/usr/bin/env python3
"""Scan a draft for AI tells.

Usage:
    python3 scripts/ai_tell_check.py draft.txt
    cat draft.txt | python3 scripts/ai_tell_check.py -
    python3 scripts/ai_tell_check.py draft.txt --profile path/to/voice.md
    python3 scripts/ai_tell_check.py draft.txt --json

Words listed under "Words they use" in the voice profile are never flagged.
"""

import argparse
import json
import os
import re
import statistics
import sys
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
WORDS_FILE = SKILL_DIR / "ai-tells" / "words.md"
# Claude Code and Codex keep separate voices.
PROFILE_DIRS = {
    "claude": Path(".claude") / "mywords",
    "codex": Path(".codex") / "mywords",
}


def find_profile(name="default", agent="claude"):
    """Same lookup order as find_profile.sh: project first, then home."""
    base = PROFILE_DIRS.get(agent, PROFILE_DIRS["claude"])
    rel = base / ("voice.md" if name == "default" else f"voice.{name}.md")
    here = Path.cwd().resolve()
    for folder in [here, *here.parents]:
        candidate = folder / rel
        if candidate.is_file():
            return candidate
    home = Path.home() / rel
    return home if home.is_file() else None


def load_ai_terms(path=WORDS_FILE):
    """Read every '- term' bullet from ai-tells/words.md."""
    terms = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.startswith("- "):
            continue
        term = line[2:].split(" — ")[0].strip().strip("`").lower()
        if re.search(r"[a-z]", term):
            terms.append(term)
    return terms


def term_regex(term):
    """Turn a term into a regex. '*' matches the rest of a word."""
    body = re.escape(term).replace(r"\*", r"\w*").replace(r"\ ", r"\s+")
    return re.compile(r"(?<!\w)" + body + r"(?!\w)", re.IGNORECASE)


def load_own_words(profile):
    """Collect the bullets under 'Words they use' in the profile."""
    if not profile:
        return set()
    text = re.sub(r"<!--.*?-->", "", Path(profile).read_text(encoding="utf-8"), flags=re.S)
    words, in_section = set(), False
    for line in text.splitlines():
        if re.match(r"^#{1,6}\s", line):
            in_section = bool(re.search(r"words\s+they\s+use", line, re.I))
            continue
        line = line.strip()
        if not in_section or not line.startswith(("-", "*")):
            continue
        for part in re.split(r"[,;]", line[1:]):
            word = re.sub(r"\(.*?\)", "", part.split(" — ")[0])
            word = word.strip().strip("`\"'").lower()
            if word:
                words.add(word)
    return words


def is_own_word(own_words, term, matched):
    """True if the profile says the user uses this term or this exact match."""
    for own in own_words:
        stem = own.rstrip("*")
        if own in (term, matched.lower()):
            return True
        if own.endswith("*") and matched.lower().startswith(stem):
            return True
    return False


def clean(text):
    return (
        text.replace("’", "'").replace("‘", "'")
        .replace("“", '"').replace("”", '"')
    )


def split_sentences(text):
    parts = re.split(r"(?<=[.!?])\s+(?=[\"'A-Z0-9])|\n{2,}", text.strip())
    return [p.strip() for p in parts if re.search(r"\w", p)]


def count_words(text):
    return len(re.findall(r"[\w'-]+", text))


def line_of(text, index):
    return text.count("\n", 0, index) + 1


def snippet(text, start, end, pad=30):
    a, b = max(0, start - pad), min(len(text), end + pad)
    return " ".join(text[a:b].split())


NOT_X_PATTERNS = [
    r"\b(?:it|this|that)(?:'s| is| isn't| is not)\s+not\s+(?:just\s+|only\s+|about\s+)?[^.;:!?]{2,60}?[,;—-]+\s*(?:it|this|that)(?:'s| is)\b",
    r"\bnot\s+(?:just|only|merely)\b[^.!?]{2,80}?\b(?:but(?:\s+also)?|it's)\b",
    r"\b(?:isn't|is not|aren't|are not)\s+(?:just|only|merely)\b",
    r"\bmore than just\b",
]
NOT_X_LIST = re.compile(r"\bnot\s+\w+(?:\s\w+)?\.\s+not\s+\w+", re.I)
TRIPLE = re.compile(r"\b[\w'-]+(?:\s[\w'-]+)?,\s+[\w'-]+(?:\s[\w'-]+)?,?\s+and\s+[\w'-]+")


def check_words(text, terms, own_words):
    hits = []
    for term in terms:
        for m in term_regex(term).finditer(text):
            if is_own_word(own_words, term, m.group(0)):
                continue
            hits.append({
                "term": term,
                "line": line_of(text, m.start()),
                "text": snippet(text, m.start(), m.end()),
                "start": m.start(),
            })
    hits.sort(key=lambda h: h["start"])
    for h in hits:
        del h["start"]
    return hits


def check_patterns(text, words, sentences):
    found = []
    dashes = text.count("—") + len(re.findall(r"\s--\s", text))
    allowed = max(1, words // 150)
    if dashes > allowed:
        found.append({"name": "em dashes", "detail": f"{dashes} in {words} words (more than {allowed} reads as AI)"})

    not_x = sum(1 for s in sentences if any(re.search(p, s, re.I) for p in NOT_X_PATTERNS))
    not_x += len(NOT_X_LIST.findall(text))
    if not_x:
        found.append({"name": "it's not X, it's Y", "detail": f"{not_x} found"})

    triples = len(TRIPLE.findall(text))
    if triples >= 2:
        found.append({"name": "rule of three", "detail": f"{triples} lists of three"})

    if len(sentences) >= 5:
        lengths = [count_words(s) for s in sentences]
        spread = statistics.pstdev(lengths) / statistics.mean(lengths)
        if spread < 0.35:
            found.append({
                "name": "uniform sentence length",
                "detail": f"{len(sentences)} sentences, lengths barely vary (spread {spread:.2f})",
            })
    return found


def verdict(score):
    if score == 0:
        return "reads natural"
    if score <= 3:
        return "light"
    if score <= 8:
        return "noticeable"
    return "heavy"


def analyze(text, profile=None):
    text = clean(text)
    own_words = load_own_words(profile)
    sentences = split_sentences(text)
    words = count_words(text)
    word_hits = check_words(text, load_ai_terms(), own_words)
    patterns = check_patterns(text, words, sentences)
    score = len(word_hits) + 2 * len(patterns)
    return {
        "words": words,
        "sentences": len(sentences),
        "profile": str(profile) if profile else None,
        "own_words_skipped": sorted(own_words),
        "word_hits": word_hits,
        "patterns": patterns,
        "score": score,
        "verdict": verdict(score),
    }


def print_report(r):
    print(f"AI-tell check: {r['words']} words, {r['sentences']} sentences")
    if r["profile"]:
        print(f"Profile: {r['profile']} ({len(r['own_words_skipped'])} own words skipped)")
    else:
        print("Profile: none found, nothing skipped")
    print("\nWords and phrases")
    if not r["word_hits"]:
        print("  none")
    for h in r["word_hits"]:
        print(f"  line {h['line']}: \"{h['term']}\" in ...{h['text']}...")
    print("\nPatterns")
    if not r["patterns"]:
        print("  none")
    for p in r["patterns"]:
        print(f"  [!] {p['name']}: {p['detail']}")
    print(f"\nVerdict: {r['verdict']} (score {r['score']})")


def main():
    ap = argparse.ArgumentParser(description="Scan a draft for AI tells.")
    ap.add_argument("file", help="draft file, or - for stdin")
    ap.add_argument("--profile", help="voice profile file (default: auto-detect)")
    ap.add_argument("--voice", default="default", help="named voice to auto-detect, such as email")
    ap.add_argument("--agent", choices=["claude", "codex"], help="whose voice folder to search (default: claude inside Claude Code)")
    ap.add_argument("--json", action="store_true", help="print JSON instead of text")
    ap.add_argument("--fail-over", type=int, metavar="N", help="exit 1 if score is above N")
    args = ap.parse_args()

    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if args.profile and not Path(args.profile).is_file():
        ap.error(f"profile not found: {args.profile}")

    if args.file == "-":
        text = sys.stdin.read()
    else:
        text = Path(args.file).read_text(encoding="utf-8")

    if args.profile:
        profile = Path(args.profile)
    else:
        # Claude Code sets CLAUDECODE=1. Anywhere else, never guess the agent.
        agent = args.agent or ("claude" if os.environ.get("CLAUDECODE") == "1" else None)
        if agent:
            profile = find_profile(args.voice, agent)
        else:
            profile = None
            print("No --agent given, so no voice profile was used. Pass --agent claude or --agent codex.", file=sys.stderr)
    result = analyze(text, profile)

    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        print_report(result)

    if args.fail_over is not None and result["score"] > args.fail_over:
        sys.exit(1)


if __name__ == "__main__":
    main()
