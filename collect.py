import json
import os
import requests

# City of Boulder Building Permits ArcGIS REST FeatureServer / MapServer endpoint
# Verify exact layer ID on Boulder Open Data (open-data.bouldercolorado.gov) if needed
URL = "https://gis.bouldercolorado.gov/arcgis/rest/services/plan/BuildingPermits/MapServer/0/query"

def fetch_permits():
    all_features = []
    offset = 0
    batch_size = 1000

    while True:
        params = {
            "where": "1=1",  # Pull all records first, then filter cleanly in clean.py
            "outFields": "*",
            "f": "json",
            "resultOffset": offset,
            "resultRecordCount": batch_size,
        }
        resp = requests.get(URL, params=params, timeout=30)
        resp.raise_for_status()
        data = resp.json()

        features = data.get("features", [])
        if not features:
            break

        all_features.extend(features)
        if not data.get("exceededTransferLimit", False):
            break
        offset += batch_size

    os.makedirs("data", exist_ok=True)
    with open("data/raw_permits.json", "w", encoding="utf-8") as f:
        json.dump(all_features, f, indent=2)

    print(f"Saved {len(all_features)} raw permit records to data/raw_permits.json")

if __name__ == "__main__":
    fetch_permits()
