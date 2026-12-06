from pathlib import Path

# The finished image sits next to this file.
source = Path(__file__).resolve().parent / "entry.png"

# The contest expects the image here.
target = Path("/output/entry.png")
target.parent.mkdir(parents=True, exist_ok=True)

# Copy the bytes exactly, so every run gives the same file.
target.write_bytes(source.read_bytes())
