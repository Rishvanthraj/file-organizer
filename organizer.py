"""
File Organizer
--------------
Sorts files in a target folder into subfolders based on file type
(Images, Documents, Videos, Audio, Archives, Scripts, Others).

Usage:
    python organizer.py /path/to/folder
    python organizer.py /path/to/folder --dry-run
"""

import argparse
import shutil
from pathlib import Path

# Map file extensions to category folder names
CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".xlsx", ".pptx", ".csv", ".odt"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv", ".wmv"],
    "Audio": [".mp3", ".wav", ".flac", ".aac", ".m4a"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Scripts": [".py", ".js", ".sh", ".java", ".c", ".cpp", ".html", ".css"],
}


def get_category(extension: str) -> str:
    """Return the category name for a given file extension."""
    extension = extension.lower()
    for category, extensions in CATEGORIES.items():
        if extension in extensions:
            return category
    return "Others"


def organize_folder(target_dir: str, dry_run: bool = False) -> None:
    """Move each file in target_dir into a category subfolder."""
    target_path = Path(target_dir).expanduser().resolve()

    if not target_path.exists() or not target_path.is_dir():
        print(f"Error: '{target_path}' is not a valid folder.")
        return

    moved_count = 0

    for item in target_path.iterdir():
        # Skip folders (including ones we created) and hidden files
        if item.is_dir() or item.name.startswith("."):
            continue

        category = get_category(item.suffix)
        destination_folder = target_path / category
        destination_path = destination_folder / item.name

        if dry_run:
            print(f"[DRY RUN] Would move: {item.name} -> {category}/")
        else:
            destination_folder.mkdir(exist_ok=True)

            # Avoid overwriting a file with the same name
            if destination_path.exists():
                stem, suffix = item.stem, item.suffix
                counter = 1
                while destination_path.exists():
                    destination_path = destination_folder / f"{stem}_{counter}{suffix}"
                    counter += 1

            shutil.move(str(item), str(destination_path))
            print(f"Moved: {item.name} -> {category}/{destination_path.name}")

        moved_count += 1

    if moved_count == 0:
        print("No files found to organize.")
    else:
        action = "Would organize" if dry_run else "Organized"
        print(f"\n{action} {moved_count} file(s) in {target_path}")


def main():
    parser = argparse.ArgumentParser(description="Organize files in a folder by type.")
    parser.add_argument("folder", help="Path to the folder you want to organize")
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview changes without actually moving files",
    )
    args = parser.parse_args()

    organize_folder(args.folder, dry_run=args.dry_run)


if __name__ == "__main__":
    main()