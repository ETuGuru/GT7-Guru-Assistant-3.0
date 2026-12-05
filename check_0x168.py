"""Fit the steering-angle relationship on one RSR run and evaluate the second."""

import csv
from pathlib import Path

import numpy as np


def samples(rows, run):
    chosen = [row for row in rows if row["run"] == run]
    angle = np.array([float(row["front_left_rad"]) for row in chosen])
    observed = np.array([float(row["value_0x168_m"]) for row in chosen])
    basis = np.column_stack((np.ones_like(angle), np.sin(angle), np.cos(angle)))
    return basis, observed


if __name__ == "__main__":
    with Path(__file__).with_name("rsr-0x168.csv").open(encoding="utf-8", newline="") as source:
        rows = list(csv.DictReader(source))
    training, reference = samples(rows, "calibration")
    coefficients, _, rank, _ = np.linalg.lstsq(training, reference, rcond=None)
    if rank != 3:
        raise ValueError("Insufficient steering variation for this fit.")
    holdout, observed = samples(rows, "validation")
    residual = holdout @ coefficients - observed
    print(f"Calibration: {len(training)} samples; validation: {len(observed)} samples")
    print("A, B, C (m):", coefficients)
    print(f"Validation RMSE: {np.sqrt(np.mean(residual**2)):.9g} m")
    print(f"Maximum absolute residual: {np.max(np.abs(residual)):.9g} m")
