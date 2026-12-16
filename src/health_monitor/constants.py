from pathlib import Path

# Project directories, all made from repo root so nothing is hardcoded.

ROOT_DIR = Path(__file__).resolve().parents[2]

DATA_DIR = ROOT_DIR / "data"
RAW_DIR = DATA_DIR / "raw"
PROCESSED_DIR = DATA_DIR / "processed"

OUTPUT_DIR = ROOT_DIR / "outputs"
REPORTS_DIR = OUTPUT_DIR / "reports"
SCRIPTS_DIR = ROOT_DIR / "scripts"
