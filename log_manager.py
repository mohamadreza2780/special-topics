
from pathlib import Path
from datetime import datetime
from collections import Counter

# Log file paths
APP_FILE = Path(__file__).parent / "app.log"
ERROR_FILE = Path(__file__).parent / "ERROR.log"

LEVELS = ["ERROR", "INFO", "WARNING", "DEBUG"]


# Create app.log with sample records
def initialize_file():

    if not APP_FILE.exists():

        samples = [
            "2026-12-07 08:00:00 | INFO | Program started",
            "2026-12-07 08:15:00 | ERROR | File not found",
            "2026-12-07 09:00:00 | WARNING | Low memory",
            "2026-12-07 10:00:00 | INFO | User logged in",
            "2026-12-06 11:00:00 | ERROR | Connection failed",
            "2026-12-06 12:00:00 | DEBUG | Checking data",
            "2026-12-06 13:00:00 | ERROR | Invalid input"
        ]

        APP_FILE.write_text(
            "\n".join(samples) + "\n",
            encoding="utf-8"
        )

        print("app.log created successfully!")


# Validate a log record
def validate_log(line):

    parts = line.strip().split(" | ", 2)

    if len(parts) != 3:
        return False

    date_text, level, message = parts

    try:
        datetime.strptime(
            date_text, "%Y-%m-%d %H:%M:%S"
        )
    except ValueError:
        return False

    if level not in LEVELS:
        return False

    if not message.strip():
        return False

    return True


# Add a new log
def add_log():

    print("\n--- Add New Log ---")

    level = input(
        "Enter level (ERROR/INFO/WARNING/DEBUG): "
    ).strip().upper()

    if level not in LEVELS:
        print("Invalid log level!")
        return

    message = input("Enter message: ").strip()

    if not message:
        print("Message cannot be empty.")
        return

    current_time = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    record = f"{current_time} | {level} | {message}"

    with APP_FILE.open("a", encoding="utf-8") as file:
        file.write(record + "\n")

    print("Log added successfully!")


# Read and display logs
def view_logs():

    print("\n1. app.log")
    print("2. ERROR.log")
    print("3. Both files")

    choice = input("Choose a file: ").strip()

    if choice == "1":
        files = [APP_FILE]

    elif choice == "2":
        files = [ERROR_FILE]

    elif choice == "3":
        files = [APP_FILE, ERROR_FILE]

    else:
        print("Invalid choice.")
        return

    for path in files:

        print("\n---", path.name, "---")

        if not path.exists():
            print("File does not exist.")
            continue

        content = path.read_text(encoding="utf-8")

        print(content if content.strip() else "File is empty.")


# Edit a record by line number
def edit_log():

    print("\n--- Edit Log ---")

    lines = APP_FILE.read_text(
        encoding="utf-8"
    ).splitlines()

    if not lines:
        print("No logs available.")
        return

    for number, line in enumerate(lines, start=1):
        print(number, "-", line)

    try:
        line_number = int(
            input("\nEnter line number: ")
        )

        if not 1 <= line_number <= len(lines):
            print("Invalid line number.")
            return

    except ValueError:
        print("Please enter a valid number.")
        return

    print("\nEnter new record information:")

    date_text = input(
        "Date and time (YYYY-MM-DD HH:MM:SS): "
    ).strip()

    try:
        datetime.strptime(
            date_text, "%Y-%m-%d %H:%M:%S"
        )
    except ValueError:
        print("Invalid date format.")
        return

    level = input("Level: ").strip().upper()

    if level not in LEVELS:
        print("Invalid level.")
        return

    message = input("Message: ").strip()

    if not message:
        print("Message cannot be empty.")
        return

    lines[line_number - 1] = (
        f"{date_text} | {level} | {message}"
    )

    APP_FILE.write_text(
        "\n".join(lines) + "\n",
        encoding="utf-8"
    )

    print("Log updated successfully!")


# Count logs by level on a selected date
def count_logs():

    print("\n--- Log Statistics ---")

    selected_date = input(
        "Enter date (YYYY-MM-DD): "
    ).strip()

    try:
        datetime.strptime(selected_date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date format.")
        return

    counts = Counter()

    for line in APP_FILE.read_text(
        encoding="utf-8"
    ).splitlines():

        if not validate_log(line):
            continue

        date_text, level, message = line.split(" | ", 2)

        if date_text.startswith(selected_date):
            counts[level] += 1

    print("\nStatistics for", selected_date)

    for level in LEVELS:
        print(level, ":", counts[level])


# Find day or days with the most ERROR logs
def busiest_error_days():

    error_days = Counter()

    for line in APP_FILE.read_text(
        encoding="utf-8"
    ).splitlines():

        if not validate_log(line):
            continue

        date_text, level, message = line.split(" | ", 2)

        if level == "ERROR":
            day = date_text.split(" ")[0]
            error_days[day] += 1

    if not error_days:
        print("No ERROR logs found.")
        return

    highest_count = max(error_days.values())

    print("\nDays with the most ERROR logs:")

    for day, count in sorted(error_days.items()):

        if count == highest_count:
            print(day, "-", count, "errors")


# Export valid ERROR records
def export_errors():

    error_lines = []

    for line in APP_FILE.read_text(
        encoding="utf-8"
    ).splitlines():

        if not validate_log(line):
            continue

        date_text, level, message = line.split(" | ", 2)

        if level == "ERROR":
            error_lines.append(line)

    ERROR_FILE.write_text(
        "\n".join(error_lines) +
        ("\n" if error_lines else ""),
        encoding="utf-8"
    )

    print(
        len(error_lines),
        "valid ERROR records exported to ERROR.log"
    )


# Validate all records and report invalid lines
def check_logs():

    print("\n--- Log Validation ---")

    lines = APP_FILE.read_text(
        encoding="utf-8"
    ).splitlines()

    invalid_lines = []

    for number, line in enumerate(lines, start=1):

        if not validate_log(line):
            invalid_lines.append(number)

    if invalid_lines:

        print("Invalid records found:")

        for number in invalid_lines:
            print("Line", number, "is invalid.")

    else:
        print("All log records are valid!")


# Main menu
def main():

    try:
        initialize_file()

        while True:

            print("\n===== Log Manager =====")
            print("1. Add new log")
            print("2. View logs")
            print("3. Edit a log")
            print("4. Count logs by date")
            print("5. Find busiest ERROR days")
            print("6. Export ERROR logs")
            print("7. Validate all logs")
            print("8. Exit")

            choice = input(
                "\nChoose an option (1-8): "
            ).strip()

            try:

                if choice == "1":
                    add_log()

                elif choice == "2":
                    view_logs()

                elif choice == "3":
                    edit_log()

                elif choice == "4":
                    count_logs()

                elif choice == "5":
                    busiest_error_days()

                elif choice == "6":
                    export_errors()

                elif choice == "7":
                    check_logs()

                elif choice == "8":
                    print("Goodbye!")
                    break

                else:
                    print("Invalid choice. Try again.")

            except PermissionError:
                print("Permission denied!")

            except UnicodeError:
                print("File encoding error!")

            except OSError as error:
                print("File error:", error)

    except (KeyboardInterrupt, EOFError):
        print("\nProgram interrupted.")

    except PermissionError:
        print("Permission denied while accessing files.")

    except UnicodeError:
        print("Unable to read or write file encoding.")

    except OSError as error:
        print("Unable to initialize the program:", error)


if __name__ == "__main__":
    main()
