#!/usr/bin/env python3
"""Make the v1.1 self-test inputs in a work folder from the blind test outputs of tests/prompt-v1 (no instance).

  python3 -I prompt/tools/selftest_v11.py <work dir>

Writes:
  t3_fixed.json   T3/A record list with `repeatWith` moved to the repeater node (the hand fix that worked on the
                  test instance, tests/prompt-v1/T3/A/result.md)
  t6_fixed.json   T6/A record list with "version": "3.1.0" in each Container `overrides.layout` (the hand fix that
                  worked, tests/prompt-v1/T6/A/result.md)
  t7_standin.json T7/A record list with the record page replaced by a stand-in row (for splice_record_page.py)
  t8_assign.json  the T8/C assignment row without `client_action` (for the to_fluent.py check)
"""
import json, os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
T = os.path.join(ROOT, "tests", "prompt-v1")
out = sys.argv[1]
os.makedirs(out, exist_ok=True)
L = lambda v: json.loads(v) if isinstance(v, str) else v


def walk(nodes, fn):
    for n in nodes or []:
        fn(n)
        ov = n.get("overrides") or {}
        if isinstance(ov, dict):
            walk(ov.get("composition"), fn)


def fix(path, fn, name):
    rows = json.load(open(os.path.join(T, path)))
    for r in rows:
        if r["table"] == "sys_ux_macroponent" and "composition" in r["fields"]:
            c = L(r["fields"]["composition"])
            walk(c, fn)
            r["fields"]["composition"] = c
    json.dump(rows, open(os.path.join(out, name), "w"), indent=1)


def move_repeat(n):
    pv = n.get("propertyValues") or {}
    if (n.get("definition") or {}).get("type") == "REPEATER" and "repeatWith" in pv:
        n["repeatWith"] = pv.pop("repeatWith")


def add_version(n):
    ov = n.get("overrides") or {}
    if isinstance(ov, dict) and isinstance(ov.get("layout"), dict) and ov["layout"] and "version" not in ov["layout"]:
        ov["layout"]["version"] = "3.1.0"


fix("T3/A/records.json", move_repeat, "t3_fixed.json")
fix("T6/A/records.json", add_version, "t6_fixed.json")
rows = json.load(open(os.path.join(T, "T7/A/records.json")))
for r in rows:
    if r["table"] == "sys_ux_macroponent":
        r["fields"] = {"name": r["fields"]["name"]}
        r["copy_from_export"] = True
json.dump(rows, open(os.path.join(out, "t7_standin.json"), "w"), indent=1)
rows = [r for r in json.load(open(os.path.join(T, "T8/C/records.json"))) if r["table"] == "sys_declarative_action_assignment"]
for r in rows:
    r["fields"].pop("client_action", None)
json.dump(rows, open(os.path.join(out, "t8_assign.json"), "w"), indent=1)
print("v1.1 inputs written to", out)
