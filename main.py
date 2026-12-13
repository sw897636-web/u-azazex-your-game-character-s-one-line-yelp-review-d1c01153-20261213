import os
from pathlib import Path

LINE = "★☆☆☆☆ He skipped my mom's funeral to sort potions, then asked why we're avenging her — her name's in the quest title. Loading tips know her better. Star's theirs; would not be controlled again."

assert 1 <= len(LINE) <= 199, "entry line must be 1-199 characters"
output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
