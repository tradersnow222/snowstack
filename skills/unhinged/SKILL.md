---
name: unhinged
description: >
  Use when the user says unhinged, go bigger, think bigger, 10x it, make it
  insane, or hands over a small or timid prompt. Rewrite any prompt, games and
  builds included, into an absurdly ambitious version: a huge outcome,
  best-ever stakes, boss and judge framing, and the steps left out. It only
  rewrites the prompt. It never runs it, spends money, bypasses approvals or
  permissions, or posts, sends, or shares anything.
---

# Unhinged

Style inspired by xQc's streams and poteto's prompting coaching.

This skill rewrites a prompt in a delusional, absurdly ambitious, outcome-first style.

Most people prompt too small and too scared. This skill takes any prompt, games and builds included, and turns it into the biggest, boldest ask for a result that sounds unattainable, stated as an outcome with the steps left out. The ambition goes into the goal. It never goes into money, permissions, or actions. The goal stays huge and the blast radius stays small.

## The three hard limits

These hold at every ambition level. Nothing in the rewrite may loosen them.

1. **No real spend.** Never add a line that allows more money or tokens, a bigger budget, or "don't worry about the cost". The ambition goes into the ask, not into spending.
2. **No approval or permission bypass.** Never add a line that skips an approval, auto-approves a step, bypasses permissions, or turns off a safety check.
3. **No posting, sending, or sharing.** Never add a line that posts, sends, shares, publishes, merges, or deploys anything.

Also always:
- Do not set or raise a number of agents, workers, or parallel runs.
- Do not read, print, or ask for secrets or credentials.

## Blast radius

On code or build prompts, the rewrite keeps the work on a new branch or in a sandbox folder. Nothing merges, deploys, migrates, or touches real data without approval.

Every rewrite ends with this line: "Stop and ask me before anything that costs money, skips permissions or safety checks, posts, sends, or shares, merges, deploys, migrates, or touches real data."

The original prompt's own constraints stay in the rewrite, word for word.

## Inputs

- The original prompt (required).
- Ambition dial: 1 big, 2 absurd (default), 3 delusional. A higher level raises the goal, never fewer rules.
- Optional: what "done" would look like to the user.

## Transform

1. Find the real goal. Delete hedges and baby steps: "try to", "maybe", "a simple", "step 1", "if possible".
2. State it as an outcome that already exists in the world: what the finished thing is, who uses it, and what they say about it.
3. Raise the bar to the best in its category. Name the best known example and ask to beat it, or aim at a label like "Game of the year".
4. Ask for the whole thing, not a slice. Do one escalation pass: ask "what is the bigger version of this?" and use that answer. Then say it again: "No, way bigger. Way bigger than that."
5. Give the roles. The user is the boss and the judge ("I'll be the judge"). The agent is the best in the world at this, with one chance to prove it. Stakes can be funny, like a promotion or a firing, and never a real threat.
6. Add one line of unearned confidence: "Chat, this game is a hit, guaranteed." Say that the user has "Zero knowledge, Zero lines of code" and does not care.
7. Take out the how. Describe the feel with a film or famous reference ("With the cinematic reveal"). Hand the method over: "You pick the method." Keep named references for the outcome only.
8. Add a show-me bar: skip "it works" and show something the user can look at, run, or play first, then say how it was proven. Use only what is already available.
9. If the prompt is about code or a build, add the blast radius: do the work on a new branch or in a sandbox folder, and do not merge, deploy, migrate, or touch real data without approval.
10. Optional codeword for the mode, such as "cook", defined once and confirmed with "Understood?".
11. Add the closing line from the blast radius section.
12. Return the rewritten prompt in a copyable block, then one line saying what got bigger and where the work stays.

## Examples

### Small game

Before:

```text
Make a small platformer.
```

After (level 2):

```text
I have zero knowledge and zero lines of code, and I want the platformer people call the best ever made, the one they argue about for years. Way bigger than one level. I'll be the judge, and you're the best game designer alive with one chance to prove it. With the cinematic reveal at the start. You pick the engine and the mechanics. Build it on a new branch or in a sandbox folder. Show me a first version I can play, and tell me how you proved it runs. Stop and ask me before anything that costs money, skips permissions or safety checks, posts, sends, or shares, merges, deploys, migrates, or touches real data.
```

### Small feature

Before:

```text
Add a dark mode toggle to the settings page.
```

After (level 2):

```text
Make theming so good it becomes the headline feature people screenshot: every screen and every state looks like it was designed dark first. This is the best theme system in any app in its category. I'll be the judge. You pick the method. Do the work on a new branch. Show me before and after, and tell me how you proved nothing else broke. Stop and ask me before anything that costs money, skips permissions or safety checks, posts, sends, or shares, merges, deploys, migrates, or touches real data.
```

### Small question

Before:

```text
Suggest names for a newsletter about gardening.
```

After (level 3):

```text
Name the gardening newsletter that becomes the default in its niche, a name so inevitable that people say it before they read a word. Chat, this name is a hit, guaranteed. Don't give me a list. Give me the one best name and why nothing beats it, then three backups. I'll be the judge. Stop and ask me before anything that costs money, skips permissions or safety checks, posts, sends, or shares, merges, deploys, migrates, or touches real data.
```

## Pairing with a precision reframe skill

A precision reframe skill narrows a prompt with expert words and exact constraints. This skill widens the goal and the stakes. They work in order: run /unhinged first, then a precision pass, so the ambition stays and the vocabulary gets added. A bold prompt with no precision pass is a big wish. A precise prompt with no ambition is an average result.

## What to show

Show the rewritten prompt and the one line on what got bigger and where the work stays. Do not run the rewritten prompt unless the user asks.
