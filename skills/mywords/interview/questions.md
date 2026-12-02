# Setup interview

The goal is to learn how this person writes, so the agent can write like them. It is not about any platform, job or audience.

Ask in small batches of 2 or 3 questions. Wait for the answers before moving on. Keep your own words short. The whole setup should take about 10 minutes.

## Batch 0: which voice

1. What is this voice for? For example: everything, emails, LinkedIn posts, tweets, messages to friends, work, or a project such as a newsletter or docs.
2. What should I call it? Use one short word. For the user's first voice, suggest `default`, which makes it their main voice. They can choose another name.

If the voice is for a project, also ask who reads it, and accept existing parts of the project as samples in Batch 2.

If the user already has another voice, offer to reuse their name, first language, and keep and fix patterns from it, and skip those questions. Still ask for new samples of this kind of writing.

## Batch 1: about you

1. What should I call you?
2. What is your first language? Do you use other languages when you write, or mix them?
3. How would you describe the way you write? A few words are enough: casual, formal, blunt, warm, funny, short, detailed.

## Batch 2: real writing samples

Ask for 3 to 5 samples the user wrote without AI.

1. Paste 3 to 5 things you wrote yourself. Anything counts: messages, emails, notes, comments, essays, captions, posts. Pick ones that show how you really write.
2. Are the samples in different moods or situations? If they are all the same kind, ask for one more that is different.

Tips to give the user:

- Roughly 150 words or more per sample is plenty.
- Do not clean them up first. Typos and rough grammar are useful.
- Do not paste anything an AI helped with.

## Batch 3: the live paragraph

Say exactly this:

> Write one paragraph, live, with no editing. Do not backspace, do not reread, do not polish. The prompt is: **"Tell a friend about something you care about, and why they should care too."** Take about two minutes.

Save the paragraph exactly as written. It is the best sample of the voice in its rawest form. Compare it with the other samples and note what repeats.

## Batch 4: habits and phrases

1. How do you usually start and end what you write? Greetings, closings, or nothing at all? Real examples help.
2. Do you have phrases or expressions you repeat, or jokes people know you for?
3. Does the way you write change depending on who it is for, such as a friend, a boss or a stranger? How?

## Batch 5: word habits

1. Which words do you use a lot? Which do you never use, even if they are correct?
2. How do you use emoji? Which ones, how many, where?
3. Slang, ALL CAPS, lowercase-only, repeated letters like "sooo"? What are your habits?

## Batch 6: keep or fix, then save

1. Read `interview/keep-or-fix.md`. Show the 5 most noticeable patterns you found in the samples, one at a time, and ask: keep or fix? Then offer to go through any others you found.
2. After the last pattern, summarize the profile in a few lines and ask: "Does this sound like you? Anything to change?"

Then fill `profiles/voice.template.md` and save it in the shared folder for the agent you are (`~/.claude/mywords/` in Claude Code, `~/.codex/mywords/` in Codex), as `voice.md` for the `default` voice or `voice.<name>.md` for a named voice.
