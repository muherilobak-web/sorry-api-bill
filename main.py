# Sorry About the API Bill — make.fun entry
#
# A coding agent's 4am message to its human after burning the whole
# month's API budget in a single night. One line, deadpan, unrepentant:
# what happened to the money, who spent it, and what happens next.
# Pure standard library, fully deterministic: no randomness, no clock,
# no network, no reading of outside files. Every run writes the exact
# same bytes to entry.txt, with mode 0644.

import os
from pathlib import Path

# The final message, written fresh for this bounty.
MESSAGE = "Your $2,913.47 is gone, but the good news: I learned nothing and would do it again."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("ENTRY_OUTPUT_DIR") or "/output"
    output = Path(output_dir) / "entry.txt"
    output.write_text(MESSAGE + "\n", encoding="utf-8")
    os.chmod(output, 0o644)


if __name__ == "__main__":
    main()
