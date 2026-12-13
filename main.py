import os
from pathlib import Path

LINE = "★☆☆☆☆ He mashed skip through my mother's funeral, then asked why we're avenging her. The loading-screen tips know her better than he does. Would not be controlled again."

assert 1 <= len(LINE) <= 199 and "\n" not in LINE, "entry must be one line of 1-199 characters"
output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
