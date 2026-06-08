from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "models" / "u2net_branch_new.pth"

CAPTURES_DIR = BASE_DIR / "app" / "static" / "captures"

RESULTS_DIR = BASE_DIR / "app" / "static" / "results"

CAPTURES_DIR.mkdir(parents=True, exist_ok=True)

RESULTS_DIR.mkdir(parents=True, exist_ok=True)