#!/usr/bin/env python3
"""
CSV Data Analyzer — Mini Project 1
Reads a CSV file and prints statistical summaries for each column.
"""

import csv
import sys
import json
import argparse
from pathlib import Path


# ──────────────────────────────────────────────────────────────
# FUNCTION 1: Read the CSV file
# ──────────────────────────────────────────────────────────────

def read_csv(filename):
    """Read a CSV file and return a list of dictionaries (one per row)."""

    path = Path(filename)

    # Raise FileNotFoundError if the file does not exist
    if not path.exists():
        raise FileNotFoundError(f"File '{filename}' not found.")

    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    # Raise ValueError if the file is empty (no data rows)
    if not rows:
        raise ValueError("The file is empty or contains only headers.")

    return rows


# ──────────────────────────────────────────────────────────────
# FUNCTION 2: Detect numeric columns
# ──────────────────────────────────────────────────────────────

def detect_numeric(data):
    """Return a list of column names where all values are numbers."""

    if not data:
        return []

    columns = data[0].keys()   # get all column names from the first row
    numeric_columns = []

    for col in columns:
        is_numeric = True

        # Try converting every value in this column to float
        for row in data:
            try:
                float(row[col])
            except (ValueError, TypeError):
                is_numeric = False
                break  # no need to check the rest — already failed

        # If ALL values converted successfully → numeric column
        if is_numeric:
            numeric_columns.append(col)

    return numeric_columns


# ──────────────────────────────────────────────────────────────
# FUNCTION 3: Calculate stats for one column
# ──────────────────────────────────────────────────────────────

def calculate_stats(values):
    """Return a dict with count, sum, mean, min, max."""

    # Convert all values to float for calculation
    numbers = [float(v) for v in values]

    count   = len(numbers)
    total   = sum(numbers)
    mean    = total / count
    minimum = min(numbers)
    maximum = max(numbers)

    return {
        "count": count,
        "sum":   total,
        "mean":  mean,
        "min":   minimum,
        "max":   maximum,
    }


# ──────────────────────────────────────────────────────────────
# FUNCTION 4: Print the formatted report
# ──────────────────────────────────────────────────────────────

def format_report(data, filename):
    """Print the formatted analysis report."""

    all_columns  = list(data[0].keys())
    numeric_cols = detect_numeric(data)
    total_rows   = len(data)
    total_cols   = len(all_columns)

    LINE = "=" * 60
    DASH = "-" * 60

    # ── Header ──
    print(LINE)
    print("CSV ANALYSIS REPORT")
    print(LINE)
    print(f"File:          {filename}")
    print(f"Total rows:    {total_rows}")
    print(f"Total columns: {total_cols}")

    # ── Numeric columns ──
    print()
    print("NUMERIC COLUMNS:")
    print(DASH)

    if not numeric_cols:
        print("  (no numeric columns found)")
    else:
        for col in numeric_cols:
            values = [row[col] for row in data]
            stats  = calculate_stats(values)

            print(f"Column: {col}")
            print(f"  Count : {stats['count']}")
            print(f"  Sum   : {stats['sum']:.2f}")
            print(f"  Mean  : {stats['mean']:.2f}")
            print(f"  Min   : {stats['min']:.2f}")
            print(f"  Max   : {stats['max']:.2f}")
            print()

    # ── Non-numeric columns ──
    print("NON-NUMERIC COLUMNS:")
    print(DASH)

    non_numeric_cols = [c for c in all_columns if c not in numeric_cols]

    if not non_numeric_cols:
        print("  (no non-numeric columns found)")
    else:
        for col in non_numeric_cols:
            values       = [row[col] for row in data]
            count        = len(values)
            unique_count = len(set(values))
            print(f"Column: {col} → {count} values, {unique_count} unique")

    print(LINE)


# ──────────────────────────────────────────────────────────────
# BONUS: Save results as JSON
# ──────────────────────────────────────────────────────────────

def save_json(data, filename, output_path):
    """Build a results dict and save it as a JSON file."""

    all_columns  = list(data[0].keys())
    numeric_cols = detect_numeric(data)

    results = {
        "file":                filename,
        "total_rows":          len(data),
        "total_columns":       len(all_columns),
        "numeric_columns":     {},
        "non_numeric_columns": {},
    }

    for col in numeric_cols:
        values = [row[col] for row in data]
        stats  = calculate_stats(values)
        results["numeric_columns"][col] = {
            "count": stats["count"],
            "sum":   round(stats["sum"],  2),
            "mean":  round(stats["mean"], 2),
            "min":   stats["min"],
            "max":   stats["max"],
        }

    for col in all_columns:
        if col not in numeric_cols:
            values = [row[col] for row in data]
            results["non_numeric_columns"][col] = {
                "count":        len(values),
                "unique_count": len(set(values)),
            }

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)

    print(f"\nResults saved to: {output_path}")


# ──────────────────────────────────────────────────────────────
# MAIN
# ──────────────────────────────────────────────────────────────

def main():
    # ── Parse arguments ──
    parser = argparse.ArgumentParser(
        description="Analyze a CSV file and print column statistics."
    )
    parser.add_argument(
        "filename",
        nargs="?",
        help="Path to the CSV file"
    )
    parser.add_argument(
        "--output",
        metavar="FILE.json",
        help="(Bonus) Save results to a JSON file"
    )
    args = parser.parse_args()

    # ── Get filename from argument or prompt ──
    if args.filename:
        filename = args.filename
    else:
        filename = input("Enter CSV filename: ").strip()

    # ── Run analysis ──
    try:
        data = read_csv(filename)
        format_report(data, filename)

        if args.output:
            save_json(data, filename, args.output)

    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
        sys.exit(1)
    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
