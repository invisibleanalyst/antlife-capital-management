"""Reproduce REP-001 using the pinned Jordà et al. Dataverse V2 archive."""
import argparse
from hashlib import sha256
from io import BytesIO
import json
from math import isclose, isfinite
from pathlib import Path
import platform
from statistics import mean
from zipfile import ZipFile

import pandas as pd

ARCHIVE_HASH = "7cf356d67e8c97aae2fa02618dc0344a7145638a737c85af808e1448549e445a"
ROOT = "RORE_QJE_replication_v2/"
MEMBERS = {
    "data/rore_public_main.dta": "1d815dadf81ba3d2c3710c70b53f7088b8c456051b5f8f4bc00f9d57d9a763b8",
    "data/rore_public_supplement.dta": "bd7ec21e28b2eee0d12ae43165005329c71c7609d14a0c3d8407e5fd7f81dcfd",
    "qje_tables/Table_02.tex": "2cbbcfb588e643ff2a5917a27085b71a34fc8bb4f383649018d4ddf5c01bcab1",
}
RETURNS = ["eq_tr", "bill_rate", "bond_tr", "housing_tr"]
METRICS = ["equity_pct", "bills_pct", "premium_pp"]


def load_real_returns(path):
    if pd.__version__ != "2.2.3":
        raise ValueError("Use the registered pandas version 2.2.3")
    raw = path.read_bytes()
    if sha256(raw).hexdigest() != ARCHIVE_HASH:
        raise ValueError("Archive checksum mismatch")
    with ZipFile(BytesIO(raw)) as archive:
        files = {name: archive.read(ROOT + name) for name in MEMBERS}
    if any(sha256(files[name]).hexdigest() != digest for name, digest in MEMBERS.items()):
        raise ValueError("Member checksum mismatch")

    main, supplement = (pd.read_stata(BytesIO(files[name]), convert_categoricals=False)
                        for name in list(MEMBERS)[:2])
    main = main[["iso", "year", *RETURNS]]
    supplement = supplement[["iso", "year", "inflation"]]
    data = main.merge(supplement, on=["iso", "year"], how="outer", validate="one_to_one", indicator=True)
    if len(data) != 2336 or data.iso.nunique() != 16 or not data["_merge"].eq("both").all():
        raise ValueError("Unexpected country-year universe")
    years = data.year.dt.year
    if years.min() != 1870 or years.max() != 2015:
        raise ValueError("Unexpected year coverage")
    for column in [*RETURNS, "inflation"]:
        if not data[column].dropna().map(isfinite).all():
            raise ValueError(f"Nonfinite input in {column}")
    if (data.inflation <= -1).any():
        raise ValueError("Nonpositive gross inflation")
    real = (1 + data[RETURNS].astype("float64")).div(1 + data.inflation.astype("float64"), axis=0) - 1
    for column in RETURNS:
        if not real[column].dropna().map(isfinite).all():
            raise ValueError(f"Nonfinite real return in {column}")
    return data.iso, years, real


def run(path):
    _, years, real = load_real_returns(path)
    eligible = real.notna().all(axis=1)
    selections = {"full": (eligible, 1767, ("6.88", "1.03", "5.85")),
                  "1950_onward": (eligible & years.ge(1950), 1022, ("8.30", "0.88", "7.42"))}
    if any(int(mask.sum()) != count for mask, count, _ in selections.values()):
        raise ValueError("Registered sample counts failed")

    panels = {}
    for panel, (mask, count, targets) in selections.items():
        stocks, bills = real.loc[mask, "eq_tr"], real.loc[mask, "bill_rate"]
        computed = [100 * mean(stocks), 100 * mean(bills), 100 * mean(stocks - bills)]
        if not isclose(computed[2], computed[0] - computed[1], abs_tol=1e-10, rel_tol=0):
            raise ArithmeticError("Unrounded premium cross-check failed")
        metrics = {}
        for key, value, target in zip(METRICS, computed, targets, strict=True):
            displayed = f"{value:.2f}"
            metrics[key] = dict(computed=value, displayed=displayed, published=target,
                                residual=value - float(target), match=displayed == target)
        panels[panel] = dict(country_years=count, metrics=metrics)

    matches = all(m["match"] for p in panels.values() for m in p["metrics"].values())
    return dict(archive_sha256=ARCHIVE_HASH, python=platform.python_version(),
                pandas=pd.__version__, panels=panels,
                verdict="reproduced" if matches else "not_reproduced")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    args = parser.parse_args()
    print(json.dumps(run(args.archive), indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
