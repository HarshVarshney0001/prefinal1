"""Single source of truth for paths and labels. Only P1 edits this file."""
from pathlib import Path

# --- Directories ---
ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
RAW = DATA / "raw"
OUT = DATA / "out"
OUT.mkdir(parents=True, exist_ok=True)

# --- Inputs ---
RAW_ITEMS = RAW / "items.csv"
MANUAL_LABELS = RAW / "manual_labels.csv"

# --- Outputs ---
S1_OUT = OUT / "s1_register.csv"
S1_REJECTED = OUT / "s1_rejected.csv"
S2_OUT = OUT / "s2_classified.csv"
S3_OUT = OUT / "s3_labeled.csv"
S3_AGREEMENT = OUT / "s3_agreement.json"
S4_R1 = OUT / "s4_r1_sentiment.csv"
S4_R2 = OUT / "s4_r2_impact.csv"

# --- Constants ---
RELEASE_DATE = "2026-10-06"

RAW_COLUMNS = [
    "id", "title", "author", "affiliation", "url",
    "date", "source_type", "quote", "paywalled",
]
AUTHOR_CLASSES = ["mathematician", "other", "unknown"]
TIERS = ["high", "medium", "low"]
SENTIMENTS = ["positive", "negative", "mixed", "neutral"]
ACTIVITIES = ["conjecture", "proof", "verification", "refereeing", "teaching"]
AREAS = [
    "number_theory", "algebra", "geometry", "topology", "analysis_pde",
    "combinatorics", "logic", "tcs", "math_physics",
]
