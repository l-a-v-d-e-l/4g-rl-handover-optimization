"""Repo-relative paths shared by the broker, the environments and the scripts.

Every runtime path is derived from the repository root so the project works
from any checkout location. Set HANDOVER_LOG_DIR to redirect srsRAN/broker
logs (e.g. to a larger disk); the srsenb configs must then point there too.
"""
import os
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]

LOG_DIR = Path(os.environ.get("HANDOVER_LOG_DIR", REPO_ROOT / "logs"))
ENB0_LOG = LOG_DIR / "enb0.log"
ENB1_LOG = LOG_DIR / "enb1.log"

MODELS_DIR = REPO_ROOT / "models"
RUNS_DIR = MODELS_DIR / "runs"
TENSORBOARD_DIR = MODELS_DIR / "archive" / "phase9_2_v5_invalid" / "tensorboard"  # legacy default for extract_tb
RESULTS_DIR = REPO_ROOT / "results"
