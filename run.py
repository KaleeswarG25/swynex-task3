#!/usr/bin/env python3
"""Container entrypoint: validate practice data and write output."""
import csv, json, os, sys

VALID_STAGE = {"received","processing","shipped","complete"}
VALID_STATUS = {"open","pending","closed"}

def load(path):
    if path.lower().endswith(".json"):
        with open(path, encoding="utf-8-sig") as fh:
            return json.load(fh)
    with open(path, encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))

def validate(records):
    flags = []
    for r in records:
        f = []
        if not r.get("run_id"):                       f.append("missing_run_id")
        if r.get("stage") not in VALID_STAGE:         f.append("unknown_stage")
        if r.get("status") not in VALID_STATUS:       f.append("unknown_status")
        if r.get("status") in (None,""):              f.append("missing_status")
        try:
            d = int(r.get("duration_seconds"))
            if d < 0:                                 f.append("negative_duration")
        except Exception:
            f.append("invalid_duration")
        r["validation_flags"] = f
        if f: flags.append((r.get("run_id"), f))
    return records, flags

def main():
    in_path  = os.environ.get("INPUT_FILE", "mock-input.json")
    out_path = os.environ.get("OUTPUT_FILE", "/tmp/working-data.json")
    if not os.path.exists(in_path):
        print(f"ERROR: input not found: {in_path}", file=sys.stderr)
        sys.exit(1)
    try:
        records = load(in_path)
    except Exception as e:
        print(f"ERROR: cannot read input: {e}", file=sys.stderr)
        sys.exit(1)
    if not records:
        print("ERROR: input empty (0 records)", file=sys.stderr)
        sys.exit(1)
    records, flags = validate(records)
    with open(out_path, "w", encoding="utf-8") as fh:
        json.dump(records, fh, indent=2)
    print(f"OK: {len(records)} records validated, {len(flags)} flagged -> {out_path}")
    sys.exit(0 if not flags else 2)

if __name__ == "__main__":
    main()