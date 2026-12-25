#!/usr/bin/env python3
"""check_update_set.py: lint an update set XML file (path A) offline.

Usage:
  python3 -I prompt/tools/check_update_set.py <file.xml> [--previous <earlier.xml>] [--catalog <catalog.json>]
        [--target-rows <records.json>] [--copied <page sys_id>[,...]] [--old-nodes] [--quiet]

--target-rows: rows that are on the target and not in this file (for example the export you changed, when you
  leave unchanged rows out of the file: Appendix D.5). The page checks may name them (issue G36).
--copied: pages that are copies of a stock or Workspace() record page (Section 4.5): their stock forms are notes.

--previous: the file of an earlier import of the same rows. Every row whose sys_update_xml.name was in that file
must carry the earlier update_guid in update_guid_history (ledger ENV-002!), or the preview collides.

Every page row (sys_ux_macroponent) also runs through the checks of check_page.py.
Exit code: 0 clean (notes allowed), 1 warnings, 2 errors.
"""
import argparse, json, os, re, sys
import xml.etree.ElementTree as ET
sys.dont_write_bytecode = True  # leave no __pycache__ in the prompt folder
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import uiblib as U
import check_page as CP

ACL_TABLE = "sys_security_acl"


def ft(v):
    return U.field_text(v)


def check_update_set(path, previous=None, catalog=None, target_rows=None, copied=()):
    R = U.Report(f"check_update_set {path}")
    try:
        us = U.read_update_set(path)
    except ET.ParseError as e:
        R.add("U01", "error", "ENV-004!", f"the file is not well-formed XML: {e}")
        return R
    if us["root"] != "unload":
        R.add("U01", "error", "ENV-001!", f"root element is <{us['root']}>, not <unload>")
    if not us["sets"]:
        R.add("U01", "error", "ENV-001!", "no <sys_remote_update_set> element")
    if not us["rows"]:
        R.add("U01", "error", "ENV-001!", "no <sys_update_xml> rows")
    scope = U.scope_of_set(us)
    set_ids = [s.get("sys_id") for s in us["sets"]]
    for n, s in enumerate(us["sets"]):
        for f in ("name", "sys_id", "state", "application_scope"):
            if not s.get(f):
                R.add("U01", "warning", "ENV-001!", f"sys_remote_update_set has no `{f}`", f"set {n}")
    rows = us["rows"]
    seen_names, seen_ids, seen_wrapper = {}, {}, {}
    policy_empty = 0
    for r in rows:
        w = r["wrapper"]
        where = f"row {r['index']} {r['name']}"
        if r["error"]:
            R.add("U03", "error", "ENV-004!", r["error"], where)
            continue
        t, i = r["table"], r["sys_id"]
        # U02 name = <table>_<sys_id>
        if not r["name"]:
            R.add("U02", "error", "ENV-001!", "sys_update_xml has no <name>", where)
        elif r["name"] != f"{t}_{i}":
            R.add("U02", "error", "ENV-001!", f"name `{r['name']}` is not `<table>_<sys_id>` of its payload (`{t}_{i}`)", where)
        sun = r["record"].get("sys_update_name")
        if sun not in (None, "") and sun != r["name"]:
            R.add("U02", "error", "ENV-001!", f"payload sys_update_name `{sun}` differs from the row name", where)
        if r["record_update_attrs"].get("table") not in (None, t):
            R.add("U02", "error", "ENV-001!", f"record_update table=`{r['record_update_attrs'].get('table')}` but the record is <{t}>", where)
        if not i or not U.HEX32.match(i):
            R.add("U02", "error", "ID-003!", f"payload sys_id `{i}` is not 32 lower-case hex", where)
        if r["action"] not in ("INSERT_OR_UPDATE", "DELETE"):
            R.add("U02", "warning", "ENV-003!", f"record action is `{r['action']}`", where)
        if t == "sys_metadata_delete":
            R.add("U14", "error", "ENV-003!", "a sys_metadata_delete row; write a DELETE row to delete by update set", where)
        # U04 field-less rows
        real = [k for k in r["record"] if k not in U.META]
        if r["action"] != "DELETE" and not real:
            R.add("U04", "error", "USP-002!", "the payload record has no fields besides the metadata fields", where)
        # U05 duplicates
        if r["name"] in seen_names:
            R.add("U05", "error", "ENV-001!", f"row name used twice (rows {seen_names[r['name']]} and {r['index']})", where)
        seen_names.setdefault(r["name"], r["index"])
        if i in seen_ids and seen_ids[i] != t:
            R.add("U05", "error", "ID-003!", f"sys_id {i} is used in two tables ({seen_ids[i]} and {t})", where)
        seen_ids.setdefault(i, t)
        wid = w.get("sys_id")
        if wid:
            if wid in seen_wrapper:
                R.add("U05", "error", "ID-003!", f"sys_update_xml sys_id {wid} is used twice", where)
            seen_wrapper[wid] = r["index"]
            if wid in seen_ids or wid in set_ids:
                R.add("U05", "error", "ID-003!", f"sys_update_xml sys_id {wid} equals a record or set sys_id", where)
        if w.get("remote_update_set") and set_ids and w["remote_update_set"] not in set_ids:
            R.add("U01", "error", "ENV-001!", f"remote_update_set {w['remote_update_set']} is not a set in this file", where)
        if not w.get("type"):
            R.add("U20", "warning", "ENV-001!", "sys_update_xml has no <type>", where)
        if w.get("payload_hash") and w["payload_hash"] != str(U.java_hash(r["payload"])):
            R.add("U19", "info", "ENV-001!", "payload_hash is not the Java hash of the payload (not checked by the preview in our tests)", where)
        # U13 sys_policy
        pol = r["record"].get("sys_policy")
        if pol:
            R.add("U13", "error", "UPG-003!", f"sys_policy = `{pol}` (row becomes read-only for every user)", where)
        elif pol is not None:
            policy_empty += 1
        # scope consistency (PJ-015)
        pk = r["attrs"].get("sys_package", {}).get("source")
        if pk and scope and pk != scope:
            R.add("U21", "warning", "PJ-015", f"payload sys_package source `{pk}` differs from the set scope `{scope}`", where)
    if policy_empty:
        R.add("U13", "info", "UPG-003!", f"{policy_empty} row(s) carry an empty <sys_policy/>: the tested shape, as UPG-003! says (it imports clean)")

    good = [r for r in rows if not r["error"] and r["table"]]
    by = {}
    for r in good:
        by.setdefault(r["table"], []).append(r)
    rec = lambda r: r["record"]

    # U07 specificity (ACT-002!, ACT-003!)
    for r in by.get("sys_declarative_action_assignment", []):
        v = rec(r).get("specificity")
        where = f"{r['name']}"
        if v is None or v.strip() == "":
            R.add("U07", "error", "ACT-002!", "sys_declarative_action_assignment.specificity is missing or empty "
                  "(an empty value empties the action bar of every form of the table)", where)
        elif not re.fullmatch(r"-?\d+", v.strip()):
            R.add("U07", "error", "ACT-002!", f"specificity `{v}` is not an integer", where)
        elif ft(rec(r).get("table", "")) == "global" and v.strip() not in ("1", "2", "3"):
            R.add("U07", "warning", "ACT-002!", f"specificity {v} for table global (expected 1, plus 1 per view/workspace)", where)
    for tname in ("sys_ux_form_action", "sys_ux_form_action_layout"):
        for r in by.get(tname, []):
            v = rec(r).get("specificity")
            if v is None or v.strip() == "":
                R.add("U07", "warning", "ACT-003!", f"{tname}.specificity is missing or empty", r["name"])

    # U08-U10 ACLs (ACC-001!, ACC-003!, ACC-004!, ACC-006!, DATA-004!)
    roles_of = {}
    for r in by.get("sys_security_acl_role", []):
        roles_of.setdefault(rec(r).get("sys_security_acl", ""), []).append(r)
    reg_paths = {rec(r).get("path", "") for r in by.get("sys_ux_page_registry", [])}
    m = re.match(r"^x_([^_]+)_", scope or "")
    prefix = f"x.{m.group(1)}." if m else "now."
    for r in by.get(ACL_TABLE, []):
        f, where = rec(r), r["name"]
        for k in ("active", "admin_overrides", "decision_type"):
            if k not in f or not f[k].strip():
                R.add("U08", "error", "ACC-004!", f"ACL has no `{k}` (a commit applies no default)", where)
        if "advanced" not in f:
            R.add("U08", "warning", "ACC-004!", "ACL has no `advanced`", where)
        typ = f.get("type", "")
        has_role = bool(roles_of.get(r["sys_id"]))
        other = any(f.get(k, "").strip() for k in ("script", "security_attribute", "condition"))
        name = f.get("name", "")
        if typ == U.ACL_UX_ROUTE:
            if not has_role and not other:
                R.add("U09", "error", "ACC-003!", f"route ACL `{name}` has no sys_security_acl_role row in the set", where)
            if f.get("operation") not in ("read", None):
                R.add("U09", "warning", "ACC-003!", f"route ACL operation `{f.get('operation')}` is not read", where)
            if not name.startswith(prefix):
                R.add("U10", "error", "ACC-001!", f"route ACL `{name}` does not fit scope `{scope}`: the name must start with `{prefix}`"
                      + (" (a now.* ACL in an x_ scope is ignored)" if m else ""), where)
            else:
                rest = name[len(prefix):]
                parts = rest.rsplit(".", 1)
                if len(parts) != 2 or not parts[1]:
                    R.add("U10", "error", "ACC-001!", f"route ACL `{name}` is not `{prefix}<path>.*` or `{prefix}<path>.<route_type>`", where)
                elif reg_paths and parts[0].replace(".", "/") not in reg_paths:
                    R.add("U10", "warning", "ACC-001!", f"route ACL path `{parts[0]}` is no registry path of this set ({', '.join(sorted(reg_paths))})", where)
        elif typ == U.ACL_UX_BROKER:
            if f.get("operation") != "execute":
                R.add("U09", "error", "DATA-004!", f"data broker ACL operation is `{f.get('operation')}`; it must be execute", where)
            if not has_role and not other:
                R.add("U09", "warning", "ACC-006!", "data broker execute ACL with no role opens the broker to every logged-in user", where)
            if not U.HEX32.match(name):
                R.add("U09", "error", "DATA-004!", f"data broker ACL name `{name}` must be the broker sys_id", where)
        elif not has_role and not other:
            R.add("U09", "warning", "ACC-006!", "ACL with no role, script or condition", where)

    # U11-U12 experience rows (EXP-003!, EXP-004!, EXP-005!, EXP-006!, ID-006!, EXP-011!)
    routes = by.get("sys_ux_app_route", [])
    for r in by.get("sys_ux_app_config", []):
        f, where = rec(r), r["name"]
        if not f.get("active", "").strip():
            R.add("U11", "error", "EXP-003!", "sys_ux_app_config has no `active` (a missing boolean reads false)", where)
        lp = f.get("landing_path", "")
        mine = [x for x in routes if rec(x).get("app_config") == r["sys_id"]]
        types = {rec(x).get("route_type") for x in mine}
        if not lp.strip():
            R.add("U11", "error", "EXP-004!", "landing_path is empty", where)
        elif "/" in lp or lp.startswith("now") and "/" in lp:
            R.add("U11", "error", "EXP-004!", f"landing_path `{lp}` is a path; write one route_type (for example `home`)", where)
        elif mine and lp not in types:
            R.add("U11", "error", "EXP-004!", f"landing_path `{lp}` is not a route_type of this experience ({', '.join(sorted(types))})", where)
        elif not mine:
            R.add("U11", "warning", "EXP-004!", f"no route of this app config in the set; check that route_type `{lp}` exists on the target", where)
        regs = [x for x in by.get("sys_ux_page_registry", []) if rec(x).get("admin_panel") == r["sys_id"]]
        if len(regs) > 1:
            R.add("U12", "error", "EXP-006!", f"{len(regs)} sys_ux_page_registry rows name this app config", where)
    g1_configs = {rec(r).get("ux_app_configuration", "") for r in by.get("m2m_app_config_theme", [])} - {""}
    for r in by.get("sys_ux_page_registry", []):
        f, where = rec(r), r["name"]
        if not f.get("active", "").strip():
            R.add("U12", "error", "EXP-005!", "sys_ux_page_registry has no `active`", where)
        p = f.get("path", "")
        if not p:
            R.add("U12", "error", "EXP-012!", "registry `path` is empty", where)
        elif len(p.strip("/").split("/")) > 2 or p.startswith("/") or not re.fullmatch(r"[A-Za-z0-9_\-/]+", p):
            R.add("U12", "error", "ID-006!", f"registry path `{p}`: at most 2 parts, no leading slash, only letters, digits, - and _", where)
        if not f.get("parent_app", "").strip():
            # v1.3: a theme of one experience (G1) needs an empty parent_app (THM-001!, EXP-002!); the checker can tell
            # when the set holds the m2m_app_config_theme row of this experience's app config
            g1 = f.get("admin_panel", "") in g1_configs
            if g1:
                R.add("U12", "info", "EXP-011!", "parent_app is empty: right for this theme of one experience (G1, THM-001!)", where)
            else:
                R.add("U12", "warning", "EXP-011!", "parent_app is empty (only right for a portal served alone, such as a G1 theme "
                      "experience, THM-001!; this set holds no m2m_app_config_theme row for it)", where)
        if not f.get("root_macroponent", "").strip():
            R.add("U12", "error", "EXP-002!", "root_macroponent is empty", where)
        if f.get("admin_panel_table", "sys_ux_app_config") != "sys_ux_app_config" or not f.get("admin_panel"):
            R.add("U12", "error", "EXP-005!", "admin_panel / admin_panel_table must name the sys_ux_app_config", where)
    paths = {}
    for r in by.get("sys_ux_page_registry", []):
        p = rec(r).get("path", "")
        if p in paths:
            R.add("U12", "error", "ID-006!", f"two registry rows with path `{p}`", r["name"])
        paths[p] = 1
    # U18 one page property name per experience, one route_type per app config (EXP-008!, EXP-008!)
    pp = {}
    for r in by.get("sys_ux_page_property", []):
        k = (rec(r).get("page"), rec(r).get("name"), rec(r).get("route", ""))
        if k in pp:
            R.add("U18", "error", "EXP-008!", f"second page property `{k[1]}` on one experience", r["name"])
        pp[k] = 1
        if rec(r).get("type") == "json":
            _, err = CP.as_json(rec(r).get("value", ""))
            if err:
                R.add("U18", "error", "EXP-007!", f"json page property `{k[1]}` value does not parse: {err}", r["name"])
    rt = {}
    for r in routes:
        k = (rec(r).get("app_config"), rec(r).get("route_type"), rec(r).get("extension_point", ""),
             rec(r).get("parent_macroponent_composition_element_id", ""))
        if k in rt and k[0]:
            R.add("U18", "error", "EXP-008!", f"second route with route_type `{k[1]}` on one app config", r["name"])
        rt[k] = 1
    # U17 screens (EXP-010!)
    for r in by.get("sys_ux_screen", []):
        if not rec(r).get("macroponent") or not rec(r).get("screen_type"):
            R.add("U17", "error", "EXP-010!", "sys_ux_screen.macroponent or screen_type is empty", r["name"])
    # U16 api_name (DATA-003!, ID-004!)
    for t, rs in by.items():
        if t.startswith("sys_ux_data_broker") or t == "sys_ux_client_script_include":
            for r in rs:
                if not rec(r).get("api_name", "").strip():
                    R.add("U16", "warning", "DATA-003!", f"{t} has no api_name (a commit runs no business rule to fill it)", r["name"])
                else:
                    R.add("U16", "info", "ID-004!", f"api_name `{rec(r)['api_name']}` must be free on the target (not checkable offline)", r["name"])
    # U22 one execute ACL per transform / REST broker (DATA-004!)
    acl_names = {rec(r).get("name", "") for r in by.get(ACL_TABLE, [])}
    for t in ("sys_ux_data_broker_transform", "sys_ux_data_broker_rest"):
        for r in by.get(t, []):
            if r["sys_id"] not in acl_names:
                R.add("U22", "warning", "DATA-004!", f"no ux_data_broker execute ACL named {r['sys_id']} in the set "
                      "(without one the broker fails for every user, also admin, unless it exists on the target)", r["name"])
    # U15 second import
    if previous:
        try:
            prev = U.read_update_set(previous)
            pg = {r["name"]: r["wrapper"].get("update_guid", "") for r in prev["rows"]}
            pp = {r["name"]: r["payload"] for r in prev["rows"]}
            undated = lambda p: re.sub(r"&lt;sys_(created|updated)_on&gt;[^&]*|<sys_(created|updated)_on>[^<]*", "", p)
            for r in rows:
                if r["name"] in pg:
                    hist = r["wrapper"].get("update_guid_history", "")
                    guids = [h.split(":")[0] for h in hist.split(",") if h]
                    changed = undated(pp[r["name"]]) != undated(r["payload"])
                    sev = "error" if changed else "warning"
                    why = "changed row: the preview collides" if changed else "unchanged row: no collision was seen, but keep the chain"
                    if not hist:
                        R.add("U15", sev, "ENV-002!", f"row was in the earlier file but has no update_guid_history ({why})", r["name"])
                    elif pg[r["name"]] and pg[r["name"]] not in guids:
                        R.add("U15", sev, "ENV-002!", f"update_guid_history does not name the earlier update_guid {pg[r['name']]} ({why})", r["name"])
        except ET.ParseError as e:
            R.add("U15", "error", "-", f"--previous file is not well-formed: {e}")
    else:
        for r in rows:
            if "update_guid_history" not in r["wrapper"]:
                R.add("U15", "info", "ENV-002!", "row has no update_guid_history (fine for a first import)", r["name"])
    # U06 page checks
    records = []
    for r in good:
        fields = {}
        for k, v in r["record"].items():
            fields[k] = v
        records.append(dict(table=r["table"], sys_id=r["sys_id"], fields=fields))
    CP.check_records(records, catalog, R, target_rows=target_rows, copied=copied)
    # skip the per-page sys_policy note: U13 already counts it
    R.items = [i for i in R.items if not (i["id"] == "CP05" and i["severity"] == "info")]
    return R


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file")
    ap.add_argument("--previous")
    ap.add_argument("--catalog", default=CP.DEFAULT_CATALOG)
    ap.add_argument("--quiet", action="store_true", help="hide notes")
    ap.add_argument("--target-rows")
    ap.add_argument("--copied", default="")
    ap.add_argument("--old-nodes", action="store_true", help="check_page: older 13-key nodes and styles {} are notes")
    a = ap.parse_args()
    CP.OLD_NODES_OK = a.old_nodes
    R = check_update_set(a.file, a.previous, CP.load_catalog(a.catalog),
                         U.load_records(a.target_rows) if a.target_rows else None,
                         {x.strip() for x in a.copied.split(",") if x.strip()})
    print(R.text(show_info=not a.quiet))
    sys.exit(R.code())


if __name__ == "__main__":
    main()
