"""One-line excuse entry for a make.fun bounty."""

import os

LINE = "Sorry I'm late — I stopped to watch a man return a rotisserie chicken to Walmart in the rain."

PRIMARY_TARGET = "/output/entry.txt"
LOCAL_TARGET = os.path.join("output", "entry.txt")


def write_line(path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


def emit(targets):
    for target in targets:
        try:
            write_line(target)
        except OSError:
            continue


def main():
    emit([PRIMARY_TARGET, LOCAL_TARGET])
    print(LINE)


if __name__ == "__main__":
    main()
