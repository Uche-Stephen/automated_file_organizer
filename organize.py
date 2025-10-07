# """
# Automated File Organizer
# - Moves files into subfolders based on file extension (e.g., .jpg -> Images)
# - Safe by default: dry-run mode (prints what it WOULD do)
# - Creates folders if they don't exist
# - Handles name collisions with _1, _2, ...
# - Writes an undo log so you can restore moves

# Run:
#   python organize.py --source "C:\Users\You\Downloads" --dry-run
#   python organize.py --source "C:\Users\You\Downloads" --apply
#   python organize.py --undo   (to move files back using the last undo log)

# Author: Uche (100 Days of Code refresh)
# """

from __future__ import annotations
import argparse
import shutil
from pathlib import Path
import json
from datetime import datetime

# --- folder mapping (you can edit) ---
EXT_TO_FOLDER = {
    # images
    ".jpg": "Images", ".jpeg": "Images", ".png": "Images", ".gif": "Images", ".webp": "Images",
    ".bmp": "Images", ".tiff": "Images", ".svg": "Images",

    # videos
    ".mp4": "Videos", ".mov": "Videos", ".avi": "Videos", ".mkv": "Videos",

    # audio
    ".mp3": "Audio", ".wav": "Audio", ".aac": "Audio", ".flac": "Audio", ".m4a": "Audio",

    # documents
    ".pdf": "PDFs", ".doc": "Docs", ".docx": "Docs", ".txt": "Docs",
    ".ppt": "Slides", ".pptx": "Slides", ".xls": "Spreadsheets", ".xlsx": "Spreadsheets", ".csv": "Spreadsheets",

    # code
    ".py": "Code", ".ipynb": "Code", ".js": "Code", ".html": "Code", ".css": "Code", ".json": "Code",

    # archives
    ".zip": "Archives", ".rar": "Archives", ".7z": "Archives", ".tar": "Archives", ".gz": "Archives",
}

DEFAULT_FOLDER = "Misc"  # where unknown extensions go
UNDO_DIR = Path(".undo_logs")  # stores JSON move logs so we can undo
UNDO_DIR.mkdir(exist_ok=True)


def unique_path(dest_path: Path) -> Path:
    """If dest_path exists, add _1, _2, ... until a free name is found."""
    if not dest_path.exists():
        return dest_path
    base = dest_path.stem
    suffix = dest_path.suffix
    parent = dest_path.parent
    i = 1
    while True:
        candidate = parent / f"{base}_{i}{suffix}"
        if not candidate.exists():
            return candidate
        i += 1


def plan_moves(source: Path) -> list[dict]:
    """
    Scan source and prepare move operations (files only).
    Returns a list of {src, dst} dicts.
    """
    ops = []
    for item in source.iterdir():
        if item.is_file():
            ext = item.suffix.lower()
            folder = EXT_TO_FOLDER.get(ext, DEFAULT_FOLDER)
            target_dir = source / folder
            target_dir.mkdir(exist_ok=True)
            dest = unique_path(target_dir / item.name)
            ops.append({"src": str(item), "dst": str(dest)})
    return ops


def save_undo_log(ops: list[dict]) -> Path:
    """Save moves in a timestamped JSON so we can undo later."""
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    log_path = UNDO_DIR / f"undo_{ts}.json"
    with open(log_path, "w", encoding="utf-8") as f:
        json.dump(ops, f, indent=2)
    return log_path


def load_latest_undo_log() -> Path | None:
    logs = sorted(UNDO_DIR.glob("undo_*.json"))
    return logs[-1] if logs else None


def apply_moves(ops: list[dict]) -> None:
    for op in ops:
        src = Path(op["src"])
        dst = Path(op["dst"])
        # re-create missing folders just in case
        dst.parent.mkdir(parents=True, exist_ok=True)
        if src.exists():
            shutil.move(str(src), str(dst))


def undo_last_move() -> None:
    log_path = load_latest_undo_log()
    if not log_path:
        print("No undo logs found.")
        return

    with open(log_path, "r", encoding="utf-8") as f:
        ops = json.load(f)

    # reverse order & swap src/dst
    for op in reversed(ops):
        src = Path(op["dst"])
        dst = Path(op["src"])
        dst.parent.mkdir(parents=True, exist_ok=True)
        if src.exists():
            # handle collisions on undo too
            target = dst if not dst.exists() else unique_path(dst)
            shutil.move(str(src), str(target))

    print(f"Undo complete using log: {log_path.name}")


def main():
    parser = argparse.ArgumentParser(description="Automated File Organizer")
    parser.add_argument("--source", type=str, help="Folder to organize")
    parser.add_argument("--dry-run", action="store_true", help="Show what would happen")
    parser.add_argument("--apply", action="store_true", help="Actually move the files")
    parser.add_argument("--undo", action="store_true", help="Undo the last organize operation")
    args = parser.parse_args()

    if args.undo:
        undo_last_move()
        return

    if not args.source:
        parser.error("--source is required unless using --undo")

    source = Path(args.source).expanduser().resolve()
    if not source.exists() or not source.is_dir():
        raise SystemExit(f"Source folder does not exist: {source}")

    ops = plan_moves(source)

    if not ops:
        print("Nothing to organize. (No files or already tidy!)")
        return

    # print plan
    print("Plan:")
    for op in ops:
        print(f"  {op['src']}  ->  {op['dst']}")

    if args.dry_run and not args.apply:
        print("\nDry-run: no files were moved.")
        return

    # save undo log then apply
    log_path = save_undo_log(ops)
    print(f"\nSaved undo log: {log_path}")
    apply_moves(ops)
    print("Done! Files moved.")


if __name__ == "__main__":
    main()
