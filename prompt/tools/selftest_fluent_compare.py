#!/usr/bin/env python3
"""Self-test helper: compare the rows that node evaluated from a generated .now.ts with the record list.
Usage: python3 -I selftest_fluent_compare.py <records.json> <evaluated.json>"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import uiblib as U
import to_fluent as F
recs = U.load_records(sys.argv[1])
rows = {r["$id"]: r for r in json.load(open(sys.argv[2]))}
bad = 0
for r in recs:
    e = rows.get(r["sys_id"])
    if e is None:
        if r["table"] == "sys_security_acl_role":
            continue
        print("MISSING", r["table"], r["sys_id"]); bad += 1; continue
    if e["kind"] == "Acl":
        continue
    for k, v in r["fields"].items():
        if k in F.SKIP or U.field_text(v) == "":
            continue
        got = e["data"].get(k)
        want = U.field_text(v)
        if isinstance(got, bool):
            got = "true" if got else "false"
        if isinstance(got, (int, float)):
            got = str(got)
        if got != want:
            print("DIFF", r["table"], r["sys_id"], k, repr(want[:80]), repr(str(got)[:80])); bad += 1
print("FLUENT TEXT", "OK" if not bad else f"{bad} difference(s)", f"({len(recs)} records)")
sys.exit(1 if bad else 0)
