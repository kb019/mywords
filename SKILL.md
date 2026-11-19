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
