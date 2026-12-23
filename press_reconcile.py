"""Reconcile one campaign's recipient records offline."""
import argparse
import csv
import json
import re
from pathlib import Path

STATES = {'pending': 0, 'sent': 1, 'bounced': 2, 'unsubscribed': 3}


def reconcile(paths):
    records = {}
    invalid = []
    for path in paths:
        with open(path, encoding='utf-8-sig', newline='') as stream:
            reader = csv.DictReader(stream, strict=True)
            fields = reader.fieldnames or []
            if not {'email', 'status'} <= set(fields) or len(fields) != len(set(fields)):
                raise ValueError(f'{path}: expected unique headers including email,status')
            for row in reader:
                email = (row['email'] or '').strip().lower()
                state = (row['status'] or '').strip().lower()
                if not re.fullmatch(r"[a-z0-9_+.%'-]+@[a-z0-9.-]+[.][a-z]{2,}", email):
                    invalid.append(dict(file=Path(path).name, line=reader.line_num))
                    continue
                if state not in STATES or None in row:
                    raise ValueError(f'{path}:{reader.line_num}: unknown status or extra fields')
                records.setdefault(email, []).append(state)
    entries = [dict(email=email, status=max(states, key=STATES.get), rows=len(states))
               for email, states in sorted(records.items())]
    counts = {s: sum(r['status'] == s for r in entries) for s in STATES}
    return dict(counts=counts, invalid=invalid, records=entries)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('files', nargs='+')
    args = parser.parse_args()
    try:
        result = reconcile(args.files)
    except (ValueError, OSError, csv.Error) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2))
    return int(bool(result['invalid']))


if __name__ == '__main__':
    raise SystemExit(main())
