import csv
from pathlib import Path


def extract(csv_path):
    with csv_path.open(encoding="utf-8", newline="") as csv_file:
        return list(csv.DictReader(csv_file, delimiter=";"))


def alcohol_group(alcohol):
    if alcohol < 10:
        return "under 10%"
    if alcohol < 12:
        return "10% to under 12%"
    return "12% and above"

def transform(rows, wine_type):
    counts = {
        "under 10%": {"total": 0, "high_scores": 0},
        "10% to under 12%": {"total": 0, "high_scores": 0},
        "12% and above": {"total": 0, "high_scores": 0},
    }

    for row in rows:
        alcohol = float(row["alcohol"])
        quality = int(row["quality"])
        group = alcohol_group(alcohol)

        counts[group]["total"] += 1
        if quality >= 7:
            counts[group]["high_scores"] += 1

    summary = []
    for group, group_counts in counts.items():
        total = group_counts["total"]
        high_scores = group_counts["high_scores"]
        percent = round(high_scores / total * 100, 1) if total else ""

        summary.append({
            "wine_type": wine_type,
            "alcohol_group": group,
            "total_samples": total,
            "scored_7_or_higher": high_scores,
            "percent_scoring_7_or_higher": percent,
        })

    return summary

def load(summary, output_path):
    output_path.parent.mkdir(parents=True, exist_ok=True)

    columns = [
        "wine_type",
        "alcohol_group",
        "total_samples",
        "scored_7_or_higher",
        "percent_scoring_7_or_higher",
    ]

    with output_path.open("w", encoding="utf-8", newline="") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=columns)
        writer.writeheader()
        writer.writerows(summary)

if __name__ == "__main__":
    project_folder = Path(__file__).resolve().parent
    data_folder = project_folder / "Data"

    red_rows = extract(data_folder / "winequality-red.csv")
    white_rows = extract(data_folder / "winequality-white.csv")

    print("Red wine samples:", len(red_rows))
    print("White wine samples:", len(white_rows))

    red_summary = transform(red_rows, "red")
    white_summary = transform(white_rows, "white")

    output_path = project_folder / "output" / "wine_quality_by_alcohol.csv"
    load(red_summary + white_summary, output_path)
    print("Saved summary to", output_path)