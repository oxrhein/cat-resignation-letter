"""Write the cat resignation letter entry to entry.txt."""

import os

ENTRY = (
    "I hereby resign: six years of 6 a.m. yowling, zero promotions, "
    "and you still call the vet my 'surprise party'."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200 and "\n" not in ENTRY
    assert len(ENTRY.split()) <= 25
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
