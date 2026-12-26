"""Download official priority sources for this pilot. Run with internet access.
Usage: python download_priority_sources.py /path/to/NYC311_Pilot_Sample_10000.csv
Optional: --road-context downloads the entire Street Centerline CSV (may be large).
No source is joined or treated as priority automatically.
"""
import argparse
from pathlib import Path
import pandas as pd
import requests
import io
import time

BASE = "https://data.cityofnewyork.us/resource/"
DOB_PDF = 'https://data.cityofnewyork.us/api/views/eabe-havv/files/dc709ed2-7af1-429c-92c9-71ec3a4c23fa?download=true&filename=DOBComplaints_complaint_category_list.pdf'
HPD_MMR = 'https://www.nyc.gov/assets/operations/downloads/pdf/mmr2026/hpd.pdf'

def get(url, **kwargs):
    for attempt in range(3):
        try:
            response = requests.get(url, timeout=(20, 120), **kwargs)
            response.raise_for_status()
            return response
        except requests.RequestException:
            if attempt == 2:
                raise
            time.sleep(2 ** attempt)

def csv_query(dataset, params):
    return pd.read_csv(io.BytesIO(get(BASE + dataset + ".csv", params=params).content),
                       dtype=str, keep_default_na=False)

def download_file(url, dest):
    with get(url, stream=True) as response, dest.open("wb") as f:
        for block in response.iter_content(1024 * 1024):
            f.write(block)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("pilot")
    parser.add_argument("--output", default=None)
    parser.add_argument("--road-context", action="store_true")
    args = parser.parse_args()
    pilot = pd.read_csv(args.pilot, dtype={"unique_key": str})
    output = Path(args.output) if args.output else Path(args.pilot).parent / "Request Priority Research" / "official_sources"
    output.mkdir(parents=True, exist_ok=True)
    manifest = []
    def run(name, action):
        try:
            n = action()
            manifest.append({"source": name, "status": "downloaded", "rows": n})
        except Exception as e:
            manifest.append({"source": name, "status": f"failed: {e}", "rows": None})
    def sla():
        data = csv_query("cs9t-e3x8", {"$limit": 50000})
        required = {"agency", "problem", "problem_details", "additional_details", "sla_days"}
        if not required.issubset(data.columns):
            raise ValueError(f"Unexpected SLA columns: {list(data.columns)}")
        if len(data) == 50000:
            raise ValueError("SLA result may be truncated")
        data.to_csv(output / "NYC311_Service_Level_Agreements.csv", index=False)
        return len(data)
    def hpd():
        ids = pilot.loc[pilot.agency.eq("HPD"), "unique_key"].dropna().astype(str).unique()
        chunks = []
        for start in range(0, len(ids), 75):
            batch = ids[start:start+75]
            quoted = ",".join("'" + i.replace("'", "''") + "'" for i in batch)
            # Unique Key is an official HPD field. Keep all problem rows, not just one per request.
            # Only retrieve priority-relevant fields; omit post-request status and outcome.
            offset = 0
            while True:
                part = csv_query("ygpa-z7cr", {"$select":"unique_key,problem_id,complaint_id,received_date,type,major_category,minor_category,problem_code",
                             "$where": f"unique_key in ({quoted})",
                             "$order":"problem_id", "$limit":5000, "$offset":offset})
                chunks.append(part)
                if len(part) < 5000:
                    break
                offset += len(part)
        result = pd.concat(chunks, ignore_index=True)
        result.to_csv(output / "HPD_Pilot_Problem_Types.csv", index=False)
        return len(result)
    run("Citywide SLA", sla)
    run("HPD problem types by pilot key", hpd)
    run("DOB category list PDF", lambda: download_file(DOB_PDF, output / "DOB_Complaint_Category_Priority.pdf"))
    run("HPD FY2026 MMR PDF", lambda: download_file(HPD_MMR, output / "HPD_FY2026_MMR.pdf"))
    if args.road_context:
        run("Street Centerline", lambda: download_file("https://data.cityofnewyork.us/api/views/inkn-q76z/rows.csv?accessType=DOWNLOAD", output / "NYC_Street_Centerline.csv"))
    pd.DataFrame(manifest).to_csv(output / "Download_Manifest.csv", index=False)
    print(pd.DataFrame(manifest).to_string(index=False))
if __name__ == "__main__":
    main()
