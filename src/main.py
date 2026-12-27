import csv
from pathlib import Path
from stats_engine import analyze_numbers, compute_correlation, generate_ai_insights

SAMPLE_CSV = Path("data/sample_scores.csv")

def create_sample_csv() -> None:
    """Create a starter dataset if it does not already exist."""
    SAMPLE_CSV.parent.mkdir(parents=True, exist_ok=True)
    if SAMPLE_CSV.exists():
        return
    rows = [
        ("study_hours", "exam_score"),
        (1, 42),
        (2, 50),
        (3, 58),
        (4, 65),
        (5, 72),
        (6, 78),
        (7, 85),
        (8, 91),
        (9, 95),
        (2, 15),
    ]
    with SAMPLE_CSV.open("w", newline="", encoding="utf-8") as file:
        csv.writer(file).writerows(rows)

def print_report(stats: dict, insights: list[str]) -> None:
    print("\n--- Statistical Summary ---")
    print(f"Count       : {stats['count']}")
    print(f"Mean        : {stats['mean']:.2f}")
    print(f"Median      : {stats['median']:.2f}")
    print(f"Mode        : {stats['mode']:.2f}")
    print(f"Variance    : {stats['variance']:.2f}")
    print(f"Std Dev     : {stats['std_dev']:.2f}")
    print(f"Min / Max   : {stats['min']:.2f} / {stats['max']:.2f}")
    print(f"25th / 75th : {stats['q25']:.2f} / {stats['q75']:.2f}")
    print(f"Outliers    : {stats['outliers'] if stats['outliers'] else 'None'}")
    print("\n--- AI Insights ---")
    for line in insights:
        print(f"- {line}")

def run_manual_mode() -> None:
    raw = input("Enter numbers separated by commas (e.g. 12, 15, 18, 90): ").strip()
    try:
        values = [float(item.strip()) for item in raw.split(",") if item.strip()]
        stats = analyze_numbers(values)
        print_report(stats, generate_ai_insights(stats))
    except ValueError as err:
        print(f"Input error: {err}")

def run_csv_mode() -> None:
    path_text = input(f"CSV path [Press Enter for {SAMPLE_CSV}]: ").strip()
    csv_path = Path(path_text) if path_text else SAMPLE_CSV
    if not csv_path.exists():
        print(f"File not found: {csv_path}")
        return

    with csv_path.open("r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        headers = reader.fieldnames or []
        if not headers:
            print("CSV has no header row.")
            return
        print(f"Available columns: {', '.join(headers)}")
        target = input(f"Column to analyze [Default: {headers[-1]}]: ").strip() or headers[-1]
        if target not in headers:
            print("Column name not found.")
            return

        rows = list(reader)

    try:
        target_vals = [float(r[target]) for r in rows if r[target] != ""]
        corr = None
        if len(headers) >= 2:
            other = headers[0] if target != headers[0] else headers[1]
            x_vals = [float(r[other]) for r in rows if r[other] != "" and r[target] != ""]
            y_vals = [float(r[target]) for r in rows if r[other] != "" and r[target] != ""]
            corr = compute_correlation(x_vals, y_vals)
        stats = analyze_numbers(target_vals)
        print_report(stats, generate_ai_insights(stats, corr=corr))
    except ValueError as err:
        print(f"Could not parse numeric values: {err}")

def main() -> None:
    create_sample_csv()
    while True:
        print("\n=== NumPy Statistics AI Project ===")
        print("1. Enter numbers manually")
        print("2. Analyze a CSV file")
        print("3. Exit")
        choice = input("Choose an option (1-3): ").strip()
        if choice == "1":
            run_manual_mode()
        elif choice == "2":
            run_csv_mode()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()
