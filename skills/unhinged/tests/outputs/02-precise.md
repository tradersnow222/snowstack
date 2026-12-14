# Test 02, b) after a precision reframe pass

## Prompt

Write a one-page plan for a text adventure game in Python that runs in a terminal. Scope: 6 rooms, 4 items, one locked door, one win condition. Steps: 1) list the rooms and exits, 2) list the items and where they start, 3) define the commands (go, take, use, look, inventory), 4) describe the main loop, 5) describe how to save state. About 200 words.

## Output

Language: Python 3, one file, standard library only. Rooms: cellar, hall, kitchen, library, garden, tower. Exits are stored in a dict per room. Items: key (kitchen), lamp (cellar), book (library), crown (tower). Locked door: hall to tower, needs key. Commands: go DIR, take ITEM, use ITEM, look, inventory, quit. Loop: read input, split into verb and noun, call a handler, print the result, check win. Win: carry the crown to the garden. Save: write room, inventory, and moves to a small JSON file on quit and load it on start. Test: a scripted list of commands that reaches the win.
