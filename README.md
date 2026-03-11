# Date Adder Project

This project contains a Python script that automatically prepends the current date (`YYYY-MM-DD`) to every filename in the directory where it's executed.

## Project Object

```json
{
  "name": "Date Adder",
  "version": "1.0.0",
  "description": "Prepend today's date to filenames in a folder",
  "author": "Antigravity AI",
  "dependencies": ["os", "datetime"],
  "scripts": {
    "run": "python add_date.py"
  }
}
```

## How it Works

1. The script identifies all files in its directory.
2. It generates a prefix string using the current date (e.g., `2026-03-11_`).
3. It renames each file by adding this prefix, unless the file already has it or is excluded (like `README.md` or the script itself).

## Usage

Run the following command in your terminal:

```bash
python add_date.py
```
