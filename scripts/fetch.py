"""Download Eurostat's monthly unemployment rates (une_rt_m) into archive/.
    python3 scripts/fetch.py        (standard library only)

One filtered SDMX-CSV query: seasonally adjusted unemployment rate (% of the labour force), both
sexes, all ages (15-74) and under 25, every country Eurostat publishes, from 1983. Writes
archive/une_rt_m.csv (as downloaded) and archive/sources.json (URL, bytes, sha256, date). Requests
carry an identified User-Agent with a project contact; no personal details.
"""
import datetime, hashlib, json, pathlib, time, urllib.request

ARCHIVE = pathlib.Path(__file__).resolve().parent.parent / "archive"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
URL = ("https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/une_rt_m/"
       "M.SA.TOTAL+Y_LT25.PC_ACT.T./?format=SDMX-CSV&compressed=false")

for attempt in range(1, 6):
    try:
        with urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": UA}), timeout=300) as r:
            body = r.read()
        break
    except Exception as e:  # noqa: BLE001 - retry network errors, then fail loudly
        if attempt == 5:
            raise SystemExit(f"fetch: {URL}: {e}")
        time.sleep(10 * attempt)
(ARCHIVE / "une_rt_m.csv").write_bytes(body)
print(f"{URL}: {len(body)} bytes")
meta = {"retrieved": datetime.date.today().isoformat(), "userAgent": UA, "dataset": "une_rt_m",
        "files": [{"name": "une_rt_m.csv", "url": URL, "bytes": len(body), "sha256": hashlib.sha256(body).hexdigest()}]}
(ARCHIVE / "sources.json").write_text(json.dumps(meta, indent=2) + "\n")
