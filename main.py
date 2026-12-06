"""Write the selected late-for-work excuse as a deterministic UTF-8 artifact."""

from pathlib import Path


ENTRY = (
    "Sorry I'm late. My toddler made me apologise to a banana. "
    "Apparently my tone was wrong."
)


def main() -> None:
    if (
        not 1 <= len(ENTRY) <= 120
        or not ENTRY.strip()
        or ENTRY.splitlines() != [ENTRY]
    ):
        raise ValueError("Entry must be one nonblank line of 1 to 120 characters.")

    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
