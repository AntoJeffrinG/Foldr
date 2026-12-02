
import argparse
import json
import shutil
import os
from datetime import datetime
from pathlib import Path

VERSION = "1.0.0"

CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".pptx", ".ppt"],
    "Videos": [".mp4", ".mkv", ".mov", ".avi"],
    "Music": [".mp3", ".wav", ".flac"],
    "Spreadsheets": [".xlsx", ".xls", ".csv"],
    "Archives": [".zip", ".rar", ".7z"],
}


# Persistent history location
APP_DATA = Path(
    os.environ.get("LOCALAPPDATA", str(Path.home()))
) / "FOLDR"

HISTORY_FILE = APP_DATA / "history.json"


def load_history():
    if not HISTORY_FILE.exists():
        return []

    try:
        with HISTORY_FILE.open("r", encoding="utf-8") as file:
            return json.load(file)
    except (OSError, json.JSONDecodeError):
        print("FOLDR: Could not read history.")
        return []


def save_history(history):
    APP_DATA.mkdir(parents=True, exist_ok=True)

    temp_file = HISTORY_FILE.with_suffix(".tmp")

    with temp_file.open("w", encoding="utf-8") as file:
        json.dump(history, file, indent=4)

    temp_file.replace(HISTORY_FILE)


def identify_category(file):
    extension = file.suffix.lower()

    for category, extensions in CATEGORIES.items():
        if extension in extensions:
            return category

    return "Others"


def organize(folder, dry_run=False):
    files = [f for f in folder.iterdir() if f.is_file()]

    if not files:
        print("FOLDR: No files found.")
        return

    print("\nFOLDR - ORGANIZATION PREVIEW")
    print(f"\nScanning: {folder}\n")

    planned_moves = []
    folders_to_create = set()

    for file in files:
        category = identify_category(file)
        destination_folder = folder / category
        destination = destination_folder / file.name

        if destination.exists():
            print(f"SKIPPED: {file.name} (name conflict)")
            continue

        print(f"{file.name} -> {category}/")

        planned_moves.append((file, destination))

        if not destination_folder.exists():
            folders_to_create.add(destination_folder)

    print("\n--------------------------------")
    print(f"Files detected: {len(files)}")
    print(f"Files to move: {len(planned_moves)}")
    print(f"Folders to create: {len(folders_to_create)}")
    print("--------------------------------")

    if dry_run:
        print("\nDRY RUN COMPLETE")
        print("No files were modified.")
        return

    if not planned_moves:
        print("\nNothing to organize.")
        return

    confirm = input(
        "\nProceed with organization? (yes/no): "
    ).strip().lower()

    if confirm != "yes":
        print("FOLDR: Operation cancelled.")
        return

    history = load_history()

    operation = {
        "id": datetime.now().strftime("%Y%m%d%H%M%S%f"),
        "date": datetime.now().isoformat(timespec="seconds"),
        "folder": str(folder),
        "moves": []
    }

    moved = 0
    skipped = 0

    for source, destination in planned_moves:

        # Recheck before moving to avoid overwriting
        if source.exists() is False or destination.exists():
            print(f"SKIPPED: {source.name} (file changed)")
            skipped += 1
            continue

        try:
            destination.parent.mkdir(exist_ok=True)

            shutil.move(str(source), str(destination))

            operation["moves"].append({
                "source": str(source),
                "destination": str(destination),
                "undone": False
            })

            # Save history after every successful move
            if operation not in history:
                history.append(operation)

            save_history(history)

            print(
                f"MOVED: {source.name} -> "
                f"{destination.parent.name}/"
            )

            moved += 1

        except OSError as error:
            print(f"ERROR: {source.name}: {error}")
            skipped += 1

    print("\n========== FOLDR REPORT ==========")
    print(f"Files moved: {moved}")
    print(f"Files skipped: {skipped}")
    print("History saved.")
    print("==================================")


def undo():
    history = load_history()

    if not history:
        print("FOLDR: No organization history found.")
        return

    # Find the most recent operation with moves to undo
    operation = next(
        (
            op for op in reversed(history)
            if any(not move["undone"] for move in op["moves"])
        ),
        None
    )

    if operation is None:
        print("FOLDR: Nothing left to undo.")
        return

    pending = [
        move for move in operation["moves"]
        if not move["undone"]
    ]

    print("\nFOLDR - UNDO PREVIEW")
    print(f"Original folder: {operation['folder']}\n")

    for move in pending:
        print(
            f"{Path(move['destination']).name} "
            f"<- {move['source']}"
        )

    confirm = input(
        "\nRestore these files? (yes/no): "
    ).strip().lower()

    if confirm != "yes":
        print("FOLDR: Undo cancelled.")
        return

    restored = 0
    skipped = 0

    # Reverse the order of the original moves
    for move in reversed(pending):
        source = Path(move["source"])
        destination = Path(move["destination"])

        if source.exists():
            print(f"SKIPPED: {source.name} (original path occupied)")
            skipped += 1
            continue

        if not destination.exists():
            print(f"SKIPPED: {destination.name} (file not found)")
            skipped += 1
            continue

        try:
            source.parent.mkdir(parents=True, exist_ok=True)

            shutil.move(str(destination), str(source))

            move["undone"] = True
            save_history(history)

            print(f"RESTORED: {source.name}")
            restored += 1

        except OSError as error:
            print(f"ERROR: {destination.name}: {error}")
            skipped += 1

    
    # Remove empty category folders after restoring files
    if restored > 0:
        print("\nCleaning up empty category folders...")

        folder = Path(operation["folder"])

        categories = list(CATEGORIES.keys()) + ["Others"]

        for category in categories:
            category_folder = folder / category

            if category_folder.is_dir():
                try:
                    # Only remove folders that are completely empty
                    category_folder.rmdir()
                    print(f"REMOVED EMPTY FOLDER: {category}/")

                except OSError:
                    # Preserve folders containing files or subfolders
                    print(f"KEPT: {category}/ (not empty)")

    print("\n========== UNDO REPORT ==========")
    print(f"Files restored: {restored}")
    print(f"Files skipped: {skipped}")
    print("=================================")



def show_history():
    history = load_history()

    if not history:
        print("FOLDR: No history available.")
        return

    print("\n========== FOLDR HISTORY ==========")

    for operation in reversed(history):
        total = len(operation["moves"])
        restored = sum(
            1 for move in operation["moves"]
            if move["undone"]
        )

        print(f"\nDate: {operation['date']}")
        print(f"Folder: {operation['folder']}")
        print(f"Files moved: {total}")
        print(f"Files restored: {restored}")

    print("\n===================================")


def main():
    parser = argparse.ArgumentParser(
        prog="foldr",
        description="FOLDR - Smart File Organization Tool"
    )

    parser.add_argument(
        "--version",
        action="version",
        version=f"FOLDR {VERSION}"
    )

    subparsers = parser.add_subparsers(dest="command")

    organize_parser = subparsers.add_parser(
        "organize",
        help="Organize files in a folder"
    )

    organize_parser.add_argument(
        "folder",
        help="Folder path to organize"
    )

    organize_parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview without moving files"
    )

    subparsers.add_parser(
        "undo",
        help="Undo the most recent organization"
    )

    subparsers.add_parser(
        "history",
        help="Show organization history"
    )

    args = parser.parse_args()

    if args.command == "organize":
        folder = Path(args.folder).expanduser()

        if not folder.exists() or not folder.is_dir():
            print("FOLDR: Invalid folder path.")
            return

        organize(folder.resolve(), dry_run=args.dry_run)

    elif args.command == "undo":
        undo()

    elif args.command == "history":
        show_history()

    else:
        parser.print_help()


if __name__ == "__main__":
    main()
