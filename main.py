"""One-line entry: the funniest excuse for wearing pajamas all day.

The program writes a single line (at most 200 characters)
to /output/entry.txt, as the competition gate requires.
"""

import os

LINE = (
    "My real clothes saw today's calendar, unionized, and walked out; "
    "my pajamas crossed the picket line for the elastic waistband alone."
)


def check_line(line):
    # The gate wants one UTF-8 line of 1 to 200 characters.
    if not 1 <= len(line) <= 200:
        raise ValueError("entry line must be 1..200 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must stay on a single line")
    return line


def main():
    check_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
