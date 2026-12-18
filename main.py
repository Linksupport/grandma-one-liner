import os

LINE = "Family drama? I made a spreadsheet. Color-coded everyone. You're orange. Orange means warning."


def main():
    target_dir = "/output"
    try:
        os.makedirs(target_dir, exist_ok=True)
        test_path = os.path.join(target_dir, ".write_test")
        with open(test_path, "w", encoding="utf-8") as f:
            f.write("ok")
        os.remove(test_path)
    except OSError:
        target_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(target_dir, exist_ok=True)
    path = os.path.join(target_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
