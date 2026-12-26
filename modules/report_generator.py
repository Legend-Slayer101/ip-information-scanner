import csv
import json
from datetime import datetime
from pathlib import Path

REPORT_DIR = Path(__file__).resolve().parent.parent / "reports"

def save_report(report_data, output_format="txt"):
    fmt = output_format.lower()
    if fmt not in {"txt", "csv", "json"}:
        raise ValueError("Format must be txt, csv or json.")
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    name = report_data.get("report_type", "report").lower().replace(" ", "_")
    path = REPORT_DIR / f"{name}_{stamp}.{fmt}"
    rows = report_data.get("results", [])
    if fmt == "json":
        with path.open("w", encoding="utf-8") as f:
            json.dump(report_data, f, indent=4, default=str)
    elif fmt == "csv":
        columns = sorted({key for row in rows for key in row})
        with path.open("w", newline="", encoding="utf-8") as f:
            if columns:
                writer = csv.DictWriter(f, fieldnames=columns)
                writer.writeheader()
                writer.writerows(rows)
    else:
        with path.open("w", encoding="utf-8") as f:
            f.write(f"{report_data.get('report_type', 'Scan')} report\n")
            f.write(f"Generated: {datetime.now().isoformat(timespec='seconds')}\n")
            f.write("=" * 55 + "\n")
            for number, row in enumerate(rows, 1):
                f.write(f"\nResult {number}\n")
                for key, value in row.items():
                    f.write(f"{key.replace('_', ' ').title()}: {value}\n")
    return str(path)
