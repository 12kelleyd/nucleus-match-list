#!/usr/bin/env python3
"""Check matches.json the way the Nucleus app reads it. Run from the repo folder: python3 validate.py"""
import json, re, sys

DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
bad = []
try:
    data = json.load(open("matches.json", encoding="utf-8"))
except Exception as e:
    sys.exit(f"matches.json is not valid JSON: {e}")
rows = data.get("matches")
if not isinstance(rows, list) or not rows:
    sys.exit("matches.json needs a non-empty 'matches' list")
seen = set()
for i, m in enumerate(rows, 1):
    n = str(m.get("name", "")).strip()
    where = f"row {i} ({n or 'no name'})"
    if not n: bad.append(f"{where}: name is required")
    if n.lower() in seen: bad.append(f"{where}: name is repeated")
    seen.add(n.lower())
    s, e = m.get("start", ""), m.get("end", "")
    for label, v in (("start", s), ("end", e)):
        if v and not DATE.match(v): bad.append(f"{where}: {label} must be yyyy-mm-dd")
    if s and e and DATE.match(s) and DATE.match(e) and e < s: bad.append(f"{where}: end is before start")
    if not s and not m.get("hint") and not m.get("note"):
        bad.append(f"{where}: no dates, so add a hint (last year's line) and note 'Dates unconfirmed'")
    u = m.get("url", "")
    if u and not re.match(r"^https?://", u): bad.append(f"{where}: url must start with http:// or https://")
    if m.get("sport", "USPSA") not in ("USPSA", "PCSL"): bad.append(f"{where}: sport must be USPSA or PCSL")
if bad:
    print("\n".join(bad)); sys.exit(1)
print(f"OK: {len(rows)} matches")
