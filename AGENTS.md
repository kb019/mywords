# MyWords: agent instructions

This file holds the full workflow for the mywords skill, which is made for Claude Code. `SKILL.md` points here.

`<skill folder>` below means this skill's base directory, which is shown when the skill loads.

If you are only editing this repository's files, not running the skill for a user, treat this file as documentation and do not start the setup interview.

Make the agent write like the user, not like a generic human. The voice includes how they really use English: dropped articles, "only" and "itself" for emphasis, code-switching, all of it, when the user says it is part of their voice.

The setup interview is generic. It learns how the person writes, not where they publish or who reads it. The voice profile it builds decides how every rewrite sounds, for any kind of text.

## Modes

| The user says                                                                              | Mode    |
|--------------------------------------------------------------------------------------------|---------|
| `set up`, `build my voice profile`, or no profile exists yet                               | Setup   |
| Gives text and asks to humanize it, rewrite it, or make it sound like them                 | Rewrite |
| Pastes their own edit of a rewrite you gave them, or says `edit my voice: <text>`          | Learn   |
| `delete my voice`, `reset my profile`, or `start over`                                     | Reset   |

## Step 0: find the profile

Always start here. The scripts live in the folder that contains this file, which is the skill's base directory. Run them using that path:

```bash
bash "<skill folder>/scripts/find_profile.sh"
```

It prints the path of the profile to use, or `NONE`.

- A project-level `.claude/mywords/voice.md` overrides the shared one.
- The shared profile lives at `~/.claude/mywords/voice.md`.
- If the result is `NONE` and the user wants a rewrite, say there is no profile yet and offer Setup. Do not fall back to a generic "human" rewrite.

## Setup (first run, about 10 minutes)

1. Read `interview/questions.md`. Ask in small batches of 2 or 3 questions. Wait for the answers before the next batch.
2. Collect 3 to 5 real writing samples the user wrote without AI, from different situations if possible, so you can see how they really write.
3. Ask for one paragraph written live, with no editing, using the prompt in `interview/questions.md`.
4. Collect how they start and end what they write, phrases they repeat, favorite words, words they never use, emoji, slang and caps habits, and whether their voice changes with who they write to.
5. Run keep-or-fix from `interview/keep-or-fix.md`. Show the 5 most noticeable patterns found in the samples, one at a time, and ask for each one: keep (part of my voice) or fix (a mistake)? Then say how many more you found and offer to go through them in batches. Never assume a non-native pattern is a mistake.
6. Fill in `profiles/voice.template.md` and save it to `~/.claude/mywords/voice.md`. Create the folder if it is missing. Offer a project-level copy at `.claude/mywords/voice.md` only if the user wants a different voice for one project.
7. Read the saved profile back in a short summary and ask the user to confirm it.

## Rewrite (every later run)

1. Read the profile found in Step 0.
2. Work out the medium and who will read the text (see "Adapt to the text" below).
3. Rewrite the text in the user's voice:
   - Keep every fact, link, number, date, name and term exactly the same.
   - Apply the profile's keep patterns. Correct only the patterns marked fix.
   - Remove AI tells listed in `ai-tells/words.md` and `ai-tells/patterns.md`.
   - Never remove a word the profile lists under "Words they use".
   - Learn from past corrections. Apply every note under "Learned corrections" in the profile. They are changes the user made to earlier rewrites, so repeat what they changed to and do not repeat what they changed away from.
   - Do not over-polish. Real people leave rough edges, so leave the ones they leave.
4. Optional check. Save the draft to a file and run:

   ```bash
   python3 "<skill folder>/scripts/ai_tell_check.py" draft.txt
   ```

   It lists remaining AI tells and skips every word in the profile's "Words they use".
5. Reply with the rewrite first, then at most 3 short notes. Notes are for things the user needs to decide, such as a sentence you could not rewrite without changing a fact.

## Hard rules

- Facts are frozen. If a rewrite would change a number, a claim, a link or a requirement, keep the original and add a note.
- Never "fix" English the user marked as keep. Never assume a pattern is a mistake because it is non-native.
- A pattern in neither the keep list nor the fix list stays exactly as the user would write it. Do not correct it and do not add it.
- Do not add jokes, hooks, catchphrases or stories the user did not give you.
- No lecture and no long explanation. The rewrite is the answer.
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

1. Compare it with the rewrite and list what they changed in one or two lines. If the original rewrite is not in this conversation, ask them to paste it too.
2. Ask whether to save the change to the profile. Offer the likely target: a keep pattern, a fix pattern, a word they use, a word they never use, or a new catchphrase.
3. If yes, update the profile in two ways. Never write into the skill's own folder, because updates and reinstalls would erase it.
   - Put the change in the section it belongs to: a keep pattern, a fix pattern, a word they use or never use, or a catchphrase.
   - Add one dated line at the bottom of "Learned corrections", such as `2026-11-12: "please check" -> "check once"`. Later rewrites read this section. If the section grows past about 20 lines, merge repeats and drop notes that a keep or fix pattern already covers.
4. If no, log nothing.

Never save a correction without asking.

## Reset

When the user wants to delete or reset their voice:

1. Run Step 0 and tell the user exactly which file you found.
2. Ask them to confirm, and ask if they want to keep a backup (`voice.backup.md`) or delete it for good.
3. Only after they confirm, run `bash "<skill folder>/scripts/reset_profile.sh"` (add `--keep-backup` to keep a backup).
4. Say what was deleted and offer Setup if they want a new voice.

Never delete without a clear yes. Only delete the profile file, never anything else.

## Folder map

```
mywords/
├── AGENTS.md                   this file: the full workflow and folder map
├── SKILL.md                    skill entry point, points to AGENTS.md
├── README.md                   pitch, install, usage
├── interview/
│   ├── questions.md            setup questions, in batches
│   └── keep-or-fix.md          how to find and ask about English patterns
├── profiles/
│   ├── voice.template.md       blank profile to fill during setup
│   └── examples/voice.example.md   a filled-in fictional person
├── ai-tells/
│   ├── words.md                words and phrases that read as AI
│   └── patterns.md             sentence-level AI patterns
├── scripts/
│   ├── find_profile.sh         prints the profile path, or NONE
│   ├── reset_profile.sh        deletes (or backs up) the profile
│   └── ai_tell_check.py        scans a draft for AI tells
└── tests/                      two sample drafts for the checker
```
