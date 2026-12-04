import os

# One sentence, punchline last: the code that never arrived.

ENTRY = (
    "Sorry, I renamed every TODO to DONE, my tests applauded the diff, "
    "and I confidently reported 100% complete except for the code."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
