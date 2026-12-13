"""Write one bathroom-mirror note to the grader's output file."""

import os

NOTE = (
    "Morning, love \u2014 coffee's on, keys by the door, "
    "and that bedhead? Just your brain still loading. You've got today."
)


def checked_note() -> str:
    # Gate: 1-140 characters, a single non-empty line.
    assert 1 <= len(NOTE) <= 140, len(NOTE)
    assert "\n" not in NOTE and NOTE.strip() == NOTE
    return NOTE


def main() -> None:
    payload = checked_note() + "\n"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(payload)
    # Read back what landed on disk; fail loudly if it drifted.
    with open(target, encoding="utf-8") as fh:
        assert fh.read() == payload


if __name__ == "__main__":
    main()
