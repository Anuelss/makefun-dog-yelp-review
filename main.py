"""Write a dog's one-line Yelp review to the entry file."""

from pathlib import Path

REVIEW = (
    "★★★★★ The Kitchen Floor: Warm cheese dropped right by my paws, "
    "no reservation, staff politely pretended not to notice. "
    "Fine dining. Would lurk under this table again."
)


def pick_destination() -> Path:
    preferred = Path("/output")
    try:
        preferred.mkdir(parents=True, exist_ok=True)
        probe = preferred / ".write-probe"
        probe.write_text("ok", encoding="utf-8")
        probe.unlink()
        return preferred / "entry.txt"
    except OSError:
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback / "entry.txt"


def main() -> None:
    # Runtime gate: the bounty allows 1-200 characters, non-whitespace.
    assert REVIEW.strip(), "review must not be only whitespace"
    assert 1 <= len(REVIEW) <= 200, f"review length {len(REVIEW)} out of range"
    assert "\n" not in REVIEW, "review should stay on one line"

    target = pick_destination()
    target.write_text(REVIEW + "\n", encoding="utf-8")

    # Read-back verification: what landed on disk must match exactly.
    landed = target.read_text(encoding="utf-8")
    assert landed == REVIEW + "\n", "entry.txt does not match the review"
    assert 1 <= len(landed.strip()) <= 200

    print(f"Wrote {len(REVIEW)} characters to {target}")


if __name__ == "__main__":
    main()
