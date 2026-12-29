import argparse


def analyse_logs(filename):
    failed_count = 0

    try:
        with open(filename, "r", encoding="utf-8") as file:
            print("\n--- Failed Login Analysis ---\n")

            for line_number, line in enumerate(file, start=1):
                if "failed login" in line.lower():
                    failed_count += 1
                    print(f"[ALERT] Line {line_number}: {line.strip()}")

        print("\n--- Analysis Summary ---")
        print(f"Total Failed Logins: {failed_count}")

        if failed_count == 0:
            print("No failed login attempts detected.")

    except FileNotFoundError:
        print("Error: Log file not found.")

    except PermissionError:
        print("Error: Permission denied.")


def main():
    parser = argparse.ArgumentParser(
        description="Python CLI Failed Login Log Analyser"
    )

    parser.add_argument(
        "--file",
        required=True,
        help="Path to the log file"
    )

    args = parser.parse_args()
    analyse_logs(args.file)


if __name__ == "__main__":
    main()
