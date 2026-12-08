"""BTC Tomorrow: Sharpest Price Call Wins.

Writes one two-sentence BTC call for tomorrow (9 Dec 2026) to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Standard library only; deterministic output, no network, no randomness.
"""

import os

CALL = (
    "Tomorrow BTC breaks $50,000 and holds it as the Anthropic-OpenAI "
    "statement ends the quantum panic that drove the weekend crash to "
    "$40,800. The call is dead on a daily close below $46,390."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(CALL)


if __name__ == "__main__":
    main()
