# Test 08, b) after a precision reframe pass

## Prompt

Write a plan for a Python script that renames photos by date. Scope: one folder, JPEG files only. Steps: 1) read the date taken from the file's metadata, falling back to the file modified time, 2) build the name as YYYY-MM-DD_HHMMSS.jpg, 3) if the name already exists add _2, _3 and so on, 4) default to a dry run that prints changes, with a flag to apply them, 5) never overwrite a file. Show the main function outline. About 200 words.

## Output

Dry run by default: python rename_photos.py FOLDER prints old and new names; add --apply to rename.

def taken_time(path): try the EXIF DateTimeOriginal tag, else use the file modified time.
def new_name(dt, taken): return dt.strftime("%Y-%m-%d_%H%M%S") + ".jpg"
def unique(folder, name): while the name exists in the folder or in this run, add _2, _3 and so on before the extension.
def main(folder, apply): for each .jpg or .jpeg file sorted by name, compute the target; print old -> new; if apply and the target differs, os.rename. Never overwrite, skip files already named correctly, and print a count of renamed and skipped files.
