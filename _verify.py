import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

from scripts.build_blackcat_dataset import build_dataset, save_dataset
from train_model import train_model

# Generate dataset
rows = build_dataset(blackcat_count=200, benign_count=800)
dataset_path = Path("datasets/blackcat_lite.csv")
save_dataset(rows, dataset_path)
print(f"Dataset created: {dataset_path} ({len(rows)} rows)")

# Train model
train_model(
    dataset_path=dataset_path,
    output_path=Path("models/blackcat_rf_model.pkl"),
    n_estimators=100,
    max_depth=15,
    seed=42,
)
print("Model trained and saved.")

# Test CLI import
try:
    from core.config_manager import load_config
    from core.scanner import Scanner
    from core.ml_engine import MLEngine
    from core.pe_analyzer import analyze
    from core.yara_engine import YaraEngine
    from gui.app import BlackCatApp
    print("All imports successful.")
except Exception as e:
    print(f"Import error: {e}")
