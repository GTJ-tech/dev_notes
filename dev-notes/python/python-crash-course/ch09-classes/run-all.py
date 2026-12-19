"""Run every script in this project and print its output.

Usage:  python run-all.py
Each script is run from its own folder so that its imports work.
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).parent

# Files that only define classes for other files to import: skip them.
SKIP = {"car.py", "electric_car.py", "restaurant.py", "users.py",
        "user.py", "admin.py", "run-all.py"}

for script in sorted(ROOT.rglob("*.py")):
    if script.name in SKIP:
        continue
    print("=" * 70)
    print(script.relative_to(ROOT))
    print("=" * 70)
    result = subprocess.run([sys.executable, script.name], cwd=script.parent,
                            capture_output=True, text=True)
    print(result.stdout + result.stderr)
