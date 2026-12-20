#!/usr/bin/env python3
"""Rank noisy systemd services from journalctl JSON logs"""
import json
import sys
from collections import Counter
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
    print(count,name)
