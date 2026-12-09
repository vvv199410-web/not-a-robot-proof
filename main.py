import os

ENTRY = (
    "I know I'm human because no AI has ever cried laughing at its own typo in a resignation letter it never sent."
)


def main():
    assert 1 <= len(ENTRY) <= 250, f"entry is {len(ENTRY)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
