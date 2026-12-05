"""SOL Tomorrow entry: writes one sharp Solana price call to /output/entry.txt."""

import os

CALL = (
    "SOL closes tomorrow at $60, in a $58-$62 range: today's 16% flush to $52 "
    "on heavy volume exhausted sellers and the $52-$55 shelf held, so crowded "
    "shorts fuel a relief bounce. Invalidation: a daily close below $52."
)


def main() -> None:
    # The gate accepts 1 to 300 UTF-8 characters; fail loudly instead of
    # writing a text the scorer would refuse.
    if not 1 <= len(CALL) <= 300 or not CALL.strip():
        raise ValueError("call must be 1 to 300 non-blank characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(CALL)


if __name__ == "__main__":
    main()
