# Test 01, b) after a precision reframe pass

## Prompt

Write a one-page design plan for a small 2D platformer. Scope: one level, one player character, walk and jump, one enemy type. Steps: 1) name the engine and language, 2) list the controls and the physics constants, 3) describe the level in 5 sections, 4) define win and lose, 5) list the files to create, in build order. About 200 words. No art or sound.

## Output

Engine: browser canvas with plain JavaScript, one file. Controls: arrow keys to walk, space to jump. Constants: gravity 0.6, walk speed 3, jump speed 11, coyote time 6 frames. Level: 1) flat start, 2) three gaps, 3) stairs, 4) moving platform, 5) goal flag. Enemy: one walker that turns at edges, stomp to defeat. Win: touch the flag. Lose: touch a walker from the side or fall in a pit, then restart at the start. Files in build order: index.html, game.js (loop, input), player.js, level.js, enemy.js. First milestone: a square that walks and jumps on one platform.
