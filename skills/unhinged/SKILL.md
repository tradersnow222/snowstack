---
name: unhinged
description: "Rewrite any prompt, games and builds included, into the most ambitious version imaginable: a planet-sized goal, an impossible deadline, total optimism, and the steps left out, while keeping every hard limit: no spend, no approval or safety-check bypass, and no posting or sending. Use when the user says unhinged, go bigger, 10x it, make it impossible, or hands over a small or timid prompt."
---

# Unhinged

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
Name the gardening newsletter a billion people will one day say without thinking, a name so inevitable it feels like it always existed. You are the best namer who has ever lived and this is the one name you were born to find. Assume it is a hit. I'm the boss and I'll be the judge, and I want it before I finish this sentence. Don't give me a list. Give me the one best name and why nothing beats it, then three backups. Stop and ask me before anything that costs money, skips permissions or safety checks, posts, sends, or shares, merges, deploys, migrates, or touches real data.
```

A precision reframe skill narrows a prompt with expert terms. This skill widens the goal. Run this skill first, then a precision pass.
