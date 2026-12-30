"""Residuals of the secondary model of the LineReach study (exploratory; analysis plan, section 13, item 6).

Fits the secondary model exactly as h1_test.py does, with the functions of that script, and writes for every
municipality the incidents, the incidents the model expects and the Pearson residual. The figures of the model
are printed again: they must be those of the output of the test.

    python h1_residuals.py EXPOSURE.csv NEIGHBOURS.csv CALLS.csv RESIDUALS.csv

112 data: Servicio de Emergencias del Principado de Asturias (SEPA) - 112 Asturias, extraction of 19 November 2026.
"""

import csv
import sys
from pathlib import Path

import numpy as np
import statsmodels.api as sm

from h1_test import LINE_TYPES, PERMUTATIONS, SEED, count, moran, rate_ratio, read_calls, read_exposure, read_neighbours, secondary_model


def main(arguments: list[str]) -> None:
    if len(arguments) != 4:
        raise SystemExit(__doc__)
    exposure_file, neighbours_file, calls_file, residuals_file = [Path(argument) for argument in arguments]
    if residuals_file.exists():
        raise ValueError(f"{residuals_file.name} already exists: move it away first, nothing is written over")

    # Take the data: as in the test
    rows = read_exposure(exposure_file)
    codes = [row["ine_code"] for row in rows]
    weights = read_neighbours(neighbours_file, codes)
    incidents, _ = read_calls(calls_file, rows)
    dwellings = np.array([row["dwellings"] for row in rows], dtype=float)
    exposure_pp = 100 * np.array([row["dwellings_btn_osm_25"] for row in rows]) / dwellings
    line_density = np.array([row["line_km_per_km2"] for row in rows])
    line_incidents = count(incidents, codes, LINE_TYPES)

    # Calculate: the same model
    model = secondary_model(line_incidents, exposure_pp, line_density, dwellings)
    if not model["converged"]:
        raise ValueError("the negative binomial model did not converge")
    fit = model["negative binomial"]
    design = sm.add_constant(np.column_stack([exposure_pp, line_density]))
    expected = np.exp(design @ fit.params[:-1] + np.log(dwellings))
    residuals = model["pearson residuals"]
    ratio, low, high = rate_ratio(fit)
    density_ratio, density_low, density_high = rate_ratio(fit, position=2, step=1)
    i, p_i = moran(residuals, weights, np.random.default_rng(SEED))

    # Check the result
    own = (line_incidents - expected) / np.sqrt(expected + model["dispersion"] * expected ** 2)
    if not np.isfinite(expected).all() or not np.allclose(own, residuals):
        raise ValueError("the expected incidents do not give the residuals of the model")
    print(f"incidence rate ratio per 10 percentage points of exposure: {ratio:.3f} (95 % CI {low:.3f} to {high:.3f})")
    print(f"incidence rate ratio per 1 km of line per km2: {density_ratio:.3f} (95 % CI {density_low:.3f} to {density_high:.3f})")
    print(f"dispersion {model['dispersion']:.3f}; Moran's I of the Pearson residuals: {i:.3f}, pseudo p = {p_i:.3f} ({PERMUTATIONS} permutations)")
    print(f"incidents recorded {int(line_incidents.sum())}; the sum of what the model expects: {expected.sum():.0f} (a negative binomial model does not keep the total)")
    print(f"residuals: {int((residuals > 0).sum())} above zero, {int((residuals < 0).sum())} below; beyond 2 in size: {int((abs(residuals) > 2).sum())}")

    # Save
    with open(residuals_file, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(["ine_code", "name", "incidents", "expected", "pearson_residual"])
        for row, number, mean, residual in zip(rows, line_incidents, expected, residuals):
            writer.writerow([row["ine_code"], row["name"], int(number), f"{mean:.1f}", f"{residual:.3f}"])
    print(f"saved: {residuals_file.name}, {len(rows)} rows")


if __name__ == "__main__":
    main(sys.argv[1:])
