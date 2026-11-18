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
