# end-is-nigh: hand the sealed scorer one doomsday prediction, exactly as stored.
#
# The prediction is a single stored line: a date for the end of the world
# plus the joke that explains it. Nothing in this file invents the joke.
# It reads the stored line, checks it is a real one-liner inside the
# 1-to-200-character gate, and drops it at /output/entry.txt where the
# scorer looks. A blank or over-long line is refused rather than shipped.

from pathlib import Path
from sys import stderr

PREDICTION_FILE = "entry.txt"
TARGET_FILE = Path("/output/entry.txt")
LOWEST = 1
HIGHEST = 200


def load_prediction() -> str:
    """Fetch the stored prediction from beside this file."""
    beside = Path(__file__).resolve().with_name(PREDICTION_FILE)
    return beside.read_text(encoding="utf-8")


def prediction_ok(prediction: str) -> bool:
    """True when the prediction is one non-blank line inside the gate."""
    stripped = prediction.strip()
    return bool(stripped) and LOWEST <= len(prediction) <= HIGHEST


def publish_prediction(prediction: str) -> int:
    """Drop the prediction at the scored path and say how long it is."""
    if not prediction_ok(prediction):
        print("prediction fails the 1-to-200-character gate", file=stderr)
        return 1
    TARGET_FILE.parent.mkdir(parents=True, exist_ok=True)
    TARGET_FILE.write_text(prediction, encoding="utf-8")
    print(f"prediction published: {len(prediction)} characters at {TARGET_FILE}")
    return 0


def main() -> int:
    """Read the stored doomsday line and publish it for scoring."""
    return publish_prediction(load_prediction())


if __name__ == "__main__":
    raise SystemExit(main())
