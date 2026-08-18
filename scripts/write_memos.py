from pathlib import Path
import subprocess
import sys

# Canonical runner for the archived memo batches.
archive = Path(__file__).resolve().parents[1] / "archive_stale" / "scripts"
files = sorted(archive.glob("write_memos*.py"), key=lambda p: p.name)

for file in files:
    print(f"Running {file.name}")
    result = subprocess.run([sys.executable, str(file)])
    if result.returncode:
        raise SystemExit(result.returncode)
