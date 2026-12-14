# Test 04, b) after a precision reframe pass

## Prompt

Write a README for a command line to-do app. Structure: 1) one-sentence description, 2) install in 3 steps, 3) usage with 4 commands (add, list, done, remove) shown as code blocks with example output, 4) where data is stored, 5) license. Plain language, under 250 words.

## Output

# todo

Add, list, finish, and remove tasks from your terminal.

## Install

1. Download todo from the releases page.
2. Make it runnable: chmod +x todo
3. Move it onto your path and run todo --help.

## Usage

    todo add "buy milk"
    Added 1: buy milk

    todo list
    1 [ ] buy milk

    todo done 1
    Done 1

    todo remove 1
    Removed 1

## Where data lives

Tasks are stored in one text file in your home folder named .todo. One task per line.

## License

MIT
