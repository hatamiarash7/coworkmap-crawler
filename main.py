import csv

import requests

# URL of the GeoJSON file
url = "https://geeleemcontent.ir/bluewhite/mapdata/mapdata/saved/mapdata-cowork.geojson"  # noqa: E501

# Download GeoJSON
response = requests.get(url)
response.raise_for_status()
geojson_data = response.json()

# Extract features
features = geojson_data.get("features", [])

# Extract rows
rows = []
for feature in features:
    props = feature.get("properties", {})
    rows.append(
        {
            "province": props.get("province", ""),
            "name": props.get("name", ""),
            "phone": props.get("phone", ""),
            "website": props.get("website", ""),
            "address": props.get("address", ""),
        }
    )

# Sort by province, then name
rows.sort(key=lambda x: (x["province"], x["name"]))

# Write CSV
csv_filename = "coworkmap.csv"
fieldnames = ["province", "name", "phone", "website", "address"]

with open(csv_filename, mode="w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)

print(f"CSV file '{csv_filename}' created successfully.")
