# One egg, upgraded well past its pay grade.
# Recipe lives in TEXT; everything below is just plating.
import os
from pathlib import Path

TEXT = (
    "Soft-scramble one egg in butter, fold in chili crisp, chives, and "
    "a spoon of Greek yogurt; serve on sourdough with flaky salt and "
    "lemon zest."
)


def serve() -> Path:
    # Default plate is /output; OUTPUT_DIR swaps in a test plate.
    plate = Path(os.getenv("OUTPUT_DIR", "/output"))
    plate.mkdir(parents=True, exist_ok=True)
    dish = plate / "entry.txt"
    dish.write_text(TEXT + "\n", encoding="utf-8")
    # Hand back the path in case a caller wants to check the plate.
    return dish


if __name__ == "__main__":
    serve()
