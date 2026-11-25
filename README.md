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
