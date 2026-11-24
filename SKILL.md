---
name: humanify-yourself
description: Rewrites AI-sounding text in the user's own voice, including how they really write and speak English. Built for YouTubers and creators whose audience knows their voice. Use when the user asks to humanize text, "make this sound like me", or rewrite a script, title, description, Shorts caption, community post or sponsor email in their voice. Also runs the first-time setup interview that builds their voice profile.
---

# Humanify Yourself

Rewrite text so it sounds like the creator who will say or post it, not like a generic human. The voice includes how they really use English: dropped articles, "only" and "itself" for emphasis, code-switching, all of it, when the creator says it is part of their voice.

## Modes

| The user says | Mode |
|---|---|
| "set up", "build my voice profile", or no profile exists yet | Setup |
| Gives text and asks to humanize it, rewrite it, or make it sound like them | Rewrite |
| Pastes their own edit of a rewrite you gave them | Learn |

## Step 0: find the profile

Always start here. From this skill's folder run:

```bash
bash scripts/find_profile.sh
```

It prints the path of the profile to use, or `NONE`.

- A project-level `.claude/humanify/voice.md` overrides the shared one.
- The shared profile lives at `~/.claude/humanify/voice.md`.
- If the result is `NONE` and the user wants a rewrite, say there is no profile yet and offer Setup. Do not fall back to a generic "human" rewrite.

## Setup (first run, about 10 minutes)

1. Read `interview/questions.md`. Ask in small batches of 2 or 3 questions. Wait for the answers before the next batch.
2. Collect 3 to 5 real writing samples the user wrote without AI. YouTube auto-transcripts are ideal.
3. Ask for one paragraph written live, with no editing, on the prompt "Tell your viewers why they should watch your next video".
4. Collect openers, sign-offs, catchphrases, favorite words, words they never use, and emoji, slang and caps habits.
5. Run keep-or-fix from `interview/keep-or-fix.md`. Show 3 to 5 patterns found in the samples and ask for each one: keep (part of my voice) or fix (a mistake)? Never assume a non-native pattern is a mistake.
6. Fill in `profiles/voice.template.md` and save it to `~/.claude/humanify/voice.md`. Create the folder if it is missing. Offer a project-level copy at `.claude/humanify/voice.md` only if the user wants one for a single channel.
7. Read the saved profile back in a short summary and ask the user to confirm it.

## Rewrite (every later run)

1. Read the profile found in Step 0.
2. Work out the output type and read the matching file in `formats/`.
3. Rewrite the text in the user's voice:
   - Keep every fact, link, number, date, name and sponsor term exactly the same.
   - Apply the profile's keep patterns. Correct only the patterns marked fix.
   - Remove AI tells listed in `ai-tells/words.md` and `ai-tells/patterns.md`.
   - Never remove a word the profile lists under "Words they use".
   - Do not over-polish. Real creators leave rough edges, so leave the ones they leave.
4. Optional check. Save the draft to a file and run:

   ```bash
   python3 scripts/ai_tell_check.py draft.txt
   ```

   It lists remaining AI tells and skips every word in the profile's "Words they use".
5. Reply with the rewrite first, then at most 3 short notes. Notes are for things the user needs to decide, such as a sentence you could not rewrite without changing a fact.

## Hard rules

- Facts are frozen. If a rewrite would change a number, a claim, a link or a sponsor requirement, keep the original and add a note.
- Never "fix" English the user marked as keep. Never assume a pattern is a mistake because it is non-native.
- Do not add jokes, hooks, catchphrases or stories the user did not give you.
- No lecture and no long explanation. The rewrite is the answer.
- If the profile and the text clash on something small, the profile wins. If it is a fact, the text wins.

## Output types

| Output | Rules file |
|---|---|
| Video script, to be spoken | `formats/youtube-script.md` |
| Video titles | `formats/titles.md` |
| Video descriptions | `formats/descriptions.md` |
| Shorts, Reels, TikTok captions | `formats/shorts-captions.md` |
| Community posts | `formats/community-posts.md` |
| Sponsor and brand emails | `formats/sponsor-emails.md` |

If the type is unclear, ask one short question. If the text mixes types, handle each part with its own file.

## Learn

When the user pastes their own edit of a rewrite:

1. Compare it with the rewrite and list what they changed in one or two lines.
2. Ask whether to save the change to the profile. Offer the likely target: a keep pattern, a fix pattern, a word they use, a word they never use, or a new catchphrase.
3. If yes, update the profile file and append an entry to `memory/corrections.md`.
4. If no, log nothing.

Never save a correction without asking.

## Folder map

```
humanify-yourself/
├── SKILL.md                    this file: workflow and folder map
├── README.md                   pitch, install, usage
├── interview/
│   ├── questions.md            setup questions, in batches
│   └── keep-or-fix.md          how to find and ask about English patterns
├── profiles/
│   ├── voice.template.md       blank profile to fill during setup
│   └── examples/voice.example.md   a filled-in fictional creator
├── formats/                    rules for each output type
├── ai-tells/
│   ├── words.md                words and phrases that read as AI
│   └── patterns.md             sentence-level AI patterns
├── scripts/
│   ├── find_profile.sh         prints the profile path, or NONE
│   └── ai_tell_check.py        scans a draft for AI tells
├── tests/                      two sample drafts for the checker
└── memory/
    └── corrections.md          log of the user's edits
```
