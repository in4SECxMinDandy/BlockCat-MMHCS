#!/usr/bin/env python3
"""Batch extract PE features from a folder of samples and append to a dataset CSV.

This script is intended to be run after placing real BlackCat or benign samples
into a local folder, producing feature vectors compatible with train_model.py.

Usage:
    python scripts/extract_features_from_folder.py --input-dir /path/to/samples --label blackcat --output datasets/blackcat_lite.csv
"""

import argparse
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from core.feature_extractor import NUM_FEATURES, extract_features
from core.logger_setup import get_logger, setup_logging

logger = get_logger(__name__)

FEATURE_COLS = [f"feature_{i}" for i in range(1, NUM_FEATURES + 1)]


def extract_from_folder(
    input_dir: Path,
    label: str,
    output_path: Path,
    extensions: set[str] | None = None,
) -> tuple[int, int]:
    """Extract features from all PE files in a directory and append to CSV.

    Args:
        input_dir: Directory containing sample files.
        label: Label to assign (e.g., "blackcat" or "benign").
        output_path: Path to dataset CSV (will be created if not exists).
        extensions: Set of file extensions to scan (default: .exe, .dll, .sys, .bin).

    Returns:
        Tuple of (success_count, error_count).
    """
    if extensions is None:
        extensions = {".exe", ".dll", ".sys", ".bin"}

    input_dir = Path(input_dir)
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    files = [
        fp for fp in input_dir.rglob("*")
        if fp.is_file() and fp.suffix.lower() in extensions
    ]
    logger.info("Found %d files in %s", len(files), input_dir)

    success = 0
    errors = 0
    rows: list[list] = []

    for fp in files:
        try:
            features = extract_features(fp)
            if not features:
                errors += 1
                continue
            row = [features[f"feature_{i}"] for i in range(1, NUM_FEATURES + 1)] + [label]
            rows.append(row)
            success += 1
        except Exception as e:
            logger.warning("Failed to extract features from %s: %s", fp, e)
            errors += 1

    file_exists = output_path.exists() and output_path.stat().st_size > 0
    with open(output_path, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(FEATURE_COLS + ["label"])
        writer.writerows(rows)

    logger.info("Appended %d rows to %s (%d errors)", success, output_path, errors)
    return success, errors


def main() -> None:
    """CLI entry point."""
    parser = argparse.ArgumentParser(
        description="Extract PE features from a folder and append to dataset CSV"
    )
    parser.add_argument(
        "--input-dir",
        type=Path,
        required=True,
        help="Directory containing sample files",
    )
    parser.add_argument(
        "--label",
        type=str,
        required=True,
        choices=["blackcat", "benign"],
        help="Label for these samples",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("datasets/blackcat_lite.csv"),
        help="Output dataset CSV (default: datasets/blackcat_lite.csv)",
    )
    parser.add_argument(
        "--extensions",
        type=str,
        default=".exe,.dll,.sys,.bin",
        help="Comma-separated file extensions to scan (default: .exe,.dll,.sys,.bin)",
    )
    args = parser.parse_args()

    setup_logging()

    ext_set = {e if e.startswith(".") else f".{e}" for e in args.extensions.split(",")}
    success, errors = extract_from_folder(
        input_dir=args.input_dir,
        label=args.label,
        output_path=args.output,
        extensions=ext_set,
    )
    logger.info("Done: %d success, %d errors", success, errors)


if __name__ == "__main__":
    main()
