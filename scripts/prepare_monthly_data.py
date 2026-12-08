"""Prepare aligned monthly benchmark inputs from local provider snapshots."""

import argparse
import csv
import hashlib
import io
import json
import re
import tempfile
from decimal import Decimal, localcontext
from pathlib import Path
from zipfile import ZipFile

FRENCH_URL = "https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/F-F_Research_Data_Factors_CSV.zip"
CPI_URL = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=CPIAUCNS"
FIELDS = ("month", "market_return_usd", "treasury_bill_return_usd",
          "cpi_start", "cpi_end", "cpi_status")


def month_index(key):
    year, month = int(key[:4]), int(key[4:])
    if not 1 <= month <= 12:
        raise ValueError(f"Invalid month: {key}")
    return year * 12 + month - 1


def month_label(index):
    year, month = divmod(index, 12)
    return f"{year:04d}-{month + 1:02d}"


def insert_month(series, month, value, source):
    if series and month != next(reversed(series)) + 1:
        raise ValueError(f"{source}: missing, duplicate or out-of-order month {month_label(month)}")
    series[month] = value


def read_french(data):
    with ZipFile(io.BytesIO(data)) as archive:
        members = [entry for entry in archive.infolist() if not entry.is_dir()]
        if len(members) != 1:
            raise ValueError("Expected one French data file in the ZIP")
        rows = csv.reader(archive.read(members[0]).decode("utf-8-sig").splitlines())
        for row in rows:
            if [field.strip() for field in row] == ["", "Mkt-RF", "SMB", "HML", "RF"]:
                break
        else:
            raise ValueError("French factor header not found")

        series = {}
        for row in rows:
            if not row or not any(field.strip() for field in row):
                if series:
                    break
                continue
            key, *values = [field.strip() for field in row]
            if len(values) != 4 or not re.fullmatch(r"[0-9]{6}", key):
                raise ValueError(f"Invalid French monthly row: {row}")
            excess, _, _, bill = factors = [Decimal(value) for value in values]
            if any(not x.is_finite() or x in (Decimal("-99.99"), Decimal("-999")) for x in factors):
                raise ValueError(f"Invalid or missing French observation: {key}")
            with localcontext() as context:
                context.prec = 28
                market = (excess + bill) / 100
                bill = bill / 100
            if market <= -1 or bill <= -1:
                raise ValueError(f"Nonpositive benchmark gross return: {key}")
            insert_month(series, month_index(key), (market, bill), "French")
        return series


def read_cpi(data):
    rows = csv.DictReader(io.StringIO(data.decode("utf-8-sig")))
    if rows.fieldnames != ["observation_date", "CPIAUCNS"]:
        raise ValueError("Unexpected CPIAUCNS header")
    series = {}
    for row in rows:
        date, raw_value = row["observation_date"], row["CPIAUCNS"]
        if None in row or not re.fullmatch(r"[0-9]{4}-[0-9]{2}-01", date) or raw_value is None:
            raise ValueError(f"Invalid CPI row: {row}")
        value = None if raw_value.strip() in ("", ".") else Decimal(raw_value.strip())
        if value is not None and (not value.is_finite() or value <= 0):
            raise ValueError(f"Invalid CPI observation: {date}")
        insert_month(series, month_index(date[:7].replace("-", "")), value, "CPI")
    return series


def coverage(series):
    if not series:
        raise ValueError("Empty monthly source")
    return {"months": len(series), "first": month_label(next(iter(series))),
            "last": month_label(next(reversed(series)))}


def prepare(french_path, cpi_path, output_dir):
    if output_dir.exists():
        raise FileExistsError(f"Use a new output directory: {output_dir}")
    french_bytes, cpi_bytes = french_path.read_bytes(), cpi_path.read_bytes()
    market, cpi = read_french(french_bytes), read_cpi(cpi_bytes)

    def source_info(path, url, data, series):
        return {"filename": path.name, "url": url, "sha256": hashlib.sha256(data).hexdigest(),
                **coverage(series)}

    sources = {
        "DS-001": source_info(french_path, FRENCH_URL, french_bytes, market),
        "DS-002": source_info(cpi_path, CPI_URL, cpi_bytes, cpi),
    }
    if not (market.keys() & cpi.keys()):
        raise ValueError("French and CPI sources have no overlapping months")
    flagged = []
    output_dir.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output_dir.parent) as staging:
        bundle = Path(staging) / "bundle"
        bundle.mkdir()
        monthly_file = bundle / "monthly.csv"
        with monthly_file.open("w", encoding="utf-8", newline="") as stream:
            writer = csv.writer(stream, lineterminator="\n")
            writer.writerow(FIELDS)
            for month, (equity, bill) in market.items():
                start, end = cpi.get(month - 1), cpi.get(month)
                missing = [label for label, value in (("start", start), ("end", end)) if value is None]
                status = "missing_" + "_and_".join(missing) if missing else "observed"
                if missing:
                    flagged.append({"month": month_label(month), "cpi_status": status})
                writer.writerow((month_label(month), equity, bill, start, end, status))

        manifest = {
            "schema_version": 1,
            "transform_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            "sources": sources,
            "output": {"filename": monthly_file.name, "rows": len(market),
                       "sha256": hashlib.sha256(monthly_file.read_bytes()).hexdigest()},
            "cpi_blank_source_months": [month_label(month) for month, value in cpi.items() if value is None],
            "cpi_unavailable_endpoints": flagged,
        }
        (bundle / "manifest.json").write_bytes(
            (json.dumps(manifest, indent=2, sort_keys=True) + "\n").encode("utf-8")
        )
        bundle.rename(output_dir)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("french_zip", type=Path)
    parser.add_argument("cpi_csv", type=Path)
    parser.add_argument("output_dir", type=Path)
    args = parser.parse_args()
    prepare(args.french_zip, args.cpi_csv, args.output_dir)


if __name__ == "__main__":
    main()
