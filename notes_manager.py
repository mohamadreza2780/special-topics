
from pathlib import Path

# Create notes folder
NOTES_DIR = Path(__file__).parent / "notes"
NOTES_DIR.mkdir(exist_ok=True)


# Get note content
def get_content():
    print("Enter your note.")
    print("Type END to finish:\n")

    lines = []

    while True:
        line = input()

        if line == "END":
            break

        lines.append(line)

    return "\n".join(lines)


# Create a new note
def create_note():
    print("\n--- Create Note ---")

    title = input("Enter note title: ").strip()

    if not title:
        print("Title cannot be empty.")
        return

    if any(char in '<>:"/\\|?*' for char in title):
        print("Invalid note title.")
        return

    note_path = NOTES_DIR / f"{title}.txt"

    if note_path.exists():
        print("This note already exists.")
        return

    content = get_content()

    note_path.write_text(content, encoding="utf-8")

    print("Note saved successfully!")


# Get saved notes
def get_notes():
    return sorted(NOTES_DIR.glob("*.txt"))


# Display notes
def display_notes():
    notes = get_notes()

    if not notes:
        print("\nNo notes found.")
        return []

    print("\n--- Saved Notes ---")

    for i, note in enumerate(notes, start=1):
        print(i, "-", note.stem)

    return notes


# Select a note
def select_note():
    notes = display_notes()

    if not notes:
        return None

    try:
        choice = int(input("\nSelect note number: "))

        if 1 <= choice <= len(notes):
            return notes[choice - 1]

        print("Invalid selection.")

    except ValueError:
        print("Please enter a number.")

    return None


# View a note
def view_note():
    print("\n--- View Note ---")

    note = select_note()

    if note is None:
        return

    content = note.read_text(encoding="utf-8")

    print("\n", note.stem)
    print("-" * 30)
    print(content if content else "Empty note.")
    print("-" * 30)


# Edit a note
def edit_note():
    print("\n--- Edit Note ---")

    note = select_note()

    if note is None:
        return

    print("\nCurrent content:")
    print(note.read_text(encoding="utf-8"))

    new_content = get_content()

    note.write_text(new_content, encoding="utf-8")

    print("Note updated successfully!")


# Main menu
def main():
    while True:

        print("\n===== Notes Manager =====")
        print("1. Create a new note")
        print("2. View saved notes")
        print("3. Edit a note")
        print("4. Exit")

        choice = input("\nChoose an option (1-4): ")

        if choice == "1":
            create_note()

        elif choice == "2":
            select = select_note()

            if select is not None:
                content = select.read_text(encoding="utf-8")
                print("\n", select.stem)
                print("-" * 30)
                print(content if content else "Empty note.")
                print("-" * 30)

        elif choice == "3":
            edit_note()

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
