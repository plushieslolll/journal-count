#!/usr/bin/env python3
"""Rank noisy systemd services from journalctl JSON logs"""
import json
import sys
from collections import Counter

if sys.argv[1:] in (["-h"], ["--help"]):
    print("Usage: python3 journal-count.py < records.jsonl")
    print(__doc__)
    print('Pipe journalctl -b -o json to count records for the current boot. Messages are never printed.')
    print('Example: python3 journal-count.py < example.txt')
    sys.exit(0)

counts = Counter()
for n,line in enumerate(sys.stdin,1):
    try:
        row = json.loads(line)
        name = (row.get('_SYSTEMD_USER_UNIT') or row.get('_SYSTEMD_UNIT')
                or row.get('SYSLOG_IDENTIFIER') or '(unknown)')
        counts[str(name)] += 1
    except (ValueError, AttributeError):
        sys.exit(f'Invalid journal record on line {n}')
for name,count in counts.most_common():
    # Escape the backslash first to distinguish a literal backslash-n.
    label = (name.replace('\\', '\\\\').replace('\n', '\\n')
             .replace('\r', '\\r').replace('\t', '\\t'))
    print(count, label)
