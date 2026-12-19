"""Build data/*.csv from archive/une_rt_m.csv (Eurostat monthly unemployment, seasonally adjusted).
    python3 scripts/build.py        (standard library only)

unemployment.csv: one row per country (or EU / euro area total) and month, with the unemployment
rate for all ages and for under-25s and Eurostat's flags. eu-selected.csv: the EU-27 and four
countries from 2000 (the chart's input). Stops if the header changes, an area or flag is unknown,
a series or key is unexpected or repeated, a rate is outside
0-100, or the EU-27 has no data in the last four months. The United Kingdom, the United States
and Japan are left out: Eurostat's reuse permission does not cover them.
"""
import csv, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
HEADER = ["DATAFLOW", "LAST UPDATE", "freq", "s_adj", "age", "unit", "sex", "geo", "TIME_PERIOD", "OBS_VALUE",
          "OBS_FLAG", "CONF_STATUS"]
AREAS = {
    "EU27_2020": "European Union (27)", "EA21": "Euro area (21)",
    "AT": "Austria", "BE": "Belgium", "BG": "Bulgaria", "CY": "Cyprus", "CZ": "Czechia", "DE": "Germany",
    "DK": "Denmark", "EE": "Estonia", "EL": "Greece", "ES": "Spain", "FI": "Finland", "FR": "France",
    "HR": "Croatia", "HU": "Hungary", "IE": "Ireland", "IT": "Italy", "LT": "Lithuania", "LU": "Luxembourg",
    "LV": "Latvia", "MT": "Malta", "NL": "Netherlands", "PL": "Poland", "PT": "Portugal", "RO": "Romania",
    "SE": "Sweden", "SI": "Slovenia", "SK": "Slovakia",
    "IS": "Iceland", "NO": "Norway", "CH": "Switzerland", "BA": "Bosnia and Herzegovina",
    "MK": "North Macedonia", "TR": "Türkiye",
}
# Eurostat's reuse permission covers EU, EFTA and candidate countries only; its notice says to
# remove other countries' data (here the United Kingdom, the United States and Japan) before reuse.
EXCLUDED = {"UK", "US", "JP"}
FLAGS = {"", "p", "b", "d", "u", "e", "bp", "bd", "pd", "c"}
COLS = {"TOTAL": "rate", "Y_LT25": "rate_under_25"}

with open(ROOT / "archive" / "une_rt_m.csv", newline="", encoding="utf-8") as f:
    r = csv.DictReader(f)
    if r.fieldnames != HEADER:
        raise SystemExit(f"build: header changed: {r.fieldnames}")
    v = {}
    for x in r:
        if x["geo"] in EXCLUDED:
            continue
        if (x["freq"], x["s_adj"], x["unit"], x["sex"]) != ("M", "SA", "PC_ACT", "T") or x["age"] not in COLS:
            raise SystemExit(f"build: unexpected series: {x}")
        if x["CONF_STATUS"]:
            raise SystemExit(f"build: confidential value: {x}")
        if x["geo"] not in AREAS:
            raise SystemExit(f"build: unknown area {x['geo']}")
        if x["OBS_FLAG"] not in FLAGS:
            raise SystemExit(f"build: unknown flag {x['OBS_FLAG']!r}")
        if x["OBS_VALUE"] == "":
            continue
        val = float(x["OBS_VALUE"])
        if not 0 <= val <= 100:
            raise SystemExit(f"build: rate out of range: {x}")
        key = (x["geo"], x["TIME_PERIOD"], x["age"])
        if key in v:
            raise SystemExit(f"build: duplicate {key}")
        v[key] = (x["OBS_VALUE"], x["OBS_FLAG"])

rows = []
for geo, name in AREAS.items():
    for d in sorted({k[1] for k in v if k[0] == geo}):
        t = v.get((geo, d, "TOTAL"), ("", ""))
        y = v.get((geo, d, "Y_LT25"), ("", ""))
        rows.append([d, geo, name, t[0], y[0], t[1], y[1]])
import datetime  # noqa: E402
cutoff = (datetime.date.today() - datetime.timedelta(days=120)).strftime("%Y-%m")
if not any(x[0] >= cutoff and x[1] == "EU27_2020" for x in rows):
    raise SystemExit(f"build: no EU-27 data since {cutoff}")


def write(path, out):
    with open(ROOT / "data" / path, "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["date", "area_code", "area", "rate", "rate_under_25", "rate_flag", "rate_under_25_flag"])
        w.writerows(out)
    print(f"data/{path}: {len(out)} rows")


write("unemployment.csv", rows)
write("eu-selected.csv", [x for x in rows if x[1] in ("EU27_2020", "ES", "EL", "FI", "DE") and x[0] >= "2000"])
