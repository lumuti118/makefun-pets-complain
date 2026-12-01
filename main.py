"""make.fun entry: Pets Complain — One Line, One Laugh.

Writes the final one-line pet complaint to $OUTPUT_DIR/entry.txt (UTF-8,
no trailing newline added beyond the line itself).
"""

import os

ENTRY_LINE = """He bought a robot to throw my ball, and now the robot gets the belly rubs while I fetch its charging cable."""

# Gate for this bounty: the entry line must be 1-140 characters.
# Enforced at runtime so an over-long edit fails loudly instead of
# silently producing a rejected entry.
MAX_LINE_LENGTH = 140


def main() -> None:
    if not 1 <= len(ENTRY_LINE) <= MAX_LINE_LENGTH:
        raise ValueError(
            f"ENTRY_LINE is {len(ENTRY_LINE)} characters; "
            f"bounty allows 1-{MAX_LINE_LENGTH}."
        )
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_LINE)


if __name__ == "__main__":
    main()
