# humanify-yourself

**Every repo humanizes the AI. This one makes it sound like you.**

A Claude skill for YouTubers and creators whose audience already knows their voice.

## Why

Most humanizer tools turn AI text into a smooth, generic "human". Your viewers can still tell it is not you. You say "only" where others say "just". You skip articles. You switch languages mid-sentence. Those are not mistakes to sand off. They are the reason people recognize you in two seconds.

humanify-yourself learns how you really write and speak English, keeps it, and rewrites AI drafts to match.

## How it works

1. **Setup (first run, about 10 minutes).** Claude interviews you in small batches: what you make, who watches, your first language, 3 to 5 real writing samples, one live paragraph, your openers, sign-offs, catchphrases and word habits.
2. **Keep or fix.** Claude shows 3 to 5 English patterns it found in your samples, like dropped articles or tense mixing, and asks if each is part of your voice (keep) or a mistake (fix). It never assumes a non-native pattern is a mistake.
3. **Voice profile.** Your answers are saved to `~/.claude/humanify/voice.md` and shared across projects. A project-level `.claude/humanify/voice.md` overrides it.
4. **Every later run.** Give Claude any text and it rewrites it in your voice. Facts, links, numbers and sponsor terms stay exactly the same. You get the rewrite first, then at most 3 short notes.
5. **Learn.** When you edit a rewrite, Claude offers to save the change to your profile and logs it.

## Install

Clone the repo into your Claude skills folder.

macOS and Linux:

```bash
git clone https://github.com/kb019/humanify-yourself ~/.claude/skills/humanify-yourself
```

Windows (PowerShell):

```powershell
git clone https://github.com/kb019/humanify-yourself "$HOME\.claude\skills\humanify-yourself"
```

To use it in one project only, clone it into that project's `.claude/skills/` folder instead.

Requirements: `bash` and `python3` for the helper scripts. On Windows, Git Bash is enough.

## Usage

First run, in Claude Code:

```
/humanify-yourself set up my voice
```

After that:

```
/humanify-yourself rewrite this script in my voice: <paste text>
/humanify-yourself make these 5 title options sound like me
/humanify-yourself sponsor email reply, keep it accurate: <paste text>
```

You can also just say "make this sound like me" and paste the text. Claude picks the right rules from `formats/` for scripts, titles, descriptions, Shorts captions, community posts and sponsor emails.

## Teaching it

Edit any rewrite, paste your version back, and Claude asks if it should save the change. Saved changes go into your profile and into `memory/corrections.md`, so the next rewrite is closer.

## Check a draft for AI tells

```bash
python3 scripts/ai_tell_check.py draft.txt
```

The checker flags words like "delve" and "seamless" and patterns like the rule of three, heavy em dash use, "it's not X, it's Y" and sentences that are all the same length. It never flags words listed under "Words they use" in your profile.

## Where things live

| What | Path |
|---|---|
| Shared voice profile | `~/.claude/humanify/voice.md` |
| Project override | `.claude/humanify/voice.md` |
| Blank profile | `profiles/voice.template.md` |
| Filled-in example | `profiles/examples/voice.example.md` |
| Correction log | `memory/corrections.md` |

`bash scripts/find_profile.sh` prints which profile will be used, or `NONE`.

## Privacy

Your profile and samples stay on your machine. Do not commit your real `voice.md` to a public repo.

## License

MIT
