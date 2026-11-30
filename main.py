"""Cat Hotel Review: One Line, No Mercy.

Writes one line -- the funniest one-line hotel review a cat would leave
for its human, rating the stay (bed, food, staff, service) -- to
/output/entry.txt. Stdlib only, deterministic, no network.
"""

import os
from pathlib import Path

LINE = (
    "Five stars for the heated bed and 24-hour room service; docked one "
    "because the spa day ended with a thermometer where no guest consents."
)


def main() -> None:
    # The gate: 1 to 159 characters of UTF-8 text, not only whitespace.
    assert 1 <= len(LINE) <= 159, "review line outside the 1-159 char gate"
    assert LINE.strip(), "review line must not be only whitespace"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_dir.joinpath("entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
