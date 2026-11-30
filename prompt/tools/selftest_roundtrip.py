#!/usr/bin/env python3
"""Round trip for the self-test: tested update set XML -> record list -> to_update_set.py -> compare.

Usage: python3 -I prompt/tools/selftest_roundtrip.py <tested.xml> <workdir>
The new file must equal the tested file once these ids are masked (the ids the tool is told to make new):
the sys_id of the sys_remote_update_set and of each sys_update_xml row, remote_sys_id, update_guid,
update_guid_history and sys_recorded_at. Payloads, payload_hash, field order and escaping must be equal.
Exit 0 when equal, 1 when not (prints the first differences).
"""
import difflib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import uiblib as U
import to_update_set as T


def norm(s):
    s = re.sub(r"<sys_id>[0-9a-f]{32}</sys_id>\n<sys_mod_count>", "<sys_id>X</sys_id>\n<sys_mod_count>", s)
    for tag in ("remote_sys_id", "update_guid", "update_guid_history", "sys_recorded_at"):
        s = re.sub(rf"<{tag}>[^<]*</{tag}>", f"<{tag}>X</{tag}>", s)
    return re.sub(r'(<remote_update_set display_value="[^"]*">)[0-9a-f]{32}', r"\1X", s)


def main():
    src, work = sys.argv[1], sys.argv[2]
    us = U.read_update_set(src)
    s = us["sets"][0]
    scope = dict(id=s.get("application") or "global", name=s.get("application_name") or "Global",
                 scope=s.get("application_scope") or "global", version=s.get("application_version") or "")
    recs = U.update_set_to_records(src)
    stamp = re.search(r'unload_date="([^"]+)"', open(src, encoding="utf-8").read()).group(1)
    w, xml, problems = T.build(recs, s["name"], scope, stamp=stamp)
    os.makedirs(work, exist_ok=True)
    out = os.path.join(work, os.path.basename(src))
    open(out, "w", encoding="utf-8").write(xml)
    a, b = norm(open(src, encoding="utf-8").read()), norm(xml)
    if a == b:
        print(f"ROUNDTRIP OK {src}: {len(recs)} rows, equal after masking ids -> {out}")
        sys.exit(0)
    print(f"ROUNDTRIP DIFF {src}")
    for line in list(difflib.unified_diff(a.splitlines(), b.splitlines(), lineterm="", n=0))[:12]:
        print("  " + line[:400])
    sys.exit(1)


if __name__ == "__main__":
    main()
