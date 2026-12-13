"""
JPG File Organizer
CodeAlpha Python Programming Internship - Task 3

Moves all JPG images from a source folder into a destination folder.
"""

import os
import shutil

# Extensions treated as JPG images (compared in lowercase)
SUPPORTED_FORMATS = (".jpg", ".jpeg")


def validate_folders(source, destination):
    """Check both paths. Returns True if it is safe to continue."""
    if not os.path.isdir(source):
        print("Error: Source folder does not exist.")
        return False

    # Moving a folder's files into the same folder makes no sense.
    # A destination inside the source is fine: only top-level files are moved.
    same_folder = (
        os.path.normcase(os.path.realpath(source))
        == os.path.normcase(os.path.realpath(destination))
    )
    if same_folder:
        print("Error: Source and destination must be different folders.")
        return False

    return True


def find_jpg_files(source):
    """Return a sorted list of JPG file names in the source folder.

    Returns None if the folder cannot be read.
    """
    jpg_files = []

    try:
        with os.scandir(source) as entries:
            for entry in entries:
                # is_file() keeps out folders that happen to be named like "x.jpg"
                if (
                    entry.is_file(follow_symlinks=False)
                    and entry.name.lower().endswith(SUPPORTED_FORMATS)
                ):
                    jpg_files.append(entry.name)

    except OSError as error:
        print("Error scanning folder:", error)
        return None

    return sorted(jpg_files, key=str.lower)


def generate_unique_name(destination, filename):
    """Return a file name that does not clash with anything in destination.

    photo.jpg becomes photo_1.jpg, photo_2.jpg, ... so nothing is overwritten.
    """
    name, extension = os.path.splitext(filename)
    new_name = filename
    counter = 1

    while os.path.lexists(os.path.join(destination, new_name)):
        new_name = f"{name}_{counter}{extension}"
        counter += 1

    return new_name


def show_preview(files, source, destination):
    """Show what is about to be moved, before anything is touched."""
    print("\n" + "=" * 55)
    print("                 FILE PREVIEW")
    print("=" * 55)

    print("Source folder     :", source)
    print("Destination folder:", destination)

    print("\nJPG files detected:")
    for index, filename in enumerate(files, start=1):
        print(f"{index:>3}. {filename}")

    print("-" * 55)
    print("Total files found:", len(files))
    print("=" * 55)


def organize_files(source, destination, files):
    """Move each file. Returns (moved_count, failed_count)."""
    moved = 0
    failed = 0

    print("\nStarting file organization...\n")

    for filename in files:
        source_path = os.path.join(source, filename)
        unique_name = generate_unique_name(destination, filename)
        destination_path = os.path.join(destination, unique_name)

        try:
            shutil.move(source_path, destination_path)
            print(f"[SUCCESS] {filename} -> {unique_name}")
            moved += 1

        # One bad file (locked, no permission) should not stop the rest
        except (OSError, shutil.Error) as error:
            print(f"[FAILED] {filename}: {error}")
            failed += 1

    return moved, failed


def display_report(total, moved, failed):
    """Print the final summary."""
    print("\n" + "=" * 55)
    print("               ORGANIZATION REPORT")
    print("=" * 55)

    print(f"Total JPG files detected : {total}")
    print(f"Successfully moved       : {moved}")
    print(f"Failed files             : {failed}")

    print("-" * 55)

    if failed == 0:
        print("Status: All files processed successfully!")
    else:
        print("Status: Some files could not be moved.")

    print("=" * 55)


def main():
    print("\n" + "=" * 55)
    print("                JPG FILE ORGANIZER")
    print("=" * 55)

    print("\nThis program moves JPG images into another folder.")

    # .strip('"') removes the quotes Windows adds when you copy a path
    source = input("\nEnter source folder path: ").strip().strip('"')
    destination = input("Enter destination folder path: ").strip().strip('"')

    # Checked before abspath(): abspath("") would silently become the current folder
    if not source or not destination:
        print("Error: Folder paths cannot be empty.")
        return

    source = os.path.abspath(source)
    destination = os.path.abspath(destination)

    if not validate_folders(source, destination):
        return

    files = find_jpg_files(source)

    if files is None:
        return

    if not files:
        print("\nNo JPG files found in the source folder.")
        return

    show_preview(files, source, destination)

    while True:
        choice = input(
            "\nDo you want to move these files? (yes/no): "
        ).strip().lower()

        if choice in ("yes", "y"):
            break
        elif choice in ("no", "n"):
            print("\nOperation cancelled. No files were moved.")
            return
        else:
            print("Invalid choice! Please enter yes or no.")

    # Created only after the user confirms, so a "no" leaves no empty folder behind
    try:
        os.makedirs(destination, exist_ok=True)
    except OSError as error:
        print("\nUnable to create destination folder:", error)
        return

    moved, failed = organize_files(source, destination, files)
    display_report(len(files), moved, failed)

    print("\nThank you for using JPG File Organizer!")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        # Ctrl+C or Ctrl+D: exit cleanly instead of showing a traceback
        print("\n\nProgram interrupted by user.")
