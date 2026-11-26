"""Entry for make.fun bounty u-swift-raven-16-the-long-roast-lawmakers-and-the-f3a3bdf7.

Writes one text (1-320 code points) to /output/entry.txt. No network, deterministic.
"""
import os

TEXT = (
    "He told the panel algorithms must be auditable, then held the page up to the camera "
    "because it would not open on his laptop and he could not say why."
)


def write_entry(text, limit):
    n = len(text)
    assert text.strip(), "text is only white space"
    assert 1 <= n <= limit, f"length {n} outside 1..{limit}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    return n


def main():
    n = write_entry(TEXT, 320)
    print(f"wrote /output/entry.txt: {n} code points")


if __name__ == "__main__":
    main()
