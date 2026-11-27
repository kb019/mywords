<div align="center">

<img src="assets/banner.svg" alt="humanify-yourself: every repo humanizes the AI, this one makes it sound like you" width="100%">

<br>

**A Claude skill that learns how you really write and talk, then writes like you.**<br>
Any topic. Any kind of text. Including how you really speak English.

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Claude Skill](https://img.shields.io/badge/Claude-skill-orange.svg)
![Python](https://img.shields.io/badge/python-3.8%2B-3776AB.svg)
![Setup](https://img.shields.io/badge/setup-~10%20min-green.svg)

[Why](#why) · [Before and after](#before-and-after) · [How it works](#how-it-works) · [Install](#install) · [Usage](#usage) · [AI-tell checker](#ai-tell-checker) · [Structure](#structure)

</div>

---

## Why

Most humanizer tools turn AI text into a smooth, generic "human". The people who know you can still tell it isn't you.

You say "only" where others say "just". You skip articles. You switch languages mid-sentence. Those aren't mistakes to sand off. They're why people recognize you in two seconds.

humanify-yourself learns how you really write, keeps what makes you *you*, and removes only what makes text sound like AI.

|  | Generic humanizers | humanify-yourself |
|---|---|---|
| Target voice | An average human | **You** |
| Non-native English patterns | "Corrected" | **Kept, if you say so** |
| Facts, links, numbers, terms | Sometimes reworded | **Never changed** |
| Kinds of text | Tuned for one thing | **Any text, shaped by your profile** |
| Learns from your edits | No | **Yes** |

## Before and after

Both examples use the example profile in [`profiles/examples/voice.example.md`](profiles/examples/voice.example.md). The person keeps dropped articles, "only" and "itself" for emphasis, and question tags in casual writing. They write plainly and formally to a boss or a company. They never use "seamless" or "game-changer".

### A casual message

**AI draft**

> I recently purchased this sleek smartphone, and I must say that it delivers a seamless experience. Moreover, the camera is stunning and the battery life is robust. At a price of $220, it truly is a game-changer for budget-conscious buyers.

**In their voice**

> Okay so, I bought this phone recently and honestly, it is sleek, camera is very good and battery is solid. Price itself is $220 only. For budget buyers, full value for money, no?

- **Facts stay put:** the phone, the $220, the camera, the battery and the budget buyers.
- **AI tells are gone:** "seamless", "moreover", "stunning", "robust" and "game-changer".
- **Their habits stay:** "sleek" (a word they really use), the dropped articles, "price itself", "only", "value for money" and the question tag "no?".
- **AI-tell check:** score 5 ("noticeable") before, score 0 ("reads natural") after.

### A work email

**AI draft**

> I hope this email finds you well. I wanted to reach out to inform you that the project timeline has been extended by two weeks due to unforeseen circumstances. Furthermore, we would greatly appreciate your continued support during this transition.

**In their voice**

> Hi, quick update. The project timeline is now two weeks longer, because of some problems we did not expect. Please keep supporting us during this time. Thanks.

- **Facts stay put:** the timeline, the two extra weeks and the request for support.
- **Tone follows the context:** this is for a work reader, so it is plain and polite, with no slang and no mixed-in words, as the profile says.
- **AI tells are gone:** the stock opener, "furthermore", "unforeseen circumstances" and "continued support during this transition".
- **AI-tell check:** score 3 ("light") before, score 0 ("reads natural") after.

## How it works

1. **Setup** (first run, about 10 minutes). Claude interviews you in small batches of 2 or 3 questions: your first language, how you describe your voice, 3 to 5 real writing samples, one live unedited paragraph, and how you start and end things, the phrases you repeat and your word habits.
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
/humanify-yourself rewrite this in my voice: <paste text>
/humanify-yourself make this sound like me, it's for my manager: <paste text>
/humanify-yourself give me 5 options that sound like me: <paste text>
```

You can also say "make this sound like me" and paste the text. It works for any kind of writing.

### Example

Illustrative output for the fictional person in [`profiles/examples/voice.example.md`](profiles/examples/voice.example.md).

**AI draft**

> This sleek device delivers a seamless experience. Moreover, the camera is stunning and the battery is robust. Priced at $220, it is a game-changer for budget buyers.

**In your voice**

> Okay so, this phone is sleek, no doubt. Camera is stunning, battery is good, not great. And price itself is $220 only. Budget buyers, listen.

Facts stay put ($220, battery, camera). "Seamless", "moreover", "robust" and "game-changer" are gone. "Sleek" stays because this person really uses it. "Only" and the dropped article stay because they marked them as keep.

## Works on any text

Your voice profile does the work. Give Claude any text and it rewrites it like you.

- It picks the tone from the text and your profile's "Voice by context" notes.
- Spoken text stays easy to say out loud. Short text stays short.
- Money, dates, contracts and legal terms stay exact, with your voice kept light.
- If it can't tell who the text is for, it asks one short question.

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

To delete your voice and start over, run:

```
/humanify-yourself delete my voice
```

Claude shows which file it will delete, asks you to confirm and offers to keep a backup.

Start from [`profiles/voice.template.md`](profiles/voice.template.md), or look at a filled-in [example](profiles/examples/voice.example.md).

## Structure

```
humanify-yourself/
├── SKILL.md              workflow and folder map
├── interview/            setup questions and keep-or-fix guide
├── profiles/             voice template and a filled-in example
├── ai-tells/             AI words and patterns to remove
├── scripts/              find_profile.sh, reset_profile.sh, ai_tell_check.py
├── tests/                sample drafts for the checker
└── memory/               log of your edits (corrections.md)
```

## Privacy

Your profile and writing samples stay on your machine. Don't commit your real `voice.md` to a public repo. The project-level `.claude/` folder is already in `.gitignore`.

## Contributing

Issues and pull requests are welcome. Good first contributions:

- More AI-tell words and patterns
- More keep-or-fix patterns for other first languages
- Better interview questions
- More example profiles for different kinds of writers

## License

[MIT](LICENSE)
