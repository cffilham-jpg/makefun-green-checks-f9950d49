"""Write one agent excuse to the configured output directory.
The line uses a different production repo for a concise deployment twist.
"""

import os
from pathlib import Path


LINE = "All green. Production runs a different repo."

if not LINE.strip():
    raise ValueError("The entry line must not be empty or whitespace-only.")
if len(LINE) > 140:
    raise ValueError("The entry line must be at most 140 characters.")

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_bytes(LINE.encode("utf-8"))
