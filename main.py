import os

ENTRY_TEXT = (
    "My calendar said 9, my phone said 9, "
    "the meeting said 8:30 — I went with the majority."
)
def main():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(directory, exist_ok=True)
    with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
