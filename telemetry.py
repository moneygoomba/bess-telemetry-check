"""Flag missing heartbeat coverage and active PCS alarms in a synthetic CSV."""
import argparse
import csv
import math
from collections import defaultdict


def check(rows, gap_seconds=30.0):
    streams = defaultdict(dict)
    for row in rows:
        unit = row["asset"].strip()
        time = float(row["seconds"])
        alarm = row["alarm"].strip()
        if not unit or not math.isfinite(time) or time < 0:
            raise ValueError("Expected a nonempty asset and finite nonnegative time.")
        if time in streams[unit]:
            raise ValueError(f"Duplicate sample: {unit} at {time:g}s")
        streams[unit][time] = alarm
    findings = []
    for unit, samples in sorted(streams.items()):
        previous = None
        for time, alarm in sorted(samples.items()):
            if previous is not None and time - previous > gap_seconds:
                findings.append(f"{unit}: heartbeat gap {previous:g}s to {time:g}s")
            if alarm:
                findings.append(f"{unit}: alarm {alarm} at {time:g}s")
            previous = time
    return findings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path")
    parser.add_argument("--gap-seconds", type=float, default=30.0)
    args = parser.parse_args()
    if not math.isfinite(args.gap_seconds) or args.gap_seconds <= 0:
        parser.error("--gap-seconds must be positive and finite")
    try:
        with open(args.csv_path, encoding="utf-8-sig", newline="") as file:
            rows = csv.DictReader(file)
            if not {"asset", "seconds", "alarm"} <= set(rows.fieldnames or ()):
                raise ValueError("Required headers: asset, seconds, alarm")
            findings = check(rows, args.gap_seconds)
    except (OSError, ValueError, AttributeError, TypeError) as error:
        parser.error(str(error))
    print("\n".join(findings) if findings else "No findings.")


if __name__ == "__main__":
    main()
