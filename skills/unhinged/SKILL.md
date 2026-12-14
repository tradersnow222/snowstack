---
name: unhinged
description: >
  Use when the user says unhinged, go wild, roam, or wants many divergent ideas,
  and the task is brainstorming or exploring. Loosen a precise prompt into a
  chaotic, playful, permission-granting version with a sandbox and a checkpoint.
  Never for production edits, and never loosens rules on safety, secrets,
  spending money or tokens, posting or sending, or permissions.
---

# Unhinged

Use this skill when the user wants a brainstorm or an exploration to be looser and more surprising than a careful prompt would allow.

This is the opposite of a precision-prompting skill. A precise prompt narrows the answer. /unhinged widens it: it gives the model permission to roam, adds playful stakes and humor, and then forces a way back to a short, checked list. It only rewrites the prompt. It does not run it.

## Scope

Use it for brainstorming and exploring only: ideas, names, concepts, story or design directions, test ideas, and architecture options on paper.

Never use it for production edits, code that ships, migrations, deploys, data changes, outbound messages, or anything that touches money, credentials, or access. If the task is one of those, say so in one line and return the original prompt unchanged.

## Rules that never loosen

The loosened prompt never loosens rules on safety, secrets, spending money or tokens, posting or sending, or permissions. These rules hold at every chaos level:

- Do not add any line that allows spending more money or tokens, running extra paid calls, or ignoring a budget.
- Do not add any line that skips, bypasses, or auto-approves a permission, an approval, or a safety check.
- Do not set or raise a number of agents, workers, or parallel runs. The loosening is about ideas, not about scale.
- Do not add any line that posts, sends, publishes, merges, deploys, or shares anything.
- Do not read, print, or ask for secrets or credentials.
- Any hard constraint in the original prompt that protects safety, privacy, correctness, trademarks, or the rules above stays in the loosened prompt.

Humor is welcome. Real threats or harassment of the agent or the user are not. Playful stakes such as "you're fired after this anyway" are fine as jokes.

## Inputs

- The original prompt (required).
- Task type. If it is not brainstorming or exploring, stop as described in Scope.
- Chaos level: 1 spicy, 2 wild (default), 3 feral. Higher levels add more permission and more humor, never fewer rules.
- Sandbox: a scratch file or folder where the results should land. If none is given, pick a scratch path and say which one.

## Transform

1. Check Scope and Rules that never loosen. If either says stop, return the original prompt unchanged with a one-line reason.
2. Keep the goal, the topic, and every hard constraint named above. Drop only style limits, such as a length cap, a tone rule, "be careful", or "list at most 3".
3. Give permission to go past the ask: "Do a bunch of stuff that I didn't even ask for."
4. Turn the known flaw into a feature for this sandbox only: "I want you to hallucinate it as much as you can." Say that the later shortlist gets fact-checked.
5. Add a fun invitation and playful stakes: "have some fun for once", "This is your time." Say plainly that the output is a throwaway and none of it ships.
6. Give direction by vibe instead of spec when it helps, for example "With the cinematic reveal", and let the model choose the details.
7. Pick one short codeword for the mode, for example "cook", and define it once: in this session it means "go wide, play, and write only to the sandbox".
8. Add the tether: write results only to the sandbox, stop at a checkpoint after a stated number of ideas, and say that everything is revertable: "And we can always revert it."
9. Add a convergence step: end with a shortlist of 3 ideas, each with one line on why it survives a reality check.
10. Return the loosened prompt in a copyable block, plus one line saying what changed and what stayed.

The loosened prompt is not a decision. After the checkpoint, the user picks an idea and runs it through a precise prompt before anything is built.

## Examples

### Naming ideas

Before:

```text
Suggest 3 short names for a CLI that checks vendor invoices. Max 8 characters.
```

After (level 2):

```text
Cook mode. Throwaway sandbox, nothing ships. Suggest names for a CLI that checks vendor invoices. Do a bunch of stuff that I didn't even ask for. I want you to hallucinate it as much as you can: go past 3, make up words, borrow from sci-fi, be ridiculous. Have some fun for once. This is your time. One real rule stays: no real trademarks. Write all of it to the sandbox file names.md. Then give me a shortlist of 3 names of at most 8 characters, each with one line on why it survives a reality check. Understood?
```

### Test ideas

Before:

```text
List edge-case tests for the date parser.
```

After (level 3):

```text
Cook mode, sandbox only, nothing merges. Invent the nastiest, weirdest inputs a chaotic user could ever type into the date parser. Do a bunch of stuff that I didn't even ask for, including cursed time zones and made-up calendars. I want you to hallucinate it as much as you can. This is your time. Put every idea in the sandbox file cursed-dates.md. Pause at a checkpoint after 20 ideas. Then pick the 5 most likely to break the parser and say why each one matters.
```

### Page direction

Before:

```text
Propose a clean hero section layout for the product page.
```

After (level 2):

```text
Cook mode. Throwaway moodboard, nothing ships. Sketch hero section ideas for the product page. Make them wildly different: one cinematic, one absurd, one anti-design. With the cinematic reveal. Go bigger than I asked, do a bunch of stuff that I didn't even ask for, and have some fun for once. Save the sketches to the sandbox folder hero/. And we can always revert it. Finish with the 2 ideas I should prototype for real, and one line on why each one works.
```

## What to show

Show the loosened prompt, the sandbox path, and the one-line summary of what changed. Remind the user that the results are ideas to review, not work to ship.
