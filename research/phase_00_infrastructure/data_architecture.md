# ACM-000-001 · Monthly data pipeline

## Reproduce the bundle

Save the original [French ZIP](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/F-F_Research_Data_Factors_CSV.zip) and [FRED CPI CSV](https://fred.stlouisfed.org/graph/fredgraph.csv?id=CPIAUCNS) under a new dated directory in `data/raw/`. Record the acquisition date and keep the original bytes. Run from the repository root using Python 3.12:

```sh
python scripts/prepare_monthly_data.py \
  data/raw/2026-12-08/french.zip data/raw/2026-12-08/cpi.csv \
  data/processed/2026-12-08
```

The script reads each file once, leaves it intact and publishes the CSV and manifest as one bundle after validation. Use a new output directory for each run. The manifest records the source URLs, coverage, SHA-256 fingerprints for inputs, code and output, and missing CPI endpoint flags. File names in the manifest describe the supplied files. The fingerprint identifies the snapshot because both provider URLs are rolling. Keep raw files and derived returns outside Git pending an applicable storage and reuse decision. Track metadata in Git.

## Output and checks

One row per French monthly observation. The market return is (Mkt-RF + RF) / 100 and the Treasury-bill return is RF / 100. Both are decimal nominal USD research returns. CPI levels correspond to the prior month and current month. A missing endpoint produces an empty CPI field and an explicit status. The full nominal timeline is retained. The parser rejects missing calendar rows, duplicates, out-of-order dates, invalid numbers and nonpositive gross returns or CPI levels. It excludes the French annual section. These data are for retrospective descriptions. Using either series for decisions would require separate release-date and vintage controls.

## Verification on 8 December 2026

The official downloads matched the fingerprints recorded in the Phase 0 source audit. Two independent runs on the same inputs produced byte-identical CSVs and manifests. The bundle has 1,203 nominal rows. October 2025 has a missing ending CPI level and November 2025 has a missing starting CPI level. This leaves 1,201 rows with both CPI endpoints. Synthetic checks covered percentage conversion, annual-row exclusion, duplicate and missing months, invalid CPI and refusal to overwrite an existing bundle. See the [run manifest](../../data/metadata/acm-000-001-2026-12-08.json).

The pipeline prepares data and records quality flags. The Phase 1 registration will specify the analysis window and how affected real-return observations are handled.
