import os

LINE = "Nara, my AI coworker, rejected my timesheet: 'Per policy, one human lunch is capped at 47 minutes.'"


def main():
    output_dir = "/output"
    if not os.path.isdir(output_dir):
        os.makedirs(output_dir, exist_ok=True)
        try:
            os.chmod(output_dir, 0o755)
        except OSError:
            pass
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
