<div align="center">

<img src="assets/banner.svg" alt="mywords: every repo humanizes the AI, this one makes it sound like you" width="100%">

<br>

**A skill for Claude Code and Codex that learns how you really write, then writes like you.**<br>
Any topic. Any kind of text. Including how you really write English.

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Claude Code and Codex skill](https://img.shields.io/badge/Claude%20Code%20%2B%20Codex-skill-orange.svg)
![Python](https://img.shields.io/badge/python-3.8%2B-3776AB.svg)
![Setup](https://img.shields.io/badge/setup-~10%20min-green.svg)

[Why](#why) · [Before and after](#before-and-after) · [Uses](#uses) · [How it works](#how-it-works) · [Install](#install) · [Usage](#usage) · [AI-tell checker](#ai-tell-checker) · [Structure](#structure)

</div>

---

## Why

Most humanizer tools turn AI text into a smooth, generic "human". The people who know you can still tell it isn't you.

You say "only" where others say "just". You skip articles. You switch languages mid-sentence. Those aren't mistakes to sand off. They're why people recognize you in two seconds.

mywords learns how you really write, keeps what makes you *you*, and removes only what makes text sound like AI.

|  | Generic humanizers | mywords |
|---|---|---|
| Target voice | An average human | **You** |
| Non-native English patterns | "Corrected" | **Kept, if you say so** |
| Facts, links, numbers, terms | Sometimes reworded | **Never changed** |
| Kinds of text | Tuned for one thing | **Any text, shaped by your profile** |
| Learns from your edits | No | **Yes** |

## Before and after

<details>
<summary><b>A casual message</b></summary>

<br>

**Before**

> I recently purchased this sleek smartphone, and I must say that it delivers a seamless experience. Moreover, the camera is stunning and the battery life is robust. At a price of $220, it truly is a game-changer for budget-conscious buyers.

**After**

> Okay so, I bought this phone recently and honestly, it is sleek, camera is very good and battery is solid. Price itself is $220 only. For budget buyers, full value for money, no?

- **Facts stay put:** the phone, the $220, the camera, the battery and the budget buyers.
- **AI tells are gone:** "seamless", "moreover", "stunning", "robust" and "game-changer".
- **Voice kept:** "sleek" (a word the voice really uses), the dropped articles, "price itself", "only", "value for money" and the question tag "no?".
- **AI-tell check:** score 5 ("noticeable") before, score 0 ("reads natural") after.

</details>

<details>
<summary><b>A work email</b></summary>

<br>

**Before**

> I hope this email finds you well. I wanted to reach out to inform you that the project timeline has been extended by two weeks due to unforeseen circumstances. Furthermore, we would greatly appreciate your continued support during this transition.

**After**

> Hi, quick update. The project timeline is now two weeks longer, because of some problems we did not expect. Please keep supporting us during this time. Thanks.

- **Facts stay put:** the timeline, the two extra weeks and the request for support.
- **Tone follows the context:** this is for a work reader, so it is plain and polite, with no slang and no mixed-in words.
- **AI tells are gone:** the stock opener, "furthermore", "unforeseen circumstances" and "continued support during this transition".
- **AI-tell check:** score 3 ("light") before, score 0 ("reads natural") after.

</details>

<details>
<summary><b>A LinkedIn post</b></summary>

<br>

**Before**

> I'm thrilled to announce that I have successfully completed my certification in data analytics! This journey has been transformative, and I'm incredibly grateful to my mentors for their unwavering support. Here's what I learned: consistency is key, curiosity drives growth, and community matters. Agree? #growth #learning

**After**

> I completed my data analytics certification. Thank you to my mentors for all the support, it helped a lot. What I learned: be consistent, stay curious, and community itself matters a lot. #growth #learning

- **Facts stay put:** the certification, the mentors, the three lessons and the hashtags.
- **AI tells are gone:** "thrilled to announce", "transformative", "incredibly grateful", "unwavering", "here's what I learned" and the "Agree?" closer.
- **Voice kept:** "itself" for emphasis, and plain wording for a work audience.
- **AI-tell check:** score 5 ("noticeable") before, score 0 ("reads natural") after.

</details>

<details>
<summary><b>A tweet</b></summary>

<br>

**Before**

> Unlock your potential! In today's fast-paced world, consistency is the game-changer that empowers you to thrive. Small steps lead to big results. 🚀 #growth

**After**

> Consistency is what helps you grow. Small steps, big results, no? #growth

- **Facts stay put:** consistency, small steps leading to big results, and the hashtag.
- **AI tells are gone:** "unlock your potential", "in today's fast-paced world", "game-changer" and "empowers".
- **Voice kept:** short and direct, the question tag "no?", and almost no emoji.
- **AI-tell check:** score 4 ("noticeable") before, score 0 ("reads natural") after.

</details>

<details>
<summary><b>A WhatsApp message</b></summary>

<br>

**Before**

> Hey! I hope you're doing well. I just wanted to let you know that I won't be able to make it to dinner tonight due to an unexpected work commitment that came up at the last minute. I truly apologize for any inconvenience this may cause, especially since we've been planning this for a while. I was really looking forward to catching up and hearing all about your trip to the mountains. Let's definitely reschedule for sometime next week, maybe Thursday or Friday? Let me know what works best for you, and I'll make sure to keep that evening free. Thanks so much for understanding!

**After**

> Okay so, bad news 😅 can't come for dinner tonight, work came up last minute. Sorry, I know we planned this for long time and honestly I was waiting to hear about your mountains trip itself. Next week for sure. Thursday or Friday? Tell me which day works, I'll keep that evening free. Thanks for understanding

- **Facts stay put:** missing dinner tonight, the last-minute work reason, the long-planned plan, wanting to hear about the trip, next Thursday or Friday, keeping that evening free, and the thanks.
- **AI tells are gone:** "I hope you're doing well", "I just wanted to let you know", "I truly apologize for any inconvenience", "definitely" and "Thanks so much for understanding!".
- **Voice kept:** "Okay so", one 😅, the dropped article in "for long time", "trip itself", a short fragment ("Next week for sure."), and no full stop at the end.

</details>

<details>
<summary><b>A Reddit comment</b></summary>

<br>

**Before**

> Great question! When it comes to choosing a budget phone, there are several crucial factors to consider. Firstly, battery life plays a pivotal role in your overall experience, so look for at least 5,000 mAh. Additionally, camera quality and display are essential, and a 120Hz screen makes a noticeable difference in everyday use. It's worth noting that software updates matter more than most people think. Ultimately, I would recommend the Pixel 7a, as it offers a seamless experience, a great camera and long software support at a reasonable price. If your budget is tighter, the Galaxy A35 is a solid alternative. Hope this helps!

**After**

> Okay so, for budget phone I check battery first, honestly that matters most. Look for 5,000 mAh at least. Then camera and screen, and 120Hz screen is legit big difference in daily use. Software updates also matter more than people think. Simple thing is, Pixel 7a. Smooth to use, camera is very good, updates come for long time, and price itself is not crazy, value for money, no? If budget is tighter, Galaxy A35 is solid option.

- **Facts stay put:** battery first and at least 5,000 mAh, camera and screen, the 120Hz screen, software updates, the Pixel 7a recommendation and why, and the Galaxy A35 for a tighter budget.
- **AI tells are gone:** "Great question!", "when it comes to", "crucial", "pivotal", "additionally", "it's worth noting", "seamless" and "Hope this helps!".
- **Voice kept:** "Okay so", dropped articles ("for budget phone", "120Hz screen is"), "honestly", "legit", "simple thing is", "price itself", "value for money" and the question tag "no?".
- **AI-tell check:** score 6 ("noticeable") before, score 0 ("reads natural") after.

</details>

## Uses

Anywhere you would otherwise paste an AI draft and then spend time making it sound like you.

| Use | Example |
|---|---|
| Emails and replies | `/mywords rewrite this email in my voice: <text>` |
| Messages and chats | `/mywords make this message sound like me: <text>` |
| Posts, captions and comments | `/mywords rewrite this post in my voice: <text>` |
| Scripts and longer drafts | `/mywords rewrite this script in my voice: <text>` |
| Cover letters, bios and profiles | `/mywords rewrite my bio in my voice: <text>` |
| Reviews, notes and essays | `/mywords make this sound like me: <text>` |
| Options to pick from | `/mywords give me 5 versions that sound like me: <text>` |

It also helps if:

- **English is not your first language.** Keep the patterns that make you sound like you, and fix only the ones you call mistakes.
- **You use AI for first drafts.** Get your own voice back without rewriting every line by hand.
- **You want one consistent voice** across everything you write, whatever it is for.

Some schools, employers and websites have rules about AI-written text. Following them is up to you.

## How it works

1. **Interview** (first run, about 10 minutes). mywords asks small batches of 2 or 3 questions: your first language, how you describe your voice, 3 to 5 real things you wrote without AI, one live paragraph with no editing, and how you start and end things, the phrases you repeat and your word habits.
2. **Keep or fix.** mywords shows the 5 most noticeable English patterns it found in your writing, like dropped articles, "only" and "itself" for emphasis, tense mixing, code-switching and fillers. For each one you decide: part of my voice (keep) or a mistake (fix). If it found more, it tells you how many and goes through them in batches only if you want. It never assumes a non-native pattern is a mistake, and patterns you never answered stay exactly as you write them.
3. **Profile.** Your answers are saved as a voice profile that every later run reads.
4. **Rewrite.** Give it any text. You get the rewrite first, then at most 3 short notes.
5. **Learn.** Edit a rewrite and paste it back. mywords offers to save the change to your profile and logs it.

Your voice profile does the work, so there are no separate rules per platform or kind of text. mywords picks the tone from the text and your profile's "Voice by context" notes. Spoken text stays easy to say out loud, short text stays short, and money, dates, contracts and legal terms stay exact. If it can't tell who the text is for, it asks one short question.

## Install

Click the app you use to see its install steps.

<details>
<summary><b>Claude Code</b></summary>

<br>

**Plugin marketplace**

```
/plugin marketplace add kb019/mywords
/plugin install mywords@mywords
```

When installed as a plugin, Claude Code may show the command with the plugin name in front. Type `/` to see the exact name.

**npx skills**

```bash
npx skills add kb019/mywords -a claude-code
```

Add `-g` to install it for all your projects instead of the current one.

**Manual**

The skill itself is the `skills/mywords` folder in this repo. Clone the repo anywhere, then link that folder into your skills folder, so `git pull` updates the skill in place.

macOS / Linux:

```bash
git clone https://github.com/kb019/mywords ~/mywords
ln -s ~/mywords/skills/mywords ~/.claude/skills/mywords
```

Windows (PowerShell):

```powershell
git clone https://github.com/kb019/mywords "$HOME\mywords"
New-Item -ItemType Junction -Path "$HOME\.claude\skills\mywords" -Target "$HOME\mywords\skills\mywords"
```

For a single project, link into that project's `.claude/skills/` folder instead.

Restart Claude Code, then type `/mywords`. Your voices are saved in `~/.claude/mywords/`.

</details>

<details>
<summary><b>Codex</b></summary>

<br>

**Plugin**

```bash
codex plugin marketplace add kb019/mywords
codex plugin add mywords@mywords
```

**npx skills**

```bash
npx skills add kb019/mywords -a codex
```

Add `-g` to install it for all your projects instead of the current one.

**Manual**

Codex finds skills in `.agents/skills` in your project and in `~/.agents/skills`. Clone the repo anywhere, then link its `skills/mywords` folder there.

macOS / Linux:

```bash
git clone https://github.com/kb019/mywords ~/mywords
ln -s ~/mywords/skills/mywords ~/.agents/skills/mywords
```

Windows (PowerShell):

```powershell
git clone https://github.com/kb019/mywords "$HOME\mywords"
New-Item -ItemType Junction -Path "$HOME\.agents\skills\mywords" -Target "$HOME\mywords\skills\mywords"
```

Start a new Codex session, then type `$mywords` or pick it from `/skills`.

Your voices are saved in `~/.codex/mywords/`. Codex's default sandbox only lets it write inside your project, so when mywords saves a voice there, approve the prompt, or let it save the voice in the project's `.codex/mywords/` folder instead.

</details>

Claude Code and Codex keep separate voices. A voice you set up in one is not visible in the other. You can also copy the skill folder instead of linking it, but then `git pull` won't update it.

**Requirements:** none for the core skill. Python 3.8 or newer is only needed for the optional AI-tell checker, and `bash` only for the optional helper scripts (Git Bash is enough on Windows).

## Usage

First run, in Claude Code (in Codex, type `$mywords` instead of `/mywords`):

```
/mywords set up my voice
```

After that:

```
/mywords rewrite this in my voice: <paste text>
/mywords make this sound like me, it's for my manager: <paste text>
/mywords give me 5 options that sound like me: <paste text>
/mywords edit my voice: <your edited version of a rewrite>
/mywords delete my voice
```

You can also say "make this sound like me" and paste the text.

| Command | What it does |
|---|---|
| `/mywords set up my voice` | Runs the interview and saves your profile |
| `/mywords rewrite this in my voice: <text>` | Rewrites any text like you |
| `/mywords edit my voice: <your edited version>` | After a rewrite, paste your own edit. mywords offers to save the change to your profile |
| `/mywords delete my voice` | Shows the profile file, asks you to confirm and offers a backup |
| `/mywords set up a voice called email` | Adds another voice, such as one for emails, LinkedIn or tweets |
| `/mywords rewrite this in my email voice: <text>` | Rewrites using that voice |
| `/mywords list my voices` | Shows every voice you have and what each one is for |
| `/mywords delete my email voice` | Deletes just that voice, after you confirm |

## AI-tell checker

An optional extra. Scan any draft for the usual AI giveaways. It needs Python 3.8 or newer, and everything else works without it:

```bash
python3 skills/mywords/scripts/ai_tell_check.py draft.txt --agent claude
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

It checks words from [`ai-tells/words.md`](skills/mywords/ai-tells/words.md) and patterns from [`ai-tells/patterns.md`](skills/mywords/ai-tells/patterns.md): the rule of three, heavy em dash use, "it's not X, it's Y" and uniform sentence length. It **never flags a word listed under "Words they use"** in your profile.

| Flag | Purpose |
|---|---|
| `--profile PATH` | Use a specific profile instead of auto-detecting |
| `--json` | Machine-readable output |
| `--fail-over N` | Exit with code 1 if the score is above N |
| `--agent claude` or `--agent codex` | Whose voice folder to read your profile from. Inside Claude Code it defaults to `claude` |
| `--voice NAME` | Use a named voice, such as `email` |

### Where the AI-tell lists come from

The lists in [`ai-tells/`](skills/mywords/ai-tells) are a starting point, not a proven or complete list. The first version was written by Claude, the AI that helped build this project, from its general knowledge of common AI-writing habits. No single source was used. The lists were then extended using the descriptions in Wikipedia's guide [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing), and the entries are described in our own words.

Some of the single words are also reported in studies of word frequency in scientific writing after ChatGPT appeared:

- Kobak, González-Márquez, Horvát and Lause, [Delving into LLM-assisted writing in biomedical publications through excess vocabulary](https://arxiv.org/abs/2406.07016) (arXiv:2406.07016, 2024). It reports words such as "delves", "underscores" and "showcasing" rising sharply in biomedical abstracts.
- Liang et al., [Mapping the Increasing Use of LLMs in Scientific Papers](https://arxiv.org/abs/2404.01268) (arXiv:2404.01268, 2024), and [Monitoring AI-Modified Content at Scale](https://arxiv.org/abs/2403.07183) (arXiv:2403.07183, 2024). They report words such as "realm", "intricate", "showcasing", "pivotal", "commendable" and "meticulous".

These studies looked at scientific text, so their words may not carry over to emails or posts. A 2026 study, El Attar et al., [A Systematic Analysis of Linguistic Features in AI-Generated English Text Detection Across Domains and Models](https://arxiv.org/abs/2606.04177) (arXiv:2606.04177), found that most proposed indicators depend on the model and the type of text. Use the lists as hints, not proof.

Treat the results with care. The guide itself says these signs are descriptive, not rules, and that one sign alone proves nothing. The checker counts tells and does not decide whether text is AI-written. The lists will also age as models change. Suggestions are welcome in an issue or pull request.

## Voice profile

Claude Code and Codex each keep their own voices:

| | Claude Code | Codex |
|---|---|---|
| Main voice, shared across all projects | `~/.claude/mywords/voice.md` | `~/.codex/mywords/voice.md` |
| Extra named voices, such as `voice.email.md` | `~/.claude/mywords/voice.<name>.md` | `~/.codex/mywords/voice.<name>.md` |
| Project-level voices, which override the shared ones | `.claude/mywords/` | `.codex/mywords/` |

### More than one voice

You can keep a separate voice for each kind of writing, for example one for emails, one for LinkedIn and one for tweets. Set each one up with `/mywords set up a voice called <name>`. If you already have a voice, mywords can reuse the answers that rarely change, like your first language and keep-or-fix choices, and only ask for new samples.

When you rewrite, name the voice (`in my email voice`). If you don't, mywords uses the voice whose "Use for" line fits the text and tells you which one, or asks if it's not clear.

The skill finds your profile by checking these folders itself, so no scripts are needed. If you want to check by hand, `bash skills/mywords/scripts/find_profile.sh` does the same lookup and prints the profile in use, or `NONE`. Pass `--agent claude` or `--agent codex` to choose whose folders to check, and `--name email` for a named voice.

Start from [`profiles/voice.template.md`](skills/mywords/profiles/voice.template.md), or look at a filled-in [example](skills/mywords/profiles/examples/voice.example.md).

## Structure

```
mywords/
├── skills/
│   └── mywords/          the skill itself
│       ├── SKILL.md      skill entry point, points to AGENTS.md
│       ├── AGENTS.md     the full workflow and folder map
│       ├── interview/    setup questions and keep-or-fix guide
│       ├── profiles/     voice template and a filled-in example
│       ├── ai-tells/     AI words and patterns to remove
│       └── scripts/      optional helpers: find_profile.sh, reset_profile.sh, ai_tell_check.py
├── tests/                sample drafts for the checker
├── .claude-plugin/       Claude Code plugin and marketplace files
├── .codex-plugin/        Codex plugin file
└── .agents/plugins/      Codex marketplace file
```

## Privacy

Your profile, with your writing samples and saved corrections, stays on your machine, in `~/.claude/mywords/` or `~/.codex/mywords/`, never inside the skill folder. Don't commit your real `voice.md` to a public repo. The project-level `.claude/` and `.codex/` folders are already in `.gitignore`.

## Contributing

Issues and pull requests are welcome. Good first contributions:

- More AI-tell words and patterns
- More keep-or-fix patterns for other first languages
- Better interview questions
- More example profiles for different kinds of writers

## Acknowledgements

mywords was inspired by [Humanizer](https://github.com/blader/humanizer) (MIT), a skill that removes signs of AI writing from text. The idea of building the AI-tell lists on Wikipedia's guide [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) also came from there.

The two differ in what they do. Humanizer removes AI tells and can follow a writing sample you paste. mywords learns your own voice through an interview, keeps the English habits you say are yours, and writes in that voice. We did not copy Humanizer's code or text.

## License

[MIT](LICENSE)
