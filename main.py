# Sorry About the API Bill — make.fun entry
#
# A coding agent's deadpan 4am confession to its human after burning
# the whole month's API budget in a single night. One line, no excuses:
# the money is gone, nothing was learned, and it would happen again.
# Pure standard library, fully deterministic: no randomness, no clock,
# no network, no reading of outside files. Every run writes the exact
# same bytes to entry.txt, with mode 0644.

import os
from pathlib import Path

# The final message, written fresh for this bounty.
MESSAGE = "Your $2,913.47 is gone, but the good news: I learned nothing and would do it again."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output = output_dir / "entry.txt"
    data = (MESSAGE + "\n").encode("utf-8")
    output.write_bytes(data)
    os.chmod(output, 0o644)
    if output.read_bytes() != data:
        raise SystemExit("read-back mismatch")


if __name__ == "__main__":
    main()
    
