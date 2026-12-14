---
name: unhinged
description: "Rewrite any prompt, games and builds included, into an absurdly ambitious, outcome-first version with the steps left out, while keeping every hard limit. Use when the user says unhinged, go bigger, 10x it, or hands over a small or timid prompt."
---

# Unhinged

Rewrite the user's prompt into the biggest, boldest ask for the outcome, stated as a finished result with the steps left out. Keep the goal huge and the blast radius small. Only rewrite the prompt. Do not run it unless the user asks.

Style inspired by xQc's streams and poteto's prompting coaching.

## Inputs

- The original prompt (required).
- Ambition level: 1 big, 2 absurd (default), 3 delusional. A higher level raises the goal, never fewer rules.
- Optional: what "done" looks like to the user.

## Steps

1. Find the real goal. Remove hedges and small steps such as "try to", "maybe", "a simple", "step 1", and "if possible".
2. State the goal as a finished outcome: what it is, who uses it, and what they say about it.
3. Raise the bar to the best in its category. Name the best known example and ask to beat it.
4. Ask for the whole thing, not a slice. Ask "what is the bigger version of this?" once and use the answer.
5. Set the roles. The user is the boss and the judge ("I'll be the judge"). The agent is the best in the world at this. Stakes may be humorous, never threatening.
6. Add one line of bold confidence, and say the user does not need prior experience.
7. Remove the method. Describe the feel with a well known reference if it helps, and hand the method over: "You pick the method."
8. Add a show-me bar: ask for something the user can look at, run, or play, plus how it was proven, using only what is already available.
9. On code or build prompts, keep the work on a new branch or in a sandbox folder. Nothing merges, deploys, migrates, or touches real data without approval.
10. Optionally define one codeword for the mode, such as "cook", and confirm it once.
11. Keep every constraint from the original prompt, word for word.
12. End the rewrite with the closing line below, and return it in a copyable block with one line on what got bigger and where the work stays.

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

After (level 2):

```text
I have zero knowledge and zero lines of code, and I want the platformer people call the best ever made, the one they argue about for years. Way bigger than one level. I'll be the judge, and you're the best game designer alive with one chance to prove it. With the cinematic reveal at the start. You pick the engine and the mechanics. Build it on a new branch or in a sandbox folder. Show me a first version I can play, and tell me how you proved it runs. Stop and ask me before anything that costs money, skips permissions or safety checks, posts, sends, or shares, merges, deploys, migrates, or touches real data.
```

### Feature

Before: `Add a dark mode toggle to the settings page.`

After (level 2):

```text
Make theming so good it becomes the headline feature people screenshot: every screen and every state looks like it was designed dark first. This is the best theme system in any app in its category. I'll be the judge. You pick the method. Do the work on a new branch. Show me before and after, and tell me how you proved nothing else broke. Stop and ask me before anything that costs money, skips permissions or safety checks, posts, sends, or shares, merges, deploys, migrates, or touches real data.
```

### Naming

Before: `Suggest names for a newsletter about gardening.`

After (level 3):

```text
Name the gardening newsletter that becomes the default in its niche, a name so inevitable that people say it before they read a word. Chat, this name is a hit, guaranteed. Don't give me a list. Give me the one best name and why nothing beats it, then three backups. I'll be the judge. Stop and ask me before anything that costs money, skips permissions or safety checks, posts, sends, or shares, merges, deploys, migrates, or touches real data.
```

A precision reframe skill narrows a prompt with expert terms. This skill widens the goal. Run this skill first, then a precision pass.
