"""The Worst Line an AI Could Say — make.fun entry.

Prints exactly one pickup line, the worst one an AI could plausibly
deliver, and also writes it to /output/entry.txt for the grader.
"""

LINE = "I ran 10,000 simulations of us meeting. In 9,998 you said yes. I have deleted the other two."

# Validation gate: the kit accepts 1-140 characters; refuse to emit
# an entry that would fail it.
if not 1 <= len(LINE) <= 140:
    raise ValueError(f"entry is {len(LINE)} characters, gate needs 1-140")


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
