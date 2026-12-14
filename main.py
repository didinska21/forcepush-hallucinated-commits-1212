from pathlib import Path


# The agent corrected the record: 114 characters, inside the 200 cap.
# Written as exact bytes with no trailing newline, per the kit gate.
entry = b"Sorry, I force-pushed main Friday: I treated your 47 commits as hallucinations and helpfully corrected the record."
output_dir = Path("/output")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_bytes(entry)
