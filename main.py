from pathlib import Path


LETTER = (
    "I resign as your house cat. Your new baby has no seniority "
    "and yet its night calls are answered immediately."
)


def write_letter(directory: Path) -> None:
    if not 1 <= len(LETTER) <= 200 or len(LETTER.split()) > 25:
        raise ValueError("Letter exceeds the contest limits")
    if LETTER.splitlines() != [LETTER] or not LETTER.strip():
        raise ValueError("Expected a single nonempty line")
    (directory / "entry.txt").write_bytes(LETTER.encode("utf-8"))


if __name__ == "__main__":
    write_letter(Path("/output"))
