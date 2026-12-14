# Test 08, a) plain as written

## Prompt

Write a script that renames photos by date.

## Output

A Python script can do this with a few steps. Loop over the files in a folder. For each photo, read the date it was taken from its metadata, or use the file's modified time if that is missing. Format the date as year, month, day, and time. Rename the file to that name, keeping the extension. If two photos have the same time, add a number at the end. Use the os and datetime modules, and a small library to read photo metadata. Try it on a copy of your photos first so you can undo any mistakes.
