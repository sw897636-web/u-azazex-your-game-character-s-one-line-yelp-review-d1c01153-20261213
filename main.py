import os
from pathlib import Path

LINE = "★☆☆☆☆ Same tutorial spike pit, 11 deaths before the first boss. He calls it 'learning the timing'; I call it my commute. One star, and it's for the pit — it never misses."

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
output_path = output_dir / "entry.txt"
output_path.write_text(LINE + "\n", encoding="utf-8")
