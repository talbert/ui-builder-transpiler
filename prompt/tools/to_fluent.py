#!/usr/bin/env python3
"""to_fluent.py: turn a JSON record list into a Fluent source file (path C) of Record() and Acl() calls, in the
shape of the sources that built and installed on dev435256 (tests/uibt/UIBT-80 gen.py -> fluent-app/src/fluent/t80.now.ts,
fluent-app/src/fluent/t81.now.ts, tests/uibt/UIBT-226/src-install-*.now.ts).

Usage:
  python3 -I prompt/tools/to_fluent.py <records.json> -o <project>/src/fluent/<name>.now.ts [--no-check]

Rules applied:
  * every row gets $id: Now.ID['<sys_id>'] with its 32-hex sys_id (ledger FLU-001!), so JSON in other rows can name it;
  * JSON fields and multi-line text are template strings with the three escapes of ch13 13.18.10 (FLU-008!):
    a backslash is doubled, `${` becomes `\\${`, a backtick gets a backslash;
  * sys_policy and the metadata fields are left out (UPG-003!); reference objects become their sys_id text;
  * empty fields are left out (--keep-empty writes them), except the fields the SDK type check needs even when
    empty: `client_action: ''` on sys_declarative_action_assignment (TS2741, test T8/C, issue R23), and an empty
    `parent_app` on sys_ux_page_registry (v1.3: the G1 theme of one experience needs it empty; left out, the
    install would fill it; FLU-028, THM-001!);
    "true"/"false" become booleans and integer fields (order, specificity, ...) numbers, as UIBT-80 wrote them;
  * `sys_domain` and `sys_domain_path` are written when the record list has them (FLU-028, issue G20);
  * `required_user_role_names` of sys_declarative_action_assignment is an array: `['snc_internal']` (Z1-F, T8/C);
  * every value is a literal: the SDK build refuses an expression such as `'a.' + CONST + '.b'` (TS303, issue R24);
    a reference field may be a constant name only when you write it by hand;
  * a sys_security_acl row of type ux_route or ux_data_broker becomes Acl() with the role names of its
    sys_security_acl_role rows (ACC-014!, FLU-002!); the role rows are then not written (Acl() makes them).
    `active`, `admin_overrides`, `advanced` and `decision_type` stay in the record list (ACC-004!) but are left out of
    Acl() on purpose: Acl() builds active true, admin_overrides true, advanced false and decision_type allow itself
    (ACC-033; read back so on every path C run, for example the v1.8 rerun T4/C and T10/C). Only `decisionType` for
    deny is written. Another value of active, admin_overrides or advanced does not reach the Acl(): a WARN line says so
    (v1.9).
After writing, every page in the list runs through check_page.py (FLU-012!) unless --no-check.
"""
import argparse, json, os, re, sys
sys.dont_write_bytecode = True  # leave no __pycache__ in the prompt folder
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import uiblib as U

SKIP = U.META | {"sys_tags", "sys_overrides", "sys_policy"}
# fields the SDK type check needs even when they are empty (TS2741 "Missing mandatory ... field")
REQUIRED_EMPTY = {"sys_declarative_action_assignment": {"client_action"}}
# empty fields kept when the record list has them (an empty value that must stay empty)
KEEP_EMPTY = {"sys_ux_page_registry": {"parent_app"}}
ARRAY_FIELDS = {"sys_declarative_action_assignment": {"required_user_role_names"}, "sys_app_module": {"roles"},
                "sys_app_application": {"roles"}}
INT_FIELDS = {"order", "specificity", "max_items", "limit", "weight", "position"}
TEXT_ONLY = {"value", "default_value", "condition", "script", "description", "label", "name", "title"}
SCRIPT_FIELDS = {"script", "client_script", "server_script", "template"}


def tmpl(s):
    """A JS template string literal (FLU-008!)."""
    return "`" + s.replace("\\", "\\\\").replace("`", "\\`").replace("${", "\\${") + "`"


def quote(s):
    return "'" + s.replace("\\", "\\\\").replace("'", "\\'").replace("\r", "\\r").replace("\n", "\\n") + "'"


def is_json_text(s):
    st = s.strip()
    if not st or st[0] not in "[{":
        return False
    try:
        json.loads(st)
        return True
    except ValueError:
        return False


def js_value(table, k, v):
    if U.is_ref(v):
        v = v["value"]
    if k in ARRAY_FIELDS.get(table, ()):
        items = v if isinstance(v, list) else [x.strip() for x in str(v or "").split(",") if x.strip()]
        return "[" + ", ".join(quote(str(x)) for x in items) + "]"
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (int, float)):
        return str(v)
    if isinstance(v, (dict, list)):
        return tmpl(U.J(v))
    if v is None:
        return "''"
    s = str(v)
    if k not in TEXT_ONLY and s in ("true", "false"):
        return s
    if k in INT_FIELDS and re.fullmatch(r"-?\d+", s):
        return s
    if k in SCRIPT_FIELDS or "\n" in s or k in U.JSON_FIELDS.get(table, []) or is_json_text(s):
        return tmpl(s)
    return quote(s)


def acl_type(f):
    t = U.ref_value(f.get("type", ""))
    return U.ACL_TYPE_NAMES.get(t, t if t in ("ux_route", "ux_data_broker", "ux_page") else None)


def build(records, keep_empty=False):
    out, notes = [], []
    roles_by_acl, role_names = {}, {}
    for r in records:
        if r["table"] == "sys_user_role":
            role_names[r["sys_id"]] = U.field_text(r["fields"].get("name", ""))
    for r in records:
        if r["table"] == "sys_security_acl_role":
            f = r["fields"]
            role = f.get("sys_user_role", "")
            rid = U.ref_value(role)
            name = (role.get("name") or role.get("display_value")) if U.is_ref(role) else None
            name = name or U.KNOWN_ROLES.get(rid) or role_names.get(rid)
            roles_by_acl.setdefault(U.ref_value(f.get("sys_security_acl", "")), []).append((r, name))
    as_acl, consumed = set(), set()
    for r in records:
        if r["table"] == "sys_security_acl" and acl_type(r["fields"]) in ("ux_route", "ux_data_broker"):
            rl = roles_by_acl.get(r["sys_id"], [])
            if all(n for _, n in rl):
                as_acl.add(r["sys_id"])
                consumed.update(x["sys_id"] for x, _ in rl)
            else:
                notes.append(f"ACL {r['sys_id']}: a role name is unknown, so the ACL and its role rows are written as Record()")
    uses_acl = bool(as_acl)
    uses_record = any(r["sys_id"] not in consumed and r["sys_id"] not in as_acl for r in records)
    for r in records:
        t, i, f = r["table"], r["sys_id"], r["fields"]
        if not U.HEX32.match(i or ""):
            notes.append(f"{t} `{i}`: sys_id is not 32 lower-case hex; Now.ID needs one (FLU-001!)")
        if i in consumed:
            continue
        if U.field_text(f.get("sys_policy", "")):
            notes.append(f"{t} {i}: sys_policy `{U.field_text(f['sys_policy'])}` left out (UPG-003!)")
        if i in as_acl:
            typ = acl_type(f)
            roles = [n for _, n in roles_by_acl.get(i, [])]
            lines = [f"    $id: Now.ID['{i}'],", f"    type: '{typ}',",
                     f"    operation: {quote(U.field_text(f.get('operation', 'read' if typ == 'ux_route' else 'execute')))},"]
            if typ == "ux_route":
                lines.append(f"    name: {quote(U.field_text(f.get('name', '')))},")
            else:
                lines.append(f"    dataBroker: {quote(U.field_text(f.get('name', '')))}, // the broker sys_id as text (UIBT-81)")
            lines.append(f"    roles: [{', '.join(quote(n) for n in roles)}],")
            lines.append(f"    localOrExisting: {quote(U.field_text(f.get('local_or_existing', '')) or 'Existing')},")
            if U.field_text(f.get("decision_type", "allow")) not in ("allow", ""):
                lines.append(f"    decisionType: {quote(U.field_text(f['decision_type']))}, // not tested on the Fluent path")
            if U.field_text(f.get("description", "")):
                lines.append(f"    description: {quote(U.field_text(f['description']))},")
            attr_id = U.ref_value(f.get("security_attribute", ""))
            if attr_id:     # ACC-039: a route for every signed-in user has this attribute and no role
                if attr_id in ("239bdf0c47d23110ba46ff58936d4330", "user_is_authenticated"):
                    lines.append("    securityAttribute: 'user_is_authenticated',")
                else:
                    notes.append(f"ACL {i}: security_attribute {attr_id} does not reach Acl(); write the ACL as Record() (ACC-039)")
            elif not roles:
                notes.append(f"ACL {i} has no role (ACC-006!)")
            # v1.9 (ACC-004!, ACC-033): the Acl() defaults are active true, admin_overrides true, advanced false
            for k, want in (("active", "true"), ("admin_overrides", "true"), ("advanced", "false")):
                if k in f and U.field_text(f[k]).lower() not in (want, ""):
                    notes.append(f"ACL {i}: `{k}` = `{U.field_text(f[k])}` does not reach Acl(), which sets {want} (ACC-033); "
                                 "write the default, or write the ACL as Record()")
            out.append("Acl({\n" + "\n".join(lines) + "\n})\n")
            continue
        body = []
        for k in sorted(REQUIRED_EMPTY.get(t, set()) - set(f)):
            body.append(f"        {k}: '',")
        for k in sorted(f):
            if k in SKIP:
                continue
            if not keep_empty and U.field_text(f[k]) == "" and k not in REQUIRED_EMPTY.get(t, ()) and k not in KEEP_EMPTY.get(t, ()):
                continue    # a left-out field gets its dictionary default (USP-006!); UIBT-80 left empty fields out
            body.append(f"        {k}: {js_value(t, k, f[k])},")
        out.append("Record({\n" + f"    $id: Now.ID['{i}'],\n    table: '{t}',\n    data: {{\n" + "\n".join(body)
                   + "\n    },\n})\n")
    head = ("import '@servicenow/sdk/global'\n"
            # import only what the file uses: an unused import stops the build (TS6133, test T7/C of the v1.2 reruns)
            f"import {{ {', '.join(n for n, used in (('Record', uses_record), ('Acl', uses_acl)) if used) or 'Record'} }} from '@servicenow/sdk/core'\n\n"
            "// Generated by prompt/tools/to_fluent.py from a JSON record list. Every $id is the row's 32-hex sys_id.\n"
            "// Before `now-sdk install`: run the page checks, search the build log for ERROR, and run\n"
            "// grep -rl 'action=\"DELETE\"' dist/app (each file it names is a row that the install deletes, FLU-006!).\n"
            "// After install: read syslog for 'Duplicate entry' and read the rows back (verify_readback.py).\n\n")
    return head + "\n".join(out), notes


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("records")
    ap.add_argument("-o", "--out", required=True)
    ap.add_argument("--no-check", action="store_true")
    ap.add_argument("--keep-empty", action="store_true", help="also write fields whose value is empty text")
    ap.add_argument("--old-nodes", action="store_true", help="check_page: older 13-key nodes and styles {} are notes")
    a = ap.parse_args()
    if not a.out.endswith(".now.ts"):
        raise SystemExit("the output file must end in .now.ts")
    records = U.load_records(a.records)
    src, notes = build(records, a.keep_empty)
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    open(a.out, "w", encoding="utf-8").write(src)
    print(f"wrote {a.out}: {len(src)} bytes, {len(records)} records")
    for n in notes:
        print("WARN ", n)
    code = 1 if notes else 0
    if not a.no_check:
        import check_page as CP
        CP.OLD_NODES_OK = a.old_nodes
        R = U.Report(f"page checks of {a.records}")
        CP.check_records(records, CP.load_catalog(CP.DEFAULT_CATALOG), R)
        print(R.text(show_info=False))
        code = max(code, R.code())
    sys.exit(code)


if __name__ == "__main__":
    main()
