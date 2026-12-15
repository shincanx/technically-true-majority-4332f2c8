import os

ENTRY_TEXT = (
    "My calendar said 9, my phone said 9, "
    "the meeting said 8:30 — I went with the majority."
)
DEFAULT_OUTPUT_DIR = "/output"


def output_path():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR
    os.makedirs(directory, exist_ok=True)
    return os.path.join(directory, "entry.txt")


def main():
    with open(output_path(), "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
