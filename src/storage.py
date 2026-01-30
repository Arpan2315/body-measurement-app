import csv
import json
from datetime import datetime
from pathlib import Path

def save_results(data, folder="output"):
    Path(folder).mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    # JSON
    json_path = f"{folder}/measurement_{timestamp}.json"
    with open(json_path, "w") as f:
        json.dump(data, f, indent=4)

    # CSV
    csv_path = f"{folder}/measurement_{timestamp}.csv"
    with open(csv_path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Measurement", "Value (cm)"])
        for k, v in data.items():
            writer.writerow([k, round(v, 2)])

    return json_path, csv_path
