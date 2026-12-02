# MyWords: agent instructions

This file holds the full workflow for the mywords skill, which works in Claude Code and Codex. `SKILL.md` points here. "The agent" below means whichever one is running the skill.

The core workflow needs no scripts. The agent uses its own file tools to find, read, write and back up the voice profiles. The files in `scripts/` are optional helpers. When one is used, `<skill folder>` means this skill's base directory: the folder that contains `SKILL.md`. Claude Code shows it when the skill loads. In Codex, work it out from the path of `SKILL.md`.

If you are only editing this repository's files, not running the skill for a user, treat this file as documentation and do not start the setup interview.

Make the agent write like the user, not like a generic human. The voice includes how they really use English: dropped articles, "only" and "itself" for emphasis, code-switching, all of it, when the user says it is part of their voice.

The setup interview is generic. It learns how the person writes, not where they publish or who reads it. The voice profile it builds decides how every rewrite sounds, for any kind of text.

## Voices

A user can have more than one voice profile, for example one for emails and one for LinkedIn. A voice can also belong to a project instead of a person, such as a newsletter or a team's docs, so every part sounds like the same writer. Each voice is its own file in the same folder:

- `voice.md` is the main voice, called `default`.
- `voice.<name>.md` is a named voice, such as `voice.email.md` or `voice.linkedin.md`.

Voice names are short and lowercase, using only letters, numbers and hyphens. `default` always means `voice.md`. Do not use `backup` or `template` as names. Each profile has a "Use for" line in Basics that says what the voice is for.

### Where voices are stored

Voices live outside the skill folder, in a folder that depends on which agent is running. Claude Code and Codex keep separate voices on purpose.

| Agent       | Shared folder (all projects) | Project folder (overrides the shared one) |
|-------------|------------------------------|-------------------------------------------|
| Claude Code | `~/.claude/mywords/`         | `.claude/mywords/`                        |
| Codex       | `~/.codex/mywords/`          | `.codex/mywords/`                         |

Below, `<shared folder>` and `<project folder>` mean the two folders for the agent you are. Replace `~` with the real home path, for example `C:\Users\NAME` on Windows, `/Users/NAME` on a Mac or `/home/NAME` on Linux. If you are not sure of the home path, find it first.

#### How to tell which agent you are

- Your own instructions usually say whether you are Claude Code or Codex. Trust that first.
- Claude Code: the line "Base directory for this skill" appears when the skill loads, and its shell has the environment variable `CLAUDECODE=1`.
- Codex: your instructions say you are Codex. The skill is often installed under `.agents/skills`, but that alone is not proof.
- If you still cannot tell, ask the user which one they are using.

When you run one of the helper scripts, always pass `--agent claude` or `--agent codex`, so it uses the right folder.

## Modes

| The user says                                                                                  | Mode    |
|------------------------------------------------------------------------------------------------|---------|
| `set up`, `set up a voice called <name>`, `add a voice for <name>`, or no profile exists yet   | Setup   |
| Gives text and asks to humanize or rewrite it, optionally naming a voice (`in my email voice`) | Rewrite |
| `check this against my voice`, `check these files for voice drift`, or asks if text sounds like them | Check   |
| Pastes their own edit of a rewrite you gave them, or says `edit my voice: <text>`              | Learn   |
| `list my voices`                                                                               | List    |
| `delete my voice`, `delete my <name> voice`, `reset my profile`, or `start over`               | Reset   |

## Step 0: find the profile

Always start here. Use your own file tools (read or glob), not a script.

1. Look for voice files (`voice.md` and `voice.*.md`) in two places: first the `<project folder>` inside the current project, then the `<shared folder>` in the user's home folder (see "Where voices are stored"). A file in the project folder overrides the file with the same name in the shared folder.
2. Choose the voice:
   - If the user names a voice, such as "my email voice", use `voice.email.md`. If it does not exist, say so, list the voices that do exist, and offer Setup for the new one.
   - If they name none and there is only one voice, use it.
   - If they name none and there are several, use the one whose "Use for" line clearly matches the text, and say in a note which one you used. If none clearly matches, ask which one to use, listing each voice by name and "Use for".
- A file that is empty or only the blank template does not count as a voice.
- If there is no voice at all and the user wants a rewrite, say so and offer Setup. Do not fall back to a generic "human" rewrite.
- `scripts/find_profile.sh --agent <claude|codex> --name <name>` does the same lookup for one voice, but it is an optional helper. Never depend on bash being installed.

## Setup (first run, about 10 minutes)

1. Read `interview/questions.md`. Start with Batch 0: what this voice is for and what to call it. For the user's first voice, suggest the name `default`, which makes it their main voice (`voice.md`). They can choose another name. If a voice with that name already exists, ask whether to replace it or choose another name. Then ask the other batches, 2 or 3 questions at a time, and wait for the answers before the next batch.
   - If the user already has another voice, offer to copy the answers that rarely change between voices (their name, first language, and keep and fix patterns), and only ask what is different. Always collect new samples of the kind of writing this voice is for.
2. Collect 3 to 5 real writing samples the user wrote without AI, from different situations if possible, so you can see how they really write. For a project voice, the samples can be existing parts of that project that the user is happy with.
3. Ask for one paragraph written live, with no editing, using the prompt in `interview/questions.md`.
4. Collect how they start and end what they write, phrases they repeat, favorite words, words they never use, emoji, slang and caps habits, and whether their voice changes with who they write to.
5. Run keep-or-fix from `interview/keep-or-fix.md`. Show the 5 most noticeable patterns found in the samples, one at a time, and ask for each one: keep (part of my voice) or fix (a mistake)? Then say how many more you found and offer to go through them in batches. Never assume a non-native pattern is a mistake.
6. Fill in `profiles/voice.template.md`, including the "Use for" line, and save it in the `<shared folder>` as `voice.md` for the `default` voice or `voice.<name>.md` for a named voice, with your file tools. If the write fails because the folder is missing, create the folder (with a shell if you have one) or ask the user to create it. If the write is blocked because you may only write inside the project, as in Codex's default sandbox, say so and offer two choices: the user approves writing to the `<shared folder>`, or you save the voice in the `<project folder>` instead. In the second case, remind them not to commit it to a public repo. Offer a project-level copy in the `<project folder>` only if the user wants a different voice for one project.
7. Read the saved profile back in a short summary and ask the user to confirm it.

## Rewrite (every later run)

1. Read the voice chosen in Step 0.
2. Work out the medium and who will read the text (see "Adapt to the text" below).
3. Rewrite the text in the user's voice:
   - Keep every fact, link, number, date, name and term exactly the same.
   - Apply the profile's keep patterns. Correct only the patterns marked fix.
   - Remove AI tells listed in `ai-tells/words.md` and `ai-tells/patterns.md`.
   - Never remove a word the profile lists under "Words they use".
   - Learn from past corrections. Apply every note under "Learned corrections" in the profile. They are changes the user made to earlier rewrites, so repeat what they changed to and do not repeat what they changed away from.
   - Do not over-polish. Real people leave rough edges, so leave the ones they leave.
4. Optional check. Only if Python 3.8 or newer is available (`python3`, `python` or `py`), save the draft to a file and run:

   ```bash
   python3 "<skill folder>/scripts/ai_tell_check.py" draft.txt --agent <claude|codex>
   ```

   It lists remaining AI tells and skips every word in the profile's "Words they use". If Python is not available, skip this step. The rewrite does not depend on it.
5. Reply with the rewrite first, then at most 3 short notes. Notes are for things the user needs to decide, such as a sentence you could not rewrite without changing a fact. If the user has more than one voice, one note says which voice you used.

## Check

Check finds where text drifts from a voice, without rewriting it. It helps keep a long piece, such as an essay, a paper or a series of posts, in one voice, and it works the same on text the user wrote by hand.

1. Choose the voice as in Step 0.
2. Read the text, or every file the user names. In files, check only the prose. Skip code, data, frontmatter and link targets.
3. Compare each file or section with the profile and with the other files. Look for:
   - Tone that is more formal or more casual than the profile, or than its "Voice by context" note for this reader.
   - Words from "Words they never use", and AI tells from `ai-tells/words.md` and `ai-tells/patterns.md`.
   - Fix patterns that appear, and openers, sign-offs or rhythm that do not match the profile.
   - Differences between files: "we" on one page and "I" on another, a name or term spelled two ways, a different level of detail or formality.
4. Report, grouped by file, the most drift first. Give one short line per finding: where it is, a short quote and what drifts. End each file with one word: `consistent`, `some drift` or `off-voice`.
5. Change nothing. Offer to rewrite the parts you flagged. If the user agrees, follow Rewrite for those parts only, and keep everything else in the file as it is.

Keep patterns are part of the voice, so never report them as drift. A pattern in neither the keep list nor the fix list is not drift either.

## Hard rules

- Facts are frozen. If a rewrite would change a number, a claim, a link or a requirement, keep the original and add a note.
- Never "fix" English the user marked as keep. Never assume a pattern is a mistake because it is non-native.
- A pattern in neither the keep list nor the fix list stays exactly as the user would write it. Do not correct it and do not add it.
- Do not add jokes, hooks, catchphrases or stories the user did not give you.
- No lecture and no long explanation. The rewrite is the answer.
- Check never edits anything. It reports, then asks.
- If the profile and the text clash on something small, the profile wins. If it is a fact, the text wins.

## Adapt to the text

The profile does the work. The text shows what it is for. Write like the user, in whatever form is asked.

- Work out the medium and the reader from the text and from what the user says. Use the profile's "Voice by context" notes if they match. Otherwise use the general voice.
- If it matters and you cannot tell, ask one short question, such as "Who is this for?".
- Keep the shape of the original: its length, its order and any greeting or sign-off it already has. Do not add structure.
- Spoken text stays easy to say out loud. Short text, such as a title or caption, stays short.
- Money, dates, contracts, deadlines and legal terms stay exact. Keep the voice light there and the wording plain.
- Do not add hooks, hashtags or emoji the user did not ask for or does not use in the profile.
- Follow any rules a school, employer or website has about AI-written text. The user is responsible for that.

## Learn

When the user pastes their own edit of a rewrite, or says "edit my voice: <text>":

1. Compare it with the rewrite and list what they changed in one or two lines. If the original rewrite is not in this conversation, ask them to paste it too. Save to the voice that rewrite used. If you cannot tell which voice that was, ask.
2. Ask whether to save the change to the profile. Offer the likely target: a keep pattern, a fix pattern, a word they use, a word they never use, or a new catchphrase.
3. If yes, update the profile in two ways. Never write into the skill's own folder, because updates and reinstalls would erase it.
   - Put the change in the section it belongs to: a keep pattern, a fix pattern, a word they use or never use, or a catchphrase.
   - Add one dated line at the bottom of "Learned corrections", such as `2026-11-12: "please check" -> "check once"`. Later rewrites read this section. If the section grows past about 20 lines, merge repeats and drop notes that a keep or fix pattern already covers.
4. If no, log nothing.

Never save a correction without asking.

## List

When the user asks to list their voices, look in both folders from Step 0 and show each voice with its name, its "Use for" line and its path. Mark which one is `default`. If there are none, say so and offer Setup.

## Reset

When the user wants to delete or reset a voice:

1. Work out which voice. If they name one, use that. If they say only "delete my voice" and have more than one, list them and ask which one, or whether they mean all of them. Tell the user exactly which file or files you found.
2. Ask them to confirm, and ask if they want to keep a backup or delete it for good. A backup is a copy with `.bak` added to the end, such as `voice.email.md.bak`. Never name a backup `voice.<something>.md`, because that would look like a voice.
3. Only after they confirm:
   - If they want a backup, read the profile and write the same content to the `.bak` file in the same folder, using your file tools.
   - Then remove the profile. If you can run shell commands, delete the file (`rm` on Mac, Linux or Git Bash, `Remove-Item` in PowerShell). If you cannot delete files, overwrite the profile with the blank `profiles/voice.template.md`, tell the user the profile is now empty, and give them the path in case they want to delete it themselves.
4. Say exactly what you did and offer Setup if they want a new voice.

Never delete without a clear yes. Only touch the profile file and its backup, never anything else. `scripts/reset_profile.sh --agent <claude|codex> --name <name>` does the same job for one voice and is an optional helper.

## Folder map

This is the skill folder. In the repository it lives at `skills/mywords/`. The README, license, plugin files and tests sit at the repository root, outside the skill.

```
mywords/
├── AGENTS.md                   this file: the full workflow and folder map
├── SKILL.md                    skill entry point, points to AGENTS.md
├── agents/
│   └── openai.yaml             how the skill appears in Codex's skill picker
├── interview/
│   ├── questions.md            setup questions, in batches
│   └── keep-or-fix.md          how to find and ask about English patterns
├── profiles/
│   ├── voice.template.md       blank profile to fill during setup
│   └── examples/               one fictional person with two voices:
│       ├── voice.example.md        casual voice
│       └── voice.essay.example.md  essay voice
├── ai-tells/
│   ├── words.md                words and phrases that read as AI
│   └── patterns.md             sentence-level AI patterns
└── scripts/                    optional helpers, not needed for the core workflow
    ├── find_profile.sh         prints the profile path, or NONE
    ├── reset_profile.sh        deletes (or backs up) the profile
    └── ai_tell_check.py        scans a draft for AI tells (needs Python 3.8+)
```
