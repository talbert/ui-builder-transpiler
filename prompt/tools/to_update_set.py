#!/usr/bin/env python3
"""to_update_set.py: turn a JSON record list into an update set XML file (path A), in the exact shape of the
files that loaded, previewed and committed on dev435256 (tests/import/gen.py, UIBT-23-XML, UIBT-107, UIBT-114).

Usage:
  python3 -I prompt/tools/to_update_set.py <records.json> -o <out.xml> --name "<update set name>"
        [--scope global | --scope-id <sys_app sys_id> --scope-name "<app name>" --scope-string <global|x_vendor_app>
         [--scope-version 1.0.0]]
        [--previous <earlier.xml>] [--target-rows <records.json>] [--stamp "YYYY-MM-DD HH:MM:SS"] [--user admin]
        [--omit-sys-policy] [--no-check]

Record list: [{"table": "...", "sys_id": "<32 hex>", "fields": {...}}] (see uiblib.py for the optional keys).
Scope cases (ledger ID-007!): Global -> --scope global. A named app in global scope -> --scope-id <app sys_id>
--scope-name <app name> --scope-string global. An x_ app -> --scope-id <app sys_id> --scope-name <app name>
--scope-string x_<vendor>_<app> --scope-version <version>.
--previous: for a second import of rows under the same sys_ids, each row that was in the earlier file gets
update_guid_history = "<new guid>:<new hash>,<earlier history>" (ledger ENV-002!, test UIBT-00e).
  With --previous, a changed row also keeps `sys_created_on`, `sys_created_by` and `sys_mod_count` of the earlier
  file, so the change does not reset the creation time of the row (issue R20). A record may also carry
  "keep_meta": {"sys_created_on": "...", "sys_created_by": "...", "sys_mod_count": "3"} (values read on the target).
--target-rows: passed to the check (rows on the target that this file leaves out, Appendix D.5).
A record with "copied_page": true is a copy of a stock or Workspace() record page (Section 4.5); the check treats
its stock forms as notes.
--omit-sys-policy: leave the <sys_policy/> element out of every payload (rule UPG-003!). The default writes it
empty, as every tested file did.
After writing, the file runs through check_update_set.py (unless --no-check); the exit code is the check's.
A manifest lists the sys_ids, update_guids and hashes (a later --previous needs the XML file, not this list). Its name is <out> without
its extension plus .manifest.json (my_page.xml -> my_page.manifest.json); v1.5: the tool prints it on a `manifest:` line.
"""
import argparse, json, os, re, sys
sys.dont_write_bytecode = True  # leave no __pycache__ in the prompt folder
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import uiblib as U


def build(records, setname, scope, previous=None, stamp=None, user="admin", omit_sys_policy=False,
          set_id=None, remote_id=None):
    w = U.Writer(setname, scope=scope, user=user, stamp=stamp, omit_sys_policy=omit_sys_policy)
    problems = []
    prev_meta = {}
    if previous:   # creation fields of rows in the earlier file (issue R20)
        for x in U.read_update_set(previous)["rows"]:
            rec = x.get("record") or {}
            if rec.get("sys_created_on"):
                mc = rec.get("sys_mod_count", "0")
                prev_meta[x["name"]] = dict(sys_created_on=rec["sys_created_on"], sys_created_by=rec.get("sys_created_by", user),
                                            sys_mod_count=str(int(mc) + 1) if mc.isdigit() else "1")
    for n, r in enumerate(records):
        t, i = r["table"], r.get("sys_id") or ""
        if not U.HEX32.match(i):
            problems.append(f"record {n} ({t}): sys_id `{i}` is not 32 lower-case hex (ledger ID-003!)")
        if t not in U.TYPE and t not in U.TYPE_TABLE_NAME_OK:
            problems.append(f"record {n}: no sys_update_xml.type label known for table `{t}`; the table name is used")
        fields = r["fields"]
        sys_name = r.get("sys_name")
        target = r.get("target_name")
        tfield = r.get("table_field", "")
        if t == "sys_security_acl":
            nm = U.field_text(fields.get("name", ""))
            sys_name = nm if sys_name is None else sys_name
            tfield = tfield or nm
        if t == "sys_security_acl_role":
            acl = fields.get("sys_security_acl", "")
            role = fields.get("sys_user_role", "")
            acl_name = acl.get("display_value") if U.is_ref(acl) else None
            if acl_name is None:
                for x in records:
                    if x["table"] == "sys_security_acl" and x["sys_id"] == U.ref_value(acl):
                        acl_name = U.field_text(x["fields"].get("name", ""))
            role_name = (role.get("name") or role.get("display_value")) if U.is_ref(role) else U.KNOWN_ROLES.get(U.ref_value(role))
            if role_name is None:
                for x in records:
                    if x["table"] == "sys_user_role" and x["sys_id"] == U.ref_value(role):
                        role_name = U.field_text(x["fields"].get("name", ""))
            if sys_name is None and acl_name:
                sys_name = f"{acl_name}.{role_name}" if role_name else acl_name
            tfield = tfield or (acl_name or "")
        w.record(t, i, fields, sys_name=sys_name, target=target or None, table_field=tfield,
                 translated=r.get("translated"), payload_tail=r.get("payload_tail", ""), omit=r.get("omit", ()),
                 keep_meta=dict(prev_meta.get(f"{t}_{i}", {}), **(r.get("keep_meta") or {})))
    history = None
    if previous:
        prev = U.read_update_set(previous)
        history = {x["name"]: x["wrapper"].get("update_guid_history") or
                   (f"{x['wrapper'].get('update_guid')}:{x['wrapper'].get('payload_hash')}" if x["wrapper"].get("update_guid") else "")
                   for x in prev["rows"]}
        history = {k: v for k, v in history.items() if v}
    xml = w.xml(set_id=set_id, remote_id=remote_id, history=history)
    return w, xml, problems


def scope_from_args(a):
    if a.scope_id:
        if not a.scope_name or not a.scope_string:
            raise SystemExit("--scope-id needs --scope-name and --scope-string")
        return dict(id=a.scope_id, name=a.scope_name, scope=a.scope_string, version=a.scope_version or "")
    if a.scope != "global":
        raise SystemExit("--scope takes only `global`; for an app give --scope-id, --scope-name and --scope-string")
    return dict(U.SCOPE_GLOBAL)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("records")
    ap.add_argument("-o", "--out", required=True)
    ap.add_argument("--name", required=True, help="update set name")
    ap.add_argument("--scope", default="global")
    ap.add_argument("--scope-id")
    ap.add_argument("--scope-name")
    ap.add_argument("--scope-string")
    ap.add_argument("--scope-version")
    ap.add_argument("--previous")
    ap.add_argument("--target-rows")
    ap.add_argument("--stamp")
    ap.add_argument("--user", default="admin")
    ap.add_argument("--omit-sys-policy", action="store_true")
    ap.add_argument("--no-check", action="store_true")
    ap.add_argument("--old-nodes", action="store_true", help="check_page: older 13-key nodes and styles {} are notes")
    a = ap.parse_args()
    records = U.load_records(a.records)
    # an unfinished record list must not become an importable file (PV11-T8 path A)
    left = sorted({m for m in re.findall(r"\{\{[A-Za-z0-9_.-]+\}\}", json.dumps(records))})
    stand_in = [r["sys_id"] for r in records if r.get("copy_from_export")]
    if left or stand_in:
        raise SystemExit("not written: the record list is not finished. " +
                         (f"Placeholders left: {', '.join(left[:8])}. " if left else "") +
                         (f"Stand-in rows not spliced yet: {', '.join(stand_in)} (run splice_record_page.py first)." if stand_in else ""))
    w, xml, problems = build(records, a.name, scope_from_args(a), a.previous, a.stamp, a.user, a.omit_sys_policy)
    for p in problems:
        print("WARN ", p)
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    open(a.out, "w", encoding="utf-8").write(xml)
    man = dict(update_set=a.name, set_sys_id=w.set_id, scope=w.S, generated_utc=w.now,
               rows=[dict(name=k, update_guid=g, payload_hash=h) for k, (g, h) in w.guids.items()])
    man_path = os.path.splitext(a.out)[0] + ".manifest.json"
    json.dump(man, open(man_path, "w"), indent=1)
    print(f"wrote {a.out}: {len(xml)} bytes, {len(w.rows)} rows")
    # v1.5 (rerun T10/A, T12/A): answers named the manifest `<name>.xml.manifest.json`; print the real name (CHK-017)
    print(f"manifest: {man_path} (quote this name and the row count above; a later --previous needs the XML file)")
    if a.no_check:
        sys.exit(1 if problems else 0)
    import check_update_set as CU, check_page as CP
    CP.OLD_NODES_OK = a.old_nodes
    R = CU.check_update_set(a.out, a.previous, CP.load_catalog(CP.DEFAULT_CATALOG),
                            U.load_records(a.target_rows) if a.target_rows else None,
                            {r["sys_id"] for r in records if r.get("copied_page") is True})
    print(R.text(show_info=False))
    sys.exit(R.code())


if __name__ == "__main__":
    main()
