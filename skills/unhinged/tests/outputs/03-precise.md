# Test 03, b) after a precision reframe pass

## Prompt

Write a one-page plan for a top-down racing game in the browser. Scope: one track, one car, 3 laps, a lap timer. Steps: 1) choose the tech, 2) define the car physics (acceleration, turning, friction), 3) describe how the track is drawn and how off-track is detected, 4) describe lap counting with checkpoints, 5) list the files. About 200 words.

## Output

Tech: HTML canvas and plain JavaScript. Car: position, angle, speed. Up adds 0.2 acceleration, down brakes, left and right turn 3 degrees per frame scaled by speed. Friction multiplies speed by 0.98. Track: one closed path drawn as a thick stroke; off-track means the car center is farther than half the width from the path, then speed is cut by half. Laps: 4 checkpoints in order, lap counts when all are passed and the line is crossed. Timer: show current and best lap. Files: index.html, car.js, track.js, laps.js, main.js. Milestone one: drive around the track without lap logic.
