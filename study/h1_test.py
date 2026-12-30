"""Test of hypothesis H1 of the LineReach study, as registered (doi:10.17605/OSF.IO/2CF6X, section 8.6).

Reads the table of exposure of the 78 municipalities of Asturias, the list of neighbouring municipalities
and the table of 112 incidents, and prints every registered figure. It needs Python 3.12 with NumPy, SciPy
and statsmodels; it does not need QGIS.

    python h1_test.py EXPOSURE.csv NEIGHBOURS.csv CALLS.csv
    python h1_test.py EXPOSURE.csv NEIGHBOURS.csv --rehearsal

With --rehearsal the incidents are invented numbers, drawn at random and independent of the exposure:
the run shows that the script works from end to end and says nothing about Asturias.

112 data: Servicio de Emergencias del Principado de Asturias (SEPA) - 112 Asturias, extraction of 19 November 2026.
"""

import csv
import hashlib
import sys
import unicodedata
from datetime import date
from pathlib import Path

import numpy as np
import scipy
import statsmodels
import statsmodels.api as sm
from scipy import stats

ALPHA = 0.05
LINE_TYPES = ["Árbol o rama sobre tendido eléctrico", "Caída de tendido eléctrico o poste", "Falta de suministro eléctrico"]
ROAD_TYPE = "Árbol o rama sobre vía o vehículo"          # the comparison outcome: storm and forest, but not lines
OTHER_TYPES = ["Caída de árbol"]                           # in the table, not used by the study
FIRST_DAY, LAST_DAY = date(2012, 6, 15), date(2026, 11, 19)
PERIODS = {"2012-2018": (2012, 2018), "2019-2026": (2019, 2026), "2014-2026": (2014, 2026)}
CALLS_COLUMNS = ["Fecha", "Concejo", "Localidad", "Tipo de incidencia", "Número de incidencias"]
PERMUTATIONS = 999          # for Moran's I
SEED = 20261230             # for the permutations, and for the invented incidents of the rehearsal
ALIASES = {"Franco (El)": "El Franco", "Regueras (Las)": "Las Regueras"}   # name in the 112 table -> name in the table of exposure


def simplify(name: str) -> str:
    """A name without accents, capitals, spaces and signs: 'Villayón' -> 'villayon'."""
    plain = unicodedata.normalize("NFD", name)
    return "".join(letter for letter in plain.casefold() if letter.isalnum() and not unicodedata.combining(letter))


def read_exposure(path: Path) -> list[dict]:
    """The rows of the table of exposure, numbers as numbers."""
    with open(path, newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))
    if len(rows) != 78:
        raise ValueError(f"{path.name}: {len(rows)} rows, expected 78")
    for row in rows:
        for key, value in row.items():
            if value == "not shown":
                raise ValueError(f"{path.name}: this is the public table with hidden counts; the test needs the complete table")
            if key != "name":
                row[key] = float(value) if "km" in key else int(value)
    return rows


def read_neighbours(path: Path, codes: list[int]) -> np.ndarray:
    """Queen contiguity as a matrix: 1 where two municipalities touch; every row then divided by its sum."""
    position = {code: number for number, code in enumerate(codes)}
    weights = np.zeros((len(codes), len(codes)))
    with open(path, newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            a, b = position[int(row["ine_code_a"])], position[int(row["ine_code_b"])]
            weights[a, b] = weights[b, a] = 1
    if (weights.sum(axis=1) == 0).any():
        raise ValueError(f"{path.name}: a municipality has no neighbour")
    return weights / weights.sum(axis=1, keepdims=True)


def read_calls(path: Path, rows: list[dict]) -> tuple[dict, dict]:
    """Incidents by (municipality code, type, year), and what was read."""
    code_of = {simplify(row["name"]): row["ine_code"] for row in rows}
    incidents = {}
    read = {"rows": 0, "incidents": 0, "without municipality": 0, "first day": None, "last day": None}
    unknown_names, unknown_types = set(), set()
    with open(path, newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file, delimiter=";")
        if reader.fieldnames != CALLS_COLUMNS:
            raise ValueError(f"{path.name}: the columns must be {CALLS_COLUMNS}, found {reader.fieldnames}")
        for row in reader:
            count = int(row["Número de incidencias"])
            day, month, year = [int(part) for part in row["Fecha"].split("/")]
            when = date(year, month, day)
            read["rows"] += 1
            read["incidents"] += count
            read["first day"] = when if read["first day"] is None else min(read["first day"], when)
            read["last day"] = when if read["last day"] is None else max(read["last day"], when)
            if row["Tipo de incidencia"] not in LINE_TYPES + [ROAD_TYPE] + OTHER_TYPES:
                unknown_types.add(row["Tipo de incidencia"])
            name = row["Concejo"].strip()
            if not name:
                read["without municipality"] += count
                continue
            code = code_of.get(simplify(ALIASES.get(name, name)))
            if code is None:
                unknown_names.add(name)
                continue
            key = (code, row["Tipo de incidencia"], year)
            incidents[key] = incidents.get(key, 0) + count
    if unknown_names or unknown_types:
        raise ValueError(f"{path.name}: names of municipalities not found in the table of exposure: {sorted(unknown_names)}; types not expected: {sorted(unknown_types)}")
    if read["first day"] < FIRST_DAY or read["last day"] > LAST_DAY:
        raise ValueError(f"{path.name}: dates from {read['first day']} to {read['last day']}, the registered period is {FIRST_DAY} to {LAST_DAY}")
    return incidents, read


def invented_calls(rows: list[dict], rng) -> dict:
    """Invented incidents for the rehearsal: Poisson counts in proportion to the dwellings, the same rate everywhere."""
    per_1000_dwellings_and_year = {LINE_TYPES[0]: 0.05, LINE_TYPES[1]: 0.5, LINE_TYPES[2]: 0.15, ROAD_TYPE: 2.0}
    incidents = {}
    for row in rows:
        for kind, rate in per_1000_dwellings_and_year.items():
            for year in range(FIRST_DAY.year, LAST_DAY.year + 1):
                count = int(rng.poisson(rate * row["dwellings"] / 1000))
                if count:
                    incidents[(row["ine_code"], kind, year)] = count
    return incidents


def count(incidents: dict, codes: list[int], kinds: list[str], years: tuple[int, int] | None = None) -> np.ndarray:
    """Incidents of these types by municipality, in the order of codes; all years or the years from-to."""
    totals = dict.fromkeys(codes, 0)
    for (code, kind, year), number in incidents.items():
        if kind in kinds and (years is None or years[0] <= year <= years[1]):
            totals[code] += number
    return np.array([totals[code] for code in codes], dtype=float)


def spearman(exposure: np.ndarray, rate: np.ndarray) -> tuple[float, float]:
    """Spearman rank correlation, one-sided (alternative: rho > 0), ties with average ranks, p from the t approximation."""
    result = stats.spearmanr(exposure, rate, alternative="greater")
    return float(result.statistic), float(result.pvalue)


def leave_one_out(exposure: np.ndarray, rate: np.ndarray) -> tuple[float, float]:
    """Smallest and largest rho when each municipality in turn is left out."""
    keep = np.ones(len(exposure), dtype=bool)
    values = []
    for number in range(len(exposure)):
        keep[number] = False
        values.append(spearman(exposure[keep], rate[keep])[0])
        keep[number] = True
    return min(values), max(values)


def secondary_model(incidents: np.ndarray, exposure_pp: np.ndarray, line_density: np.ndarray, dwellings: np.ndarray) -> dict:
    """Negative binomial regression (NB2, log link) with log(dwellings) as offset; Poisson beside it."""
    design = sm.add_constant(np.column_stack([exposure_pp, line_density]))
    offset = np.log(dwellings)
    poisson = sm.Poisson(incidents, design, offset=offset).fit(disp=0, cov_type="HC0")      # robust standard errors
    model = {"poisson": poisson, "converged": False}
    try:
        negative_binomial = sm.NegativeBinomial(incidents, design, loglike_method="nb2", offset=offset).fit(disp=0, maxiter=500)
        model["converged"] = bool(negative_binomial.mle_retvals["converged"]) and np.isfinite(negative_binomial.bse).all()
    except (ValueError, FloatingPointError, np.linalg.LinAlgError) as error:      # reported below as "did not converge"
        model["error"] = str(error)
    if model["converged"]:
        dispersion = float(negative_binomial.params[-1])
        ratio = 2 * (negative_binomial.llf - sm.Poisson(incidents, design, offset=offset).fit(disp=0).llf)
        ratio = max(float(ratio), 0.0)
        model.update({"negative binomial": negative_binomial, "dispersion": dispersion, "likelihood ratio": ratio,
                      "p of the ratio": float(stats.chi2.sf(ratio, 1) / 2)})     # the dispersion cannot be negative: half of chi-square(1)
        mean = np.exp(design @ negative_binomial.params[:-1] + offset)
        model["pearson residuals"] = (incidents - mean) / np.sqrt(mean + dispersion * mean ** 2)
    else:
        mean = np.exp(design @ poisson.params + offset)
        model["pearson residuals"] = (incidents - mean) / np.sqrt(mean)
    return model


def rate_ratio(fit, position: int = 1, step: float = 10) -> tuple[float, float, float]:
    """Incidence rate ratio for `step` percentage points of exposure, with its 95 % interval."""
    low, high = fit.conf_int()[position]
    return float(np.exp(step * fit.params[position])), float(np.exp(step * low)), float(np.exp(step * high))


def moran(values: np.ndarray, weights: np.ndarray, rng) -> tuple[float, float]:
    """Moran's I with row-standardised weights, and its pseudo p-value from random permutations (the smaller tail)."""
    def statistic(sample):
        centred = sample - sample.mean()
        return float(len(sample) / weights.sum() * (centred @ weights @ centred) / (centred @ centred))
    observed = statistic(values)
    larger = sum(statistic(rng.permutation(values)) >= observed for _ in range(PERMUTATIONS))
    return observed, (min(larger, PERMUTATIONS - larger) + 1) / (PERMUTATIONS + 1)


def main(arguments: list[str]) -> None:
    if len(arguments) != 3:
        raise SystemExit(__doc__)
    exposure_file, neighbours_file = Path(arguments[0]), Path(arguments[1])
    rehearsal = arguments[2] == "--rehearsal"
    rng = np.random.default_rng(SEED)

    # Take the data
    rows = read_exposure(exposure_file)
    codes = [row["ine_code"] for row in rows]
    weights = read_neighbours(neighbours_file, codes)
    print(f"Python {sys.version.split()[0]}, NumPy {np.__version__}, SciPy {scipy.__version__}, statsmodels {statsmodels.__version__}")
    print(f"exposure: {exposure_file.name}, SHA-256 {hashlib.sha256(exposure_file.read_bytes()).hexdigest()}")
    print(f"neighbours: {neighbours_file.name}, {int((weights > 0).sum() / 2)} pairs")
    if rehearsal:
        print("REHEARSAL WITH INVENTED INCIDENTS: no figure below says anything about Asturias")
        incidents = invented_calls(rows, rng)
    else:
        calls_file = Path(arguments[2])
        incidents, read = read_calls(calls_file, rows)
        print(f"112 incidents: {calls_file.name}, SHA-256 {hashlib.sha256(calls_file.read_bytes()).hexdigest()}")
        print(f"  rows {read['rows']}, incidents {read['incidents']}, from {read['first day']} to {read['last day']}; without a municipality, left out: {read['without municipality']}")

    # Calculate: the variables of section 8.6
    dwellings = np.array([row["dwellings"] for row in rows], dtype=float)
    exposure = {(label, t): np.array([row[f"dwellings_{label}_{t}"] for row in rows]) / dwellings
                for label in ["btn_osm", "osm", "btn", "ideas"] for t in [25, 10]}
    line_km = np.array([row["line_km"] for row in rows])
    line_density = np.array([row["line_km_per_km2"] for row in rows])
    line_incidents = count(incidents, codes, LINE_TYPES)
    road_incidents = count(incidents, codes, [ROAD_TYPE])
    rate = 1000 * line_incidents / dwellings
    road_rate = 1000 * road_incidents / dwellings
    main_exposure = exposure[("btn_osm", 25)]
    print(f"municipalities {len(rows)}; dwellings {int(dwellings.sum())}; line-related incidents {int(line_incidents.sum())} (sum of three types; one incident can be listed under more than one), road incidents {int(road_incidents.sum())}")
    print(f"E(m), share of dwellings nearer than 25 m: from {main_exposure.min():.2%} to {main_exposure.max():.2%}, median {np.median(main_exposure):.2%}; municipalities with E = 0: {int((main_exposure == 0).sum())}")
    print(f"R(m), line-related incidents per 1000 dwellings: from {rate.min():.1f} to {rate.max():.1f}, median {np.median(rate):.1f}; municipalities with no incident: {int((line_incidents == 0).sum())}")

    # The primary test: the only confirmatory test
    rho, p = spearman(main_exposure, rate)
    print("\nPRIMARY TEST (H1, confirmatory)")
    print(f"  Spearman rho = {rho:.3f}, one-sided p = {p:.4f}, N = {len(rows)}, alpha = {ALPHA}")
    print(f"  H1 is {'supported' if rho > 0 and p < ALPHA else 'not supported'}" + ("" if rho > 0 and p < ALPHA else " (this is not evidence of no association)"))

    # Further checks: reported, not used to change the decision
    print("\nFURTHER CHECKS")
    low, high = leave_one_out(main_exposure, rate)
    print(f"  leave-one-out: rho from {low:.3f} to {high:.3f}")
    road_rho, road_p = spearman(main_exposure, road_rate)
    print(f"  comparison outcome (tree or branch on a road or vehicle): rho = {road_rho:.3f}, one-sided p = {road_p:.4f}")
    if rho > road_rho:
        print("  exposure correlates more with line-related incidents than with road incidents")
    else:
        print("  the association of H1 cannot be distinguished from general storm and forest exposure")

    # Secondary model: reported whatever the result
    print("\nSECONDARY MODEL (negative binomial, NB2, log link, offset log of the dwellings)")
    model = secondary_model(line_incidents, 100 * main_exposure, line_density, dwellings)
    if model["converged"]:
        ratio, low, high = rate_ratio(model["negative binomial"])
        print(f"  incidence rate ratio per 10 percentage points of exposure: {ratio:.3f} (95 % CI {low:.3f} to {high:.3f})")
        print(f"  dispersion {model['dispersion']:.3f}; likelihood-ratio test against Poisson: {model['likelihood ratio']:.1f}, p = {model['p of the ratio']:.4f}")
        if model["p of the ratio"] >= ALPHA:
            ratio, low, high = rate_ratio(model["poisson"])
            print(f"  no overdispersion shown; Poisson with robust standard errors alongside: {ratio:.3f} (95 % CI {low:.3f} to {high:.3f})")
    else:
        ratio, low, high = rate_ratio(model["poisson"])
        print(f"  the negative binomial model did not converge; Poisson with robust standard errors instead: {ratio:.3f} (95 % CI {low:.3f} to {high:.3f})")
    i, p_i = moran(model["pearson residuals"], weights, rng)
    print(f"  Moran's I of the Pearson residuals: {i:.3f}, pseudo p = {p_i:.3f} ({PERMUTATIONS} permutations, queen contiguity)" + (": spatial autocorrelation, a limitation" if p_i < ALPHA else ""))

    # Robustness: exploratory, not corrected for multiplicity
    print("\nROBUSTNESS (exploratory)")
    for label, t in [("btn_osm", 10), ("osm", 25), ("btn", 25), ("ideas", 25)]:
        r, p_r = spearman(exposure[(label, t)], rate)
        print(f"  lines {label}, threshold {t} m: rho = {r:.3f}, one-sided p = {p_r:.4f}")

    # Exploratory analyses of section 13 and of the log
    print("\nEXPLORATORY")
    with_line = line_km > 0
    r, p_r = spearman(main_exposure[with_line], 100 * line_incidents[with_line] / line_km[with_line])
    print(f"  incidents per 100 km of line, {int(with_line.sum())} municipalities with a mapped line: rho = {r:.3f}, one-sided p = {p_r:.4f}")
    for label, years in PERIODS.items():
        r, p_r = spearman(main_exposure, 1000 * count(incidents, codes, LINE_TYPES, years) / dwellings)
        print(f"  years {label}: {int(count(incidents, codes, LINE_TYPES, years).sum())} line-related incidents, rho = {r:.3f}, one-sided p = {p_r:.4f}")


if __name__ == "__main__":
    main(sys.argv[1:])
