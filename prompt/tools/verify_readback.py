#!/usr/bin/env python3
"""verify_readback.py: after a commit (path A) or an install (path C), compare the rows read back from the instance
with the JSON record list that was applied (ledger CHK-001!, CHK-002!, CHK-003!; anti-pattern 52: compare parsed JSON).

Usage:
  python3 -I prompt/tools/verify_readback.py <records.json> <readback_dir> [--alias <alias>] [--commands-only] [--all-fields]
        [--urls https://<instance>.service-now.com]

--urls: print browser URLs instead of `now-sdk query` commands, for a path A user with no now-sdk (issue R6). Each
  URL is `<table>.do?JSONv2&sysparm_query=sys_idIN...`; save the page the browser shows as <readback_dir>/<table>.json.

Step 1 (no instance access by this tool): it prints the read commands. Run them yourself; each writes one file
<readback_dir>/<table>.json (or <table>.<n>.json when the id list is split) in the form `now-sdk query` prints.
Step 2: run the tool again; it reports
  * MISSING  rows that are not on the instance (dropped silently, for example a duplicate api_name);
  * CHANGED  fields whose value differs (JSON fields are compared parsed, key order ignored);
  * FILLED   fields the record list left out or empty and the instance filled (a business rule or a default);
  * notes for role rows that Acl() made under its own sys_id.
v1.3: every printed command writes to the absolute path of <readback_dir>, so the commands work from any folder
(issue T3-1, T5-1 of the v1.2 reruns); a sys_security_acl_role row whose ACL is in the record list is read only by its
ACL (`sys_security_aclIN...`), never by its own sys_id: on path C Acl() makes that row under a new sys_id, so the
record-list id never exists (ACC-037).
Exit code: 0 all equal, 1 only FILLED/notes, 2 MISSING or CHANGED rows.
"""
import argparse, glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import uiblib as U

IGNORE = U.META | {"sys_tags", "sys_domain", "sys_domain_path", "sys_overrides"}
CHUNK = 40


def read_dir(d):
    rows = {}
    for p in sorted(glob.glob(os.path.join(d, "*.json"))):
        table = os.path.basename(p).split(".")[0]
        txt = open(p, encoding="utf-8").read()
        start = min([i for i in (txt.find("{"), txt.find("[")) if i >= 0] or [0])
        try:
            data = json.loads(txt[start:])
        except ValueError as e:
            print(f"WARN  {p} is not JSON ({e}); skipped")
            continue
        if isinstance(data, dict):
            data = data.get("records") or data.get("result") or []
        for r in data:
            if isinstance(r, dict) and r.get("sys_id"):
                sid = U.ref_value(r["sys_id"])
                rows[sid] = dict(table=U.ref_value(r.get("sys_class_name", "")) or table, row=r)
    return rows


def norm(v):
    v = v.get("value", "") if isinstance(v, dict) and "value" in v and set(v) <= U.REF_KEYS else v
    return U.field_text(v)


def same(a, b):
    """-> (equal, how)."""
    if a == b:
        return True, "text"
    for x in (a, b):
        if not isinstance(x, str):
            return False, ""
    sa, sb = a.strip(), b.strip()
    if sa[:1] in "[{" and sb[:1] in "[{":
        try:
            return json.loads(sa) == json.loads(sb), "json"
        except ValueError:
            return False, ""
    if re.fullmatch(r"-?\d+(\.0+)?", sa) and re.fullmatch(r"-?\d+(\.0+)?", sb):
        return float(sa) == float(sb), "number"
    return False, ""


def by_acl_roles(records):
    """sys_ids of the role rows whose ACL is in the list: they are read by their ACL, not by their own id."""
    acls = {r["sys_id"] for r in records if r["table"] == "sys_security_acl"}
    return {r["sys_id"] for r in records if r["table"] == "sys_security_acl_role"
            and U.ref_value(r["fields"].get("sys_security_acl", "")) in acls}


def urls(records, d, base):
    by = {}
    skip = by_acl_roles(records)
    d = os.path.abspath(d)
    for r in records:
        if r["sys_id"] in skip:
            continue
        by.setdefault(r["table"], []).append(r["sys_id"])
    out = []
    for t, ids in by.items():
        for n in range(0, len(ids), CHUNK):
            name = t if len(ids) <= CHUNK else f"{t}.{n // CHUNK + 1}"
            out.append(f"{base.rstrip('/')}/{t}.do?JSONv2&sysparm_query=sys_idIN{','.join(ids[n:n + CHUNK])}   -> {os.path.join(d, name + '.json')}")
    acls = by.get("sys_security_acl", [])
    if acls:
        out.append(f"{base.rstrip('/')}/sys_security_acl_role.do?JSONv2&sysparm_query=sys_security_aclIN{','.join(acls)}   -> "
                   f"{os.path.join(d, 'sys_security_acl_role.byacl.json')}")
    return out


def commands(records, d, alias, all_fields):
    by = {}
    skip = by_acl_roles(records)
    d = os.path.abspath(d)
    for r in records:
        if r["sys_id"] in skip:
            continue
        by.setdefault(r["table"], []).append(r)
    out = []
    for t, rs in by.items():
        fields = sorted({"sys_id", "sys_scope", "sys_policy"} | {k for r in rs for k in r["fields"]})
        ids = [r["sys_id"] for r in rs]
        for n in range(0, len(ids), CHUNK):
            part = ids[n:n + CHUNK]
            name = t if len(ids) <= CHUNK else f"{t}.{n // CHUNK + 1}"
            f = "" if all_fields else f' -f "{",".join(fields)}"'
            out.append(f'npx now-sdk query {t} -a {alias} -q "sys_idIN{",".join(part)}"{f} 2>/dev/null '
                       f"| grep -v '^\\[now-sdk\\]' > {os.path.join(d, name + '.json')}")
    acls = [r["sys_id"] for r in by.get("sys_security_acl", [])]
    if acls:
        out.append(f'npx now-sdk query sys_security_acl_role -a {alias} -q "sys_security_aclIN{",".join(acls)}" 2>/dev/null '
                   f"| grep -v '^\\[now-sdk\\]' > {os.path.join(d, 'sys_security_acl_role.byacl.json')}")
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("records")
    ap.add_argument("readback_dir")
    ap.add_argument("--alias", default="<alias>")
    ap.add_argument("--commands-only", action="store_true")
    ap.add_argument("--all-fields", action="store_true", help="read every column (no -f), to see platform-filled fields")
    ap.add_argument("--urls", help="instance base URL: print browser URLs instead of now-sdk commands")
    a = ap.parse_args()
    records = U.load_records(a.records)
    cmds = urls(records, a.readback_dir, a.urls) if a.urls else commands(records, a.readback_dir, a.alias, a.all_fields)
    have = os.path.isdir(a.readback_dir) and glob.glob(os.path.join(a.readback_dir, "*.json"))
    if a.commands_only or not have:
        print(f"# Read-back commands (run them; then run this tool again). Directory: {a.readback_dir}")
        print(f"mkdir -p {os.path.abspath(a.readback_dir)}")
        for c in cmds:
            print(c)
        print("# Also read sys_update_set_log of the local update set (path A) or syslog (path C) for errors (CHK-002!).")
        sys.exit(0)
    rb = read_dir(a.readback_dir)
    R = U.Report(f"verify_readback {a.records} vs {a.readback_dir}")
    tables_read = {os.path.basename(p).split(".")[0] for p in glob.glob(os.path.join(a.readback_dir, "*.json"))}
    acl_roles = {}
    for sid, x in rb.items():
        if x["table"] == "sys_security_acl_role":
            acl_roles.setdefault(norm(x["row"].get("sys_security_acl", "")), []).append(x["row"])
    for r in records:
        t, i, f = r["table"], r["sys_id"], r["fields"]
        where = f"{t} {i}"
        got = rb.get(i)
        if got is None:
            if t == "sys_security_acl_role":
                acl = U.ref_value(f.get("sys_security_acl", ""))
                role = U.ref_value(f.get("sys_user_role", ""))
                twins = [x for x in acl_roles.get(acl, []) if norm(x.get("sys_user_role", "")) in (role, "")]
                if twins:
                    R.add("V02", "info", "ACC-014!", f"role row is on the instance under sys_id {norm(twins[0]['sys_id'])} (Acl() makes its own)", where)
                    continue
                others = acl_roles.get(acl, [])
                if others:   # Acl() finds the role by name: it binds to the role of that name on the target (R14, R17)
                    R.add("V02", "info", "ACC-014!", f"role row is on the instance under sys_id {norm(others[0]['sys_id'])}, bound to role "
                          f"{norm(others[0].get('sys_user_role', ''))}, not {role}: Acl() finds the role by name, so it took the role "
                          "of that name that was already on the target. Check that this is the role you want", where)
                    continue
            if t not in tables_read:
                R.add("V08", "warning", "CHK-001!", f"no read-back file for table {t}; run its read command", where)
            else:
                R.add("V01", "error", "CHK-001!", "MISSING: row is not on the instance (dropped silently)", where)
            continue
        row = got["row"]
        if got["table"] and got["table"] != t and not t.startswith(got["table"]):
            R.add("V03", "warning", "ENV-001!", f"read back as class {got['table']}", where)
        pol = norm(row.get("sys_policy", ""))
        if pol:
            R.add("V04", "error", "UPG-003!", f"sys_policy = `{pol}` on the instance", where)
        for k, v in f.items():
            if k in IGNORE:
                continue
            want = U.field_text(v)
            if k not in row:
                R.add("V05", "info", "CHK-003!", f"field `{k}` was not read (add it to -f)", where)
                continue
            have_v = norm(row[k])
            ok, how = same(want, have_v)
            if ok:
                continue
            if t == "sys_security_acl_role" and k == "sys_user_role" and isinstance(v, dict) and (v.get("name") or v.get("display_value")):
                # Acl() and a path C build write a placeholder role id with name="<role>"; the install binds by name (FLU-042, PV11-T8)
                R.add("V02", "info", "FLU-042", f"role reference is bound by name `{v.get('name') or v.get('display_value')}`: "
                      f"sent `{want[:40]}`, the instance has `{have_v[:40]}`. Check that this is the role you want", where)
                continue
            if want == "":
                R.add("V06", "warning", "USP-006!", f"FILLED `{k}`: left empty, the instance has `{have_v[:120]}`", where)
            else:
                R.add("V07", "error", "CHK-003!", f"CHANGED `{k}`: sent `{want[:120]}`, instance has `{have_v[:120]}`", where)
        for k, v in row.items():
            if k in IGNORE or k in f or k.startswith("sys_"):
                continue
            hv = norm(v)
            if hv not in ("", "false", "0"):
                R.add("V06", "info", "USP-006!", f"FILLED `{k}` = `{hv[:120]}` (not in the record list)", where)
    print(R.text())
    sys.exit(R.code())


if __name__ == "__main__":
    main()
