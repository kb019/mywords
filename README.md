<div align="center">

<img src="assets/banner.svg" alt="mywords: long drafts drift, mywords keeps them in one voice: yours" width="100%">

<br>

**A skill for Claude Code and Codex that keeps everything you write with AI in one consistent voice: yours.**<br>
Every page, post and draft. Including how you really write English.

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Claude Code and Codex skill](https://img.shields.io/badge/Claude%20Code%20%2B%20Codex-skill-orange.svg)
![Python](https://img.shields.io/badge/python-3.8%2B-3776AB.svg)
![Setup](https://img.shields.io/badge/setup-~10%20min-green.svg)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](#contributing)

[Why](#why) · [Before and after](#before-and-after) · [How it works](#how-it-works) · [Install](#install) · [Usage](#usage) · [AI-tell checker](#ai-tell-checker) · [Structure](#structure)

</div>

---

## Why

AI makes a decent first draft easy. Keeping a long piece sounding like one writer is the hard part. Write an essay with AI's help and the opening sounds like you, the middle reads like a textbook, and the ending sounds like a speech. Each paragraph is fine alone, but read top to bottom, something is off. The longer the piece, the worse it gets.

Most humanizer tools don't fix that. They turn AI text into a smooth, generic "human", a different one each time.

You also don't write the same way everywhere. A paper doesn't sound like your Reddit posts, and both are still you. So mywords lets you keep more than one voice, such as one for essays and one for everything else.

You say "only" where others say "just". You skip articles. You switch languages mid-sentence. Those aren't mistakes to sand off. They're why people recognize you in two seconds.

mywords learns how you really write once, saves it as a voice profile, and uses that same profile for every rewrite and every check. It keeps what makes you *you*, removes only what makes text sound like AI, and tells you where a draft drifts from your voice.

|  | Generic humanizers | mywords |
|---|---|---|
| Target voice | An average human | **You** |
| Non-native English patterns | "Corrected" | **Kept, if you say so** |
| Facts, links, numbers, terms | Sometimes reworded | **Never changed** |
| Kinds of text | Tuned for one thing | **Any text, shaped by your profile** |
| Same voice every time | Each run starts from scratch | **Saved profiles, plus a check for drift** |
| Different voices for essays and casual posts | No | **Yes, as many as you need** |
| Learns from your edits | No | **Yes** |

## Before and after

All three examples come from one fictional person, Sam, who keeps two voices: one for essays and papers ([`voice.essay.example.md`](skills/mywords/profiles/examples/voice.essay.example.md)) and a casual one for Reddit, blogs and messages ([`voice.example.md`](skills/mywords/profiles/examples/voice.example.md)). Sam made different keep-or-fix choices in each. In the casual voice Sam keeps dropped articles and "Okay so". In essays Sam wants "the" and "a" back.

<details open>
<summary><b>A long essay where some parts came from AI</b> (essay voice)</summary>

<br>

Sam wrote the first paragraph of an essay and let AI draft the rest. Each paragraph is fine alone, but read top to bottom, it stops sounding like one writer. Sam asks for a check:

```
/mywords check library-essay.md against my essay voice
```

**Draft**

> I think public libraries matter more now than ten years ago. People think of them as places for books, but most of my visits are for the wifi, a quiet desk and the printer. The building itself is the service.
>
> Furthermore, libraries serve as vital community hubs, fostering a sense of belonging and providing invaluable resources to diverse populations. In today's fast-paced world, their role cannot be overstated.
>
> In conclusion, libraries are not just buildings; they are beacons of hope that empower individuals and transform communities.

**Check**

```
library-essay.md: some drift
  paragraph 2: "Furthermore", "In today's fast-paced world" and "cannot be overstated" are on your never-use list
  paragraph 2: general claims with no example, unlike paragraph 1
  paragraph 3: "In conclusion" instead of your usual "So", and "not just X; they are Y" reads as AI
```

Paragraph 1 isn't flagged. "The building itself" is one of Sam's keep patterns, so it counts as Sam's voice.

**After** (Sam said yes, so only paragraphs 2 and 3 are rewritten)

> Libraries are also a meeting point. People from very different backgrounds use the same rooms and the same resources, and many of them feel they belong there. That role is easy to miss.
>
> So a library is more than its building. It helps people do things they could not do alone, and it changes the neighbourhood around it.

- **Claims stay put:** libraries as a meeting point, belonging, shared resources, helping people and changing the area around them.
- **One writer again:** plain first-person sentences, one point per paragraph, and Sam's "So" ending.
- **AI-tell check:** score 7 ("noticeable") before, score 0 ("reads natural") after.

</details>

<details>
<summary><b>A paragraph from a paper</b> (essay voice)</summary>

<br>

**Before**

> This study delves into the impact of sleep duration on exam performance among undergraduate students. Our findings underscore a pivotal relationship: students who slept fewer than six hours scored, on average, 12% lower. These results highlight the crucial importance of prioritizing rest.

**After**

> This study looks at how sleep affects exam scores for undergraduate students. Students who slept fewer than six hours scored 12% lower on average. The result itself points to one thing: students need rest before exams.

- **Facts stay put:** undergraduate students, fewer than six hours, 12% lower and "on average".
- **AI tells are gone:** "delves", "underscore", "pivotal", "crucial" and "prioritizing".
- **Voice kept:** Sam's paper opener ("This study looks at...") and "itself" for emphasis.
- **AI-tell check:** score 5 ("noticeable") before, score 0 ("reads natural") after.

</details>

<details>
<summary><b>A Reddit post asking for advice</b> (casual voice)</summary>

<br>

**Before**

> Hello everyone! I'm currently navigating a challenging decision regarding my career trajectory. I've received two compelling offers: one from a renowned tech giant and another from an innovative early-stage startup. The tech giant offers stability, while the startup offers equity and the opportunity to wear many hats. I'd greatly appreciate any insights you might have. Thank you in advance!

**After**

> Okay so, need some help deciding. I got two offers, one from big tech company and one from early-stage startup. Big tech is stable, startup gives equity and I will do many different things there. Which one would you pick and why? Thanks

- **Facts stay put:** two offers, big tech versus an early-stage startup, stability versus equity and a wide role, and asking for advice.
- **Same person, different voice:** this is Sam too, but casual, not the essay voice.
- **Voice kept:** "Okay so", the dropped articles in "big tech company" and "early-stage startup", the "and" run-on and no full stop at the end.
- **AI-tell check:** score 2 ("light") before, score 0 ("reads natural") after.

</details>

## How it works

1. **Interview** (first run, about 10 minutes). mywords asks small batches of 2 or 3 questions: your first language, how you describe your voice, 3 to 5 real things you wrote without AI, one live paragraph with no editing, and how you start and end things, the phrases you repeat and your word habits.
2. **Keep or fix.** mywords shows the 5 most noticeable English patterns it found in your writing, like dropped articles, "only" and "itself" for emphasis, tense mixing, code-switching and fillers. For each one you decide: part of my voice (keep) or a mistake (fix). If it found more, it tells you how many and goes through them in batches only if you want. It never assumes a non-native pattern is a mistake, and patterns you never answered stay exactly as you write them.
3. **Profile.** Your answers are saved as a voice profile that every later run reads.
4. **Rewrite.** Give it any text. You get the rewrite first, then at most 3 short notes.
5. **Check.** Point it at a draft or a set of files. It lists where each one drifts from your voice and from the others, and changes nothing unless you ask.
6. **Learn.** Edit a rewrite and paste it back. mywords offers to save the change to your profile and logs it.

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

### 1. Set up your voice (once)

In Claude Code (in Codex, type `$mywords` instead of `/mywords`):

```
/mywords set up my voice
```

mywords interviews you for about 10 minutes and saves your voice profile. You only do this once.

### 2. Use it on any text

Use it anywhere you would otherwise paste an AI draft and spend time making it sound like you. Paste the text after the command, for example `/mywords rewrite this in my voice: <text>`, or just say "make this sound like me" and paste it.

### 3. Manage your voice

| Command | What it does |
|---|---|
| `/mywords edit my voice: <your edited version>` | After a rewrite, paste your own edit. mywords offers to save the change to your profile |
| `/mywords set up a voice called essay` | Adds another voice, such as one for essays, Reddit posts or a blog |
| `/mywords rewrite this in my essay voice: <text>` | Rewrites using that voice |
| `/mywords check this against my voice: <text>` | Lists where the text drifts from your voice, without changing it |
| `/mywords check essay.md against my essay voice` | Checks a file, or several files, against one voice and against each other |
| `/mywords list my voices` | Shows every voice you have and what each one is for |
| `/mywords delete my voice` | Shows the profile file, asks you to confirm and offers a backup |
| `/mywords delete my essay voice` | Deletes just that voice, after you confirm |

### Check instead of rewrite

If you wrote most of a draft yourself, or you want to keep a long essay or paper in one voice, ask for a check instead of a rewrite:

```
/mywords check essay.md against my essay voice
```

You get a short report per file, ending in `consistent`, `some drift` or `off-voice`. Nothing changes until you say so, and then mywords rewrites only the lines it flagged. See the [essay example](#before-and-after).

### Where to use it

- Essays, papers and reports, especially when AI drafted some of the parts
- Long Reddit posts, blog posts and newsletters
- A series of posts that should sound like one writer
- Scripts and other long drafts
- Cover letters, bios and statements of purpose
- Comments and replies
- When you want several versions to pick from

It also helps if:

- **English is not your first language.** Keep the patterns that make you sound like you, and fix only the ones you call mistakes.
- **You use AI for first drafts.** Get your own voice back without rewriting every line by hand.
- **You want one consistent voice** across everything you write, whatever it is for.


Some schools, employers and websites have rules about AI-written text. Following them is up to you.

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
| `--voice NAME` | Use a named voice, such as `essay` |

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
| Extra named voices, such as `voice.essay.md` | `~/.claude/mywords/voice.<name>.md` | `~/.codex/mywords/voice.<name>.md` |
| Project-level voices, which override the shared ones | `.claude/mywords/` | `.codex/mywords/` |

### More than one voice

You can keep a separate voice for each kind of writing, for example one for essays and papers, one for Reddit and one for your blog. Set each one up with `/mywords set up a voice called <name>`. If you already have a voice, mywords can reuse the answers that rarely change, like your first language and keep-or-fix choices, and only ask for new samples.

When you rewrite, name the voice (`in my essay voice`). If you don't, mywords uses the voice whose "Use for" line fits the text and tells you which one, or asks if it's not clear.

The skill finds your profile by checking these folders itself, so no scripts are needed. If you want to check by hand, `bash skills/mywords/scripts/find_profile.sh` does the same lookup and prints the profile in use, or `NONE`. Pass `--agent claude` or `--agent codex` to choose whose folders to check, and `--name essay` for a named voice.

Start from [`profiles/voice.template.md`](skills/mywords/profiles/voice.template.md), or look at the two filled-in examples for one person: an [essay voice](skills/mywords/profiles/examples/voice.essay.example.md) and a [casual voice](skills/mywords/profiles/examples/voice.example.md).

## Structure

```
mywords/
├── skills/
│   └── mywords/          the skill itself
│       ├── SKILL.md      skill entry point, points to AGENTS.md
│       ├── AGENTS.md     the full workflow and folder map
│       ├── interview/    setup questions and keep-or-fix guide
│       ├── profiles/     voice template and two example voices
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
