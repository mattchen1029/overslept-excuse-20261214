# The Funniest Excuse You Overslept With - one-line entry written by mattchen1029.
# The whole entry is a single line; the program writes it exactly as judged.
import os

LINE = 'My alarm went off, but in my dream I was a firefighter, so I heroically slept through the whole blaze.'


def main():
    """Write the oversleeping excuse, guarding the 120-character gate."""
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
