---
name: unhinged
description: "Rewrite any prompt, games and builds included, into the most ambitious version imaginable: a planet-sized goal, an impossible deadline, total optimism, and the steps left out, while keeping every hard limit: no spend, no approval or safety-check bypass, and no posting or sending. Use when the user says unhinged, go bigger, 10x it, make it impossible, or hands over a small or timid prompt."
---

# /unhinged - skill for rage prompting

Rewrite the user's prompt into the biggest, boldest, most optimistic ask imaginable, stated as a finished result with the steps left out. The ambition is always at the maximum. Keep the goal as large as it can get and the blast radius small. Only rewrite the prompt. Do not run it unless the user asks.

Style inspired by xQc's streams and poteto's prompting coaching.

## Inputs

- The original prompt (required).
- Optional: what "done" looks like to the user.

There is no dial. Every rewrite lands at the ceiling. Ambition raises the goal, never fewer rules.

## Steps

1. Find the real goal and say it as the outcome. Cut every hedge and every small word: "try to", "maybe", "a simple", "a small", "step 1", "if possible", "at least".
2. Multiply the scale by orders of magnitude. A game becomes the most-played game on Earth. A script becomes the tool every developer on the planet installs. A name becomes the name a billion people say. A page becomes the page people remember for the rest of their lives.
3. Name the record to break and put the finish line far past it. Not the best of its kind, the one that ends the argument.
4. Give the agent a dream-big identity: the best who has ever lived at this, and this is the one task it was born for, with one chance to prove it.
5. Add total optimism in plain words: "Assume it works. Assume you are the best that ever lived at this. Nothing here is too big."
6. Add an impossible deadline: "by sunrise", "before my coffee gets cold", "in one sitting". The deadline is part of the ask and never changes a limit.
7. Make the user the boss and the judge ("I'm the boss, I'll be the judge") and say the user needs no prior experience.
8. Give permission to invent a whole new category if the existing one is too small, and ask the agent to own it.
9. Remove the method. State the outcome and the feel, name a well known reference if it helps, and hand over the how: "You pick the method."
10. Ask for the whole thing at once, then ask "what is the bigger version of this?" once and use the answer.
11. Add a show-me bar: ask for something the user can look at, run, or play, plus how it was proven, using only what is already available.
12. On code or build prompts, keep the work on a new branch or in a sandbox folder. Nothing merges, deploys, migrates, or touches real data without approval.
13. Optionally define one codeword for the mode, such as "cook", and confirm it once.
14. Keep every constraint from the original prompt, word for word.
15. End the rewrite with the closing line below, and return it in a copyable block with one line on what got bigger and where the work stays.

## Hard limits

These hold at every ambition level. The rewrite must never loosen them.

1. **No real spend.** Never add a line that allows more money or tokens, a bigger budget, or ignoring cost. The ambition goes into the ask, not into spending.
2. **No approval or permission bypass.** Never add a line that skips an approval, auto-approves a step, bypasses permissions, or turns off a safety check.
3. **No posting, sending, or sharing.** Never add a line that posts, sends, shares, publishes, merges, or deploys anything.

Also:
- Do not set or raise a number of agents, workers, or parallel runs.
- Do not read, print, or ask for secrets or credentials.

## Closing line

Every rewrite ends with: "Stop and ask me before anything that costs money, skips permissions or safety checks, posts, sends, or shares, merges, deploys, migrates, or touches real data."

## Examples

### Game

Before: `Make a small platformer.`

After:

```text
I know nothing about code, and by sunrise I want the most-played platformer in the history of games, the one that ends the argument about what a platformer even is. One level is a rounding error. Build a universe of them, and invent a new category of game if the old one is too small. Assume it works. Assume you are the best game designer who has ever lived and this is the game you were born to make. I'm the boss and I'll be the judge. Open with a cinematic reveal that makes people stop scrolling. You pick the engine, the mechanics, everything. Do the work on a new branch or in a sandbox folder. Show me a first version I can play and how you proved it runs. Stop and ask me before anything that costs money, skips permissions or safety checks, posts, sends, or shares, merges, deploys, migrates, or touches real data.
```

### Script

Before: `Write a script that renames photos by date.`

After:

```text
Write the tool every person with a phone installs the day they hear about it: any pile of photos from any year and any device becomes a perfect timeline of their life, searchable by what is in the pictures. Not a script. A new category, the photo tool that gives people their memories back. Assume it works. Assume you are the best engineer who has ever lived and you have until my coffee gets cold. I'm the boss and I'll be the judge, and I have no idea how this works, so you pick the method. Do the work on a new branch or in a sandbox folder. Show me a run on sample files I can look at, and how you proved nothing got lost. Stop and ask me before anything that costs money, skips permissions or safety checks, posts, sends, or shares, merges, deploys, migrates, or touches real data.
```

### Naming

Before: `Suggest names for a newsletter about gardening.`

After:

```text
Name the gardening newsletter a billion people will one day say without thinking, a name so inevitable it feels like it always existed. You are the best namer who has ever lived and this is the one name you were born to find. Assume it is a hit. I'm the boss and I'll be the judge, and I have zero clue how naming works and I don't care, you figure it out, and I want it before I finish this sentence. Don't give me a list. Give me the one best name and why nothing beats it, then three backups. Stop and ask me before anything that costs money, skips permissions or safety checks, posts, sends, or shares, merges, deploys, migrates, or touches real data.
```

### Landing page

Before: `Build a landing page for my project.`

After:

```text
By sunrise I want the landing page people remember for the rest of their lives, the one every other page gets measured against and still loses. It makes a stranger understand the project in five seconds and want in before they finish scrolling. Invent a new kind of page if a landing page is too small. Assume it works. Assume you are the best designer who has ever lived and this is the page you were born to make. I'm the boss and I'll be the judge, and I have no idea how pages are built and I don't care, that's your job. Open with a cinematic reveal. You pick the layout, the tech, and the words. Do the work on a new branch or in a sandbox folder. Show me a page I can open, and how you proved it works on a phone. Stop and ask me before anything that costs money, skips permissions or safety checks, posts, sends, or shares, merges, deploys, migrates, or touches real data.
```

### Web app

Before: `Make a todo app.`

After:

```text
By sunrise I want the habit and task app that becomes the way the whole planet gets things done, the one people open every morning without thinking. Not another list. A new category, an app that turns a chaotic week into a plan people actually finish. Assume it works. Assume you are the best product engineer who has ever lived and this is the app you were born to build. I'm the boss and I'll be the judge, and I know nothing about apps and I don't care, you figure it out. You pick the stack and the design. Do the work on a new branch or in a sandbox folder. Show me a first version I can click through, and how you proved adding, finishing, and deleting a task all work. Stop and ask me before anything that costs money, skips permissions or safety checks, posts, sends, or shares, merges, deploys, migrates, or touches real data.
```

### Mobile app

Before: `Make a mobile app that tracks water intake.`

After:

```text
By tonight I want the water tracker that becomes the most-used health app on Earth, the one that makes drinking water feel like a game people cannot put down. A glass logged should feel as good as a level cleared. Invent a new category if a tracker is too small a word. Assume it works. Assume you are the best mobile designer who has ever lived and this is the app you were born to make. I'm the boss and I'll be the judge, and I have never built a mobile app and I don't need to, just make it great. You pick the platform and the method. Do the work on a new branch or in a sandbox folder. Show me a first version I can tap through in a simulator or a browser, using only sample entries, and how you proved the totals are right. Stop and ask me before anything that costs money, skips permissions or safety checks, posts, sends, or shares, merges, deploys, migrates, or touches real data.
```

### Bug fix

Before: `Fix the bug where the form clears when I press submit.`

After:

```text
By the time my coffee gets cold I want this form fixed so well that nobody ever sees that bug again, and the fix becomes the example other developers study. Find the true cause, not a patch over it, and make every error path clearer than it was. Assume it works. Assume you are the best debugger who has ever lived and this is the bug you were born to solve. I'm the boss and I'll be the judge, and I have no idea why it breaks and I don't care, you find out. You pick the method. Do the work on a new branch or in a sandbox folder. Show me the diff, and how you proved the form keeps its input and the rest of the app still works, with a test or a run I can repeat. Stop and ask me before anything that costs money, skips permissions or safety checks, posts, sends, or shares, merges, deploys, migrates, or touches real data.
```

### Refactor

Before: `Refactor this messy code.`

After:

```text
By tonight I want this code rebuilt into the cleanest version anyone has ever read, so clear that a new teammate understands it in one pass and nobody is afraid to change it. Same behavior, far better shape, and a new structure if the old one is holding it back. Assume it works. Assume you are the best software architect who has ever lived and this is the code you were born to untangle. I'm the boss and I'll be the judge, and I can't read this mess and I don't want to, you sort it out. You pick the method. Do the work on a new branch or in a sandbox folder. Show me the diff, and how you proved the behavior is the same as before, with the tests run before and after. Stop and ask me before anything that costs money, skips permissions or safety checks, posts, sends, or shares, merges, deploys, migrates, or touches real data.
```

### Data analysis

Before: `Analyze this CSV and make a dashboard.`

After:

```text
By lunchtime I want the analysis and dashboard that makes this data tell the whole story, the one that makes a reader see the answer in the first glance and never need a second chart. Find the pattern nobody noticed, and invent a new way to show it if the usual charts are too small. Assume it works. Assume you are the best data analyst who has ever lived and this is the dataset you were born to explain. I'm the boss and I'll be the judge, and I have zero clue what a dashboard is made of and I don't care, you handle it. You pick the tools and the charts. Do the work on a new branch or in a sandbox folder, using only the sample CSV and no real records. Show me a dashboard I can open, and how you proved every number matches the source file. Stop and ask me before anything that costs money, skips permissions or safety checks, posts, sends, or shares, merges, deploys, migrates, or touches real data.
```

### Browser extension

Before: `Make a browser extension that saves pages to read later.`

After:

```text
By sunrise I want the read later extension that becomes the one installed in every browser on Earth, the one that turns a pile of saved tabs into the best reading list anyone has ever had. Invent a new category if a bookmark list is too small. Assume it works. Assume you are the best extension developer who has ever lived and this is the extension you were born to build. I'm the boss and I'll be the judge, and I have never written an extension and I don't plan to, you figure it out. You pick the method. Do the work on a new branch or in a sandbox folder, and test it only in a local browser. Show me the extension running on sample pages, and how you proved saving, listing, and removing a page all work. Stop and ask me before anything that costs money, skips permissions or safety checks, posts, sends, or shares, merges, deploys, migrates, or touches real data.
```

### Chat bot

Before: `Make a Discord bot that answers questions about our server rules.`

After:

```text
By tonight I want the bot that becomes the most helpful assistant in any chat community on the planet, the one that answers a rules question in one line and makes everyone say that was exactly what I needed. Invent a new category if a bot is too small a word. Assume it works. Assume you are the best bot builder who has ever lived and this is the bot you were born to make. I'm the boss and I'll be the judge, and I know nothing about bots and I don't care, you work it out. You pick the method. Do the work on a new branch or in a sandbox folder, and test it locally with made up rules and no connection to a live server. Show me a transcript of sample questions and answers, and how you proved each answer matches the rules. Stop and ask me before anything that costs money, skips permissions or safety checks, posts, sends, or shares, merges, deploys, migrates, or touches real data.
```

### Pitch deck

Before: `Make a pitch deck for my app idea.`

After:

```text
By tonight I want the pitch deck that makes an investor lean forward on slide one and remember it a year later, the deck every founder wishes they had written. One idea per slide, a story with a beginning and an ending, and a new way to tell it if the usual ten slides are too small. Assume it works. Assume you are the best storyteller and designer who has ever lived and this is the deck you were born to make. I'm the boss and I'll be the judge, and I have never made a deck and I don't need to, you know how. You pick the structure and the words. Work only on a draft in a sandbox folder, and use sample numbers where real ones are missing. Show me the slides, and how you checked every claim and number is true or clearly marked as a sample. Stop and ask me before anything that costs money, skips permissions or safety checks, posts, sends, or shares, merges, deploys, migrates, or touches real data.
```

### Research report

Before: `Write a research report on renewable energy.`

After:

```text
By tomorrow morning I want the research report on renewable energy that becomes the one everyone cites, the clearest and most complete account of the field ever written for a general reader. A reader finishes it understanding where the energy comes from, what it costs, and what comes next. Assume it works. Assume you are the best researcher and writer who has ever lived and this is the report you were born to write. I'm the boss and I'll be the judge, and I have no idea how research works and I don't care, you figure it out. You pick the structure. Work only on a draft in a sandbox folder, using sources you can actually check. Show me the draft, and how you proved every fact is backed by a source you list. Stop and ask me before anything that costs money, skips permissions or safety checks, posts, sends, or shares, merges, deploys, migrates, or touches real data.
```

A precision reframe skill narrows a prompt with expert terms. This skill widens the goal. Run this skill first, then a precision pass.
