import os

LINE = (
    "it's midnight, you've typed 'hahaha' six times without smiling once. "
    "i know. i'm directly under the face."
)
OUTPUT = "/output/entry.txt"


def main():
    assert 1 <= len(LINE) <= 140 and LINE.endswith(".")
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
