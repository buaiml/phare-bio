"""Turn a hERG blind-prediction CSV into the challenge's classification-track submission.

The hERG leaderboard wants `hERG_Tier`, a three-class label scored on Matthews correlation coefficient.
The framework has no three-class task kind, so `herg_train` regresses the percent inhibition at 10 uM the
tier is cut from, and this script applies the challenge's cuts:

    tier 0   < 30% inhibition
    tier 1   30-70%
    tier 2   >= 70%

Usage:

    python scripts/herg_submission.py <blind_predictions.csv> [-o herg_submission.csv]
"""

from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

LOW, HIGH = 30.0, 70.0


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("predictions", type=Path, help="A run's *_blind_predictions.csv with a hERG_Inhibition column")
    parser.add_argument("-o", "--out", type=Path, default=Path("herg_submission.csv"), help="Where to write the submission")
    parser.add_argument("--low", type=float, default=LOW, help=f"Tier 0/1 cut (default: {LOW})")
    parser.add_argument("--high", type=float, default=HIGH, help=f"Tier 1/2 cut (default: {HIGH})")
    args = parser.parse_args()

    df = pd.read_csv(args.predictions)
    if "hERG_Inhibition" not in df.columns:
        raise SystemExit(f"{args.predictions} has no hERG_Inhibition column; columns are {list(df.columns)}")

    tier = np.digitize(df["hERG_Inhibition"].to_numpy(), [args.low, args.high])
    out = pd.DataFrame({"Molecule_Name": df["Molecule_Name"], "SMILES": df["SMILES"], "hERG_Tier": tier})
    out.to_csv(args.out, index=False)

    counts = out["hERG_Tier"].value_counts().reindex([0, 1, 2], fill_value=0)
    print(f"wrote {len(out)} rows to {args.out}")
    print(f"tier 0: {counts[0]}   tier 1: {counts[1]}   tier 2: {counts[2]}")


if __name__ == "__main__":
    main()
