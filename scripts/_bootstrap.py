"""Makes the `handover` package importable when a script is run directly
(`python3 scripts/train_ppo.py`) without installing the project."""
import sys
from pathlib import Path

_ROOT = str(Path(__file__).resolve().parents[1])
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)
