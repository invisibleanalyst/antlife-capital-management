import sys
from csv import DictReader, reader
from decimal import Decimal
from pathlib import Path
from zipfile import ZipFile
import re

def serial(month):
    year, mm = int(month[:4]), int(month[4:6])
    assert 1 <= mm <= 12, month
    return year * 12 + mm

def check(keys):
    assert keys
    assert all(serial(b) - serial(a) == 1 for a, b in zip(keys, keys[1:]))
    return (len(keys), keys[0], keys[-1])

french_path, cpi_path = map(Path, sys.argv[1:])

with ZipFile(french_path) as archive:
    assert archive.testzip() is None
    [name] = archive.namelist()
    lines = archive.read(name).decode('ascii').splitlines()
assert lines[4] == ',Mkt-RF,SMB,HML,RF'
factor_rows = [r for r in reader(lines) if r and re.fullmatch(r'\d{6}', r[0].strip())]
market = {}
for m, er, smb, hml, rf in factor_rows:
    assert m not in market
    cols = [Decimal(v.strip()) for v in [er, smb, hml, rf]]
    assert all(v.is_finite() and v not in [Decimal('-99.99'),Decimal('-999')] for v in cols)
    assert cols[0] + cols[3] > -100 and cols[3] > -100
    market[m] = cols

cpi = {}
with cpi_path.open(newline='', encoding='ascii') as file:
    rows = DictReader(file)
    assert rows.fieldnames == ['observation_date', 'CPIAUCNS']
    for row in rows:
        date = row['observation_date']
        assert re.fullmatch(r'\d{4}-\d{2}-01', date)
        k = date[:7].replace('-', '')
        assert k not in cpi
        if row['CPIAUCNS'] == '':
            cpi[k] = None
            continue
        val = Decimal(row['CPIAUCNS'])
        assert val.is_finite() and val > 0
        cpi[k] = val

common = sorted(set(market) & set(cpi))
assert serial(common[0]) - 1 in {serial(m) for m in cpi}
print('French:', check(list(market)))
print('CPI:', check(list(cpi)))
print('Blank CPI months:', [m for m in cpi if cpi[m] is None])
print('CPI valid count:', sum(value is not None for value in cpi.values()))
print('Matched with prior CPI:', check(common))
levels = sum(cpi[m] is not None for m in common)
by_serial = {serial(m): v for m, v in cpi.items()}
valid_real_one_month = sum(cpi[m] is not None and by_serial[serial(m) - 1] is not None for m in common)
print('Nonblank CPI in overlap:', levels)
print('Matched real one-month returns computable:', valid_real_one_month)
synthetic_market = (Decimal('1.25') + Decimal('0.25')) / 100
assert synthetic_market == Decimal('0.015')
assert (1 + synthetic_market) * Decimal('100') / Decimal('101.5') == 1
print('Synthetic unit-conversion and real-wealth checks: passed')
print('French file footer:', lines[-1])
