## Automated File Organizer

## Overview

This Python project automatically sorts and organizes files within a directory (e.g., your Downloads folder) into neatly categorized subfolders based on file extensions.
It helps maintain a clean workspace and prevents clutter by moving files into groups like Images, Documents, Videos, and more — all with a single command.

## Objectives

Automate file organization to save time.

Categorize files intelligently by type.

Provide a safe undo feature to restore all moved files.

Offer both dry-run (preview) and apply (execute) modes.

## Features

- Automatically detects file types by extension
- Moves files into labeled folders
- Handles duplicate file names safely
- Generates detailed undo logs (.undo_logs/)
- Works in any folder (Downloads, Desktop, etc.)
- Requires no external libraries

## How It Works

Scans all files in the specified folder.

Creates new subdirectories (e.g., Images/, Docs/, Videos/).

Moves files based on extension type.

Logs every move in a JSON file for full undo support.

## Example Usage

Preview (Dry Run):

```bash
python organize.py --source "C:\Users\Austin\Downloads" --dry-run
```


Apply (Actually Move Files):
```bash
python organize.py --source "C:\Users\Austin\Downloads" --apply
```


Undo (Revert Changes):
```bash
python organize.py --undo
```

## Tech Stack

Language: Python (Standard Library only)

Libraries Used:
os, shutil, pathlib, argparse, json, datetime

Platform: Windows PowerShell / VS Code

## Project Output

Organized subfolders inside your target directory.

Undo logs stored in .undo_logs/undo_*.json.

Clear terminal feedback (preview or summary of moved files).

## Example output:

C:\Users\Austin\Downloads\image1.jpg  →  C:\Users\Austin\Downloads\Images\image1.jpg
C:\Users\Austin\Downloads\report.pdf  →  C:\Users\Austin\Downloads\Docs\report.pdf

Saved undo log: undo_logs\undo_20251007_184007.json
Done! Files moved.

## Educational Relevance

This project demonstrates:

Proficiency in Python scripting and automation.

Real-world understanding of file handling and OS integration.

Safe execution with rollback and preview features.

## Author

Uche Stephen Amaefule
Pharmacist | Aspiring Bioinformatician | Python Developer
GitHub: Uche-Stephen