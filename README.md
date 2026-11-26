<div align="center">

<img src="assets/banner.svg" alt="humanify-yourself: every repo humanizes the AI, this one makes it sound like you" width="100%">

<br>

A Claude skill that rewrites AI drafts in *your* voice, including how you really speak English.<br>
Built for YouTubers and creators whose audience already knows how they sound.

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Claude Skill](https://img.shields.io/badge/Claude-skill-orange.svg)
![Python](https://img.shields.io/badge/python-3.8%2B-3776AB.svg)
![Setup](https://img.shields.io/badge/setup-~10%20min-green.svg)

[Install](#install) · [How it works](#how-it-works) · [Usage](#usage) · [AI-tell checker](#ai-tell-checker) · [Structure](#structure)

</div>

---

## Why

Most humanizer tools turn AI text into a smooth, generic "human". Your viewers can still tell it isn't you.

You say "only" where others say "just". You skip articles. You switch languages mid-sentence. Those aren't mistakes to sand off. They're why people recognize you in two seconds.

humanify-yourself learns how you really write, keeps what makes you *you*, and removes only what makes text sound like AI.

|  | Generic humanizers | humanify-yourself |
|---|---|---|
| Target voice | An average human | **You** |
| Non-native English patterns | "Corrected" | **Kept, if you say so** |
| Facts, links, numbers, sponsor terms | Sometimes reworded | **Never changed** |
| Output types | One size fits all | **Rules per format** |
| Learns from your edits | No | **Yes** |

## How it works

1. **Setup** (first run, about 10 minutes). Claude interviews you in small batches of 2 or 3 questions: what you make, who watches, your first language, 3 to 5 real writing samples, one live unedited paragraph, and your openers, sign-offs, catchphrases and word habits.
2. **Keep or fix.** Claude shows 3 to 5 English patterns it found in your samples, like dropped articles, "only" and "itself" for emphasis, tense mixing, code-switching and fillers. For each one you decide: part of my voice (keep) or a mistake (fix). It never assumes a non-native pattern is a mistake.
3. **Profile.** Your answers are saved as a voice profile that every later run reads.
4. **Rewrite.** Give it any text. You get the rewrite first, then at most 3 short notes.
5. **Learn.** Edit a rewrite and paste it back. Claude offers to save the change to your profile and logs it.

## Install

**macOS / Linux**

```bash
git clone https://github.com/kb019/humanify-yourself ~/.claude/skills/humanify-yourself
```

**Windows (PowerShell)**

```powershell
git clone https://github.com/kb019/humanify-yourself "$HOME\.claude\skills\humanify-yourself"
```

For a single project, clone into that project's `.claude/skills/` folder instead.

**Requirements:** `bash` and `python3` for the helper scripts. Git Bash is enough on Windows.

## Usage

First run:

```
/humanify-yourself set up my voice
```

After that:

```
/humanify-yourself rewrite this script in my voice: <paste text>
/humanify-yourself give me 5 titles that sound like me: <paste text>
/humanify-yourself sponsor email reply, keep it accurate: <paste text>
```

You can also say "make this sound like me" and paste the text.

### Example

Illustrative output for the fictional creator in [`profiles/examples/voice.example.md`](profiles/examples/voice.example.md).

**AI draft**

> This sleek device delivers a seamless experience. Moreover, the camera is stunning and the battery is robust. Priced at $220, it is a game-changer for budget buyers.

**In your voice**

> Okay so, this phone is sleek, no doubt. Camera is stunning, battery is good, not great. And price itself is $220 only. Budget buyers, listen.

Facts stay put ($220, battery, camera). "Seamless", "moreover", "robust" and "game-changer" are gone. "Sleek" stays because this creator really uses it. "Only" and the dropped article stay because the creator marked them as keep.

## Formats

Each output type has its own rules in [`formats/`](formats).

| Format | Rules | Focus |
|---|---|---|
| YouTube script | [`youtube-script.md`](formats/youtube-script.md) | Written to be spoken |
| Titles | [`titles.md`](formats/titles.md) | Short, clear, in your words |
| Descriptions | [`descriptions.md`](formats/descriptions.md) | Links and disclosures untouched |
| Shorts captions | [`shorts-captions.md`](formats/shorts-captions.md) | Your emoji, caps and slang habits |
| Community posts | [`community-posts.md`](formats/community-posts.md) | Talking to regulars |
| Sponsor emails | [`sponsor-emails.md`](formats/sponsor-emails.md) | Voice light, accuracy first |

## AI-tell checker

Scan any draft for the usual AI giveaways:

```bash
python3 scripts/ai_tell_check.py draft.txt
```

```
AI-tell check: 89 words, 7 sentences

Words and phrases
  line 1: "seamless*" in ...this sleek, powerful, and seamless device that is truly a game-c...
  line 1: "moreover" in ...e has something for everyone. Moreover, the intricate design is...
  ...

Patterns
  [!] em dashes: 2 in 89 words (more than 1 reads as AI)
  [!] it's not X, it's Y: 1 found
  [!] uniform sentence length: 7 sentences, lengths barely vary (spread 0.26)

Verdict: heavy (score 21)
```

It checks words from [`ai-tells/words.md`](ai-tells/words.md) and patterns from [`ai-tells/patterns.md`](ai-tells/patterns.md): the rule of three, heavy em dash use, "it's not X, it's Y" and uniform sentence length. It **never flags a word listed under "Words they use"** in your profile.

| Flag | Purpose |
|---|---|
| `--profile PATH` | Use a specific profile instead of auto-detecting |
| `--json` | Machine-readable output |
| `--fail-over N` | Exit with code 1 if the score is above N |

## Voice profile

| Location | Scope |
|---|---|
| `~/.claude/humanify/voice.md` | Shared across all projects |
| `.claude/humanify/voice.md` | Project-level, overrides the shared profile |

`bash scripts/find_profile.sh` prints the profile in use, or `NONE`.

Start from [`profiles/voice.template.md`](profiles/voice.template.md), or look at a filled-in [example](profiles/examples/voice.example.md).

## Structure

```
humanify-yourself/
├── SKILL.md              workflow and folder map
├── interview/            setup questions and keep-or-fix guide
├── profiles/             voice template and a filled-in example
├── formats/              rules for each output type
├── ai-tells/             AI words and patterns to remove
├── scripts/              find_profile.sh, ai_tell_check.py
├── tests/                sample drafts for the checker
└── memory/               log of your edits (corrections.md)
```

## Privacy

Your profile and writing samples stay on your machine. Don't commit your real `voice.md` to a public repo. The project-level `.claude/` folder is already in `.gitignore`.

## Contributing

Issues and pull requests are welcome. Good first contributions:

- More AI-tell words and patterns
- More keep-or-fix patterns for other first languages
- New format rules, such as podcast show notes or newsletters

## License

[MIT](LICENSE)
