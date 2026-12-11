from pathlib import Path

ROOT = Path(__file__).parent.parent.parent
DATA_DIR = ROOT / "data"
OUT_PATH = ROOT / "output"
DATA_DIR.mkdir(exist_ok=True)
OUT_PATH.mkdir(exist_ok=True)
GOBIERNOS_REGIONALES = DATA_DIR / "gobiernos_regionales.csv"
