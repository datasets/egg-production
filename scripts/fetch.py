"""Download two FAOSTAT bulk files and keep the rows this dataset uses.
    python3 scripts/fetch.py        (standard library only)

Crops and livestock products is about 34 MB zipped and 545 MB of CSV; annual population (the UN's World Population
Prospects, as FAO republishes it) is 1.6 MB. Only the rows used are kept, unchanged, in archive/faostat-extract.csv
and archive/faostat-population.csv. archive/sources.json records each download's address, size, checksum and date.
"""
import csv, datetime, hashlib, io, json, pathlib, tempfile, time, urllib.request, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
BULK = "https://bulks-faostat.fao.org/production/"
KEEP = json.loads((ROOT / "scripts" / "items.json").read_text())["keep"]  # [[item code, element code], ...]
keep = {tuple(k) for k in KEEP}
TODAY = datetime.date.today()


def fetch(url, out, wanted, codes):
    """Save the rows of the zipped CSV at url for which wanted(item code, element code, year) is true."""
    with tempfile.TemporaryDirectory() as d:
        tmp = pathlib.Path(d) / "faostat.zip"
        for attempt in range(1, 6):
            try:
                with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=300) as r, open(tmp, "wb") as f:
                    while chunk := r.read(1 << 20):
                        f.write(chunk)
                with zipfile.ZipFile(tmp):  # a cut-off download is not a zip: try again
                    break
            except Exception as e:  # noqa: BLE001 - retry network errors, then fail loudly
                if attempt == 5:
                    raise SystemExit(f"fetch: {url}: {e}")
                time.sleep(10 * attempt)
        with zipfile.ZipFile(tmp) as z:
            names = [n for n in z.namelist() if n.endswith("(Normalized).csv")]
            if len(names) != 1:
                raise SystemExit(f"fetch: expected one data file in the zip, found {names}")
            info = z.getinfo(names[0])
            reader = csv.reader(io.TextIOWrapper(z.open(names[0]), encoding="utf-8", newline=""))
            head = next(reader)
            i, e, y = head.index("Item Code"), head.index("Element Code"), head.index("Year")
            rows = [row for row in reader if wanted(row[i], row[e], int(row[y]))]
        if not rows:
            raise SystemExit(f"fetch: no rows kept from {url}")
        with open(ROOT / "archive" / out, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(head)
            w.writerows(rows)
        print(f"{out}: kept {len(rows)} rows from a file dated {'%04d-%02d-%02d' % info.date_time[:3]}")
        return {"name": out, "url": url, "zipBytes": tmp.stat().st_size, "zipSha256": hashlib.sha256(tmp.read_bytes()).hexdigest(),
                "fileDate": "%04d-%02d-%02d" % info.date_time[:3], "rowsKept": len(rows), "itemElementCodes": codes}


files = [
    fetch(BULK + "Production_Crops_Livestock_E_All_Data_(Normalized).zip", "faostat-extract.csv", lambda i, e, y: (i, e) in keep, KEEP),
    # total population, both sexes; the file runs to 2100, so projections beyond this year are left out
    fetch(BULK + "Population_E_All_Data_(Normalized).zip", "faostat-population.csv", lambda i, e, y: (i, e) == ("3010", "511") and 1961 <= y <= TODAY.year, [["3010", "511"]]),
]
(ROOT / "archive" / "sources.json").write_text(json.dumps({"retrieved": TODAY.isoformat(), "userAgent": UA, "files": files}, indent=1) + "\n")
