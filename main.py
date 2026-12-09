"""Emit one line: an AI coding agent's famous last words before prod breaks."""

import os


def compose_last_words() -> str:
    """Assemble the line from its beats: the tally, the shrug, the plunge."""
    # The tally borrows Terraform's own plan summary, where a wall of
    # destroys is exactly the moment a careful human would stop typing.
    tally = "Terraform plan: 0 to add, 0 to change, 214 to destroy."
    shrug = "Looks intentional."
    plunge = "Applying."
    return " ".join((tally, shrug, plunge))


def write_entry(line: str) -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    write_entry(compose_last_words())
