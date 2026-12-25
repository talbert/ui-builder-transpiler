#!/usr/bin/env python3
"""verify_readback.py: after a commit (path A) or an install (path C), compare the rows read back from the instance
with the JSON record list that was applied (ledger CHK-001!, CHK-002!, CHK-003!; anti-pattern 52: compare parsed JSON).
Tool version of prompt v1.10. Finding ids: V01 to V13 (prompt/tools/README.md).

Usage:
  python3 -I prompt/tools/verify_readback.py <records.json> <readback_dir> [--alias <alias>] [--global] [--commands-only]
        [--all-fields]
  python3 -I prompt/tools/verify_readback.py <records.json> <readback_dir> --urls --instance <host>
        (<host> is the instance host name, for example dev12345.service-now.com; `--urls https://<host>` also works)
  python3 -I prompt/tools/verify_readback.py --check-commands <saved command file> [...]

Which form (prompt Sections 14.3, 14.4, question A9):
  path C          `npx now-sdk query ...` commands (the default): run them from the Fluent project folder, after
                  `npm install`, where `npx` finds the SDK.
  path A, global  --global (the easier way on path A): `now-sdk query ...` commands with no `npx`, for a user with a
                  global install (`npm install -g @servicenow/sdk`); they run from any folder and write the files.
  path A          --urls --instance <host> (the fallback: a path A user has no Fluent project and no global now-sdk).
                  Each line is a browser URL `https://<host>/<table>.do?JSONv2&sysparm_query=sys_idIN...`; open it while
                  signed in and save the page as the file named after the arrow. No SDK and no alias are needed.
The instance host (question A10, CHK-017): --instance takes `dev12345.service-now.com`, `dev12345` (the tool adds
`.service-now.com`) or `https://dev12345.service-now.com`. A placeholder host (`<instance>`, `<your-instance>`,
`your-instance`, `{{instance}}`, `INSTANCE`) or no host at all is refused: error V12, exit 2, no URLs.
The alias (question A8, CHK-017): --alias <the user's alias> adds `-a <alias>` to each command. Without --alias the
commands have no `-a`, so now-sdk uses the default alias: note V10, exit 0. A placeholder --alias (`<alias>`,
`<your alias>`, `YOUR_ALIAS`, `[-a <alias>]`) is refused: error V11, exit 2, no commands. --check-commands reads saved
command files and reports each placeholder alias as V11, and each line that holds a placeholder host such as
`<instance>` as V12; a `now-sdk query` with no `-q`, which the SDK refuses, is V13 (v1.10). --urls takes no alias.

Step 1 (no instance access by this tool): it prints the read commands or URLs. Each writes one file
<readback_dir>/<table>.json (or <table>.<n>.json when the id list is split), with the absolute path of <readback_dir>,
so they work from any folder. A sys_security_acl_role row whose ACL is in the record list is read only by its ACL
(`sys_security_aclIN...`): on path C Acl() makes that row under a new sys_id, so the record-list id never exists (ACC-037).
A table, its columns and its labels (sys_db_object, sys_dictionary, sys_documentation of a Table() call, in a record list made
from dist/app/update) are read and compared by name: the platform gives these rows sys_ids of its own (v1.10, PV110-T13).
Step 2: run the tool again with the same two arguments; it reports
  * MISSING  rows that are not on the instance (dropped silently, for example a duplicate api_name) (V01);
  * CHANGED  fields whose value differs (JSON fields are compared parsed, key order ignored) (V07);
  * FILLED   fields the record list left out or empty and the instance filled (a business rule or a default) (V06);
  * EMPTY    a read-back file that is empty or not JSON: run its command again (V09, not MISSING);
  * notes for role rows that Acl() made under its own sys_id (V02, with the role name).
History: v1.3 absolute paths and role rows read by their ACL; v1.5 V09 EMPTY and the role name in V02; v1.6 the alias
rule (no --alias = no `-a`, note V10; placeholder = V11; --check-commands); v1.7 --global and the path A default --urls;
v1.8 --instance, V12 for a placeholder host, `__status` (and other `__` keys of a JSONv2 file) not reported as V06;
v1.9 the header of the npx commands names the path A forms as `--urls --instance <host>` and `--global` (rerun of v1.8,
T3/C, T9/A, T12/C: it still said `--urls <instance URL>`).
Exit code: 0 all equal, 1 only FILLED/notes (or V09 warnings), 2 MISSING or CHANGED rows, or a placeholder alias (V11)
or host (V12).
"""
import argparse, glob, json, os, re, sys
sys.dont_write_bytecode = True  # leave no __pycache__ in the prompt folder
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import uiblib as U

IGNORE = U.META | {"sys_tags", "sys_domain", "sys_domain_path", "sys_overrides"}
CHUNK = 40
# v1.10 (PV110-T13): the platform makes the rows of a Table() under its own sys_ids, so they are found by these fields
BY_NAME = {"sys_db_object": ("name",), "sys_dictionary": ("name", "element"), "sys_documentation": ("name", "element", "language")}
QUERY_CMD = re.compile(r"(?:^|\$\()\s*(?:npx\s+)?now-sdk\s+query\b")   # a command, not a word in running text
# v1.6: a placeholder in place of an alias (CHK-017): `<alias>`, `<your alias>`, `YOUR_ALIAS`, `your-alias`, `[-a <alias>]`
PLACEHOLDER = re.compile(r"<[A-Za-z][^<>]*>|\byour[ _-]?(?:now-?sdk[ _-]?)?alias\b|\bmy[ _-]?alias\b|\[-a\b|^alias$", re.I)
ALIAS_ARG = re.compile(r"(?:^|\s)(?:-a|--auth|--alias)(?:\s+|=)(\S+(?:\s+alias>)?)")
# v1.8: a placeholder in place of the instance host (CHK-017 (5), question A10): `<instance>`, `<your instance>`,
# `your-instance`, `{{instance}}`, `INSTANCE`, `instance.service-now.com`
HOST_PLACEHOLDER = re.compile(r"<[^<>]*\b(?:instance|host)\b[^<>]*>|\{\{\s*instance\s*\}\}|\byour[ _-]?instance\b|"
                              r"(?:https?://|--instance[ =]|--urls[ =])(?:instance|your_instance|example)"
                              r"(?:\.service-now\.com)?(?=[/\s\"']|$)", re.I)
BARE_PLACEHOLDER = {"instance", "example", "your_instance", "host", "instance.service-now.com", "example.service-now.com"}


def placeholder_host(host):
    """-> True when the host text is empty or a placeholder, not a real host name."""
    h = (host or "").strip()
    bare = re.sub(r"^https?://", "", h).rstrip("/").lower()
    return not h or bare in BARE_PLACEHOLDER or bool(HOST_PLACEHOLDER.search(h)) or bool(re.search(r"[<>{}\[\]\s]", h))


def base_url(host):
    """`dev1`, `dev1.service-now.com` or `https://dev1.service-now.com/` -> `https://dev1.service-now.com`."""
    h = host.strip().rstrip("/")
    if not re.match(r"https?://", h):
        if "." not in h:
            h += ".service-now.com"
        h = "https://" + h
    return h


def placeholder_alias(alias):
    """-> True when the alias text is a placeholder, not a real alias name."""
    return bool(PLACEHOLDER.search(alias.strip())) or not alias.strip()


def check_command_files(paths):
    """V11 for every saved command line whose alias is a placeholder (or that holds `<alias>` anywhere)."""
    R = U.Report("verify_readback --check-commands " + " ".join(paths))
    for p in paths:
        try:
            lines = open(p, encoding="utf-8").read().split("\n")
        except OSError as e:
            R.add("V11", "error", "CHK-017", f"cannot read {p}: {e}")
            continue
        n_cmd = 0
        for n, line in enumerate(lines, 1):
            if line.lstrip().startswith("#"):
                continue
            hm = HOST_PLACEHOLDER.search(line)
            if hm and ("http" in line or ".do?" in line or "--instance" in line or "--urls" in line or "service-now" in line):
                # v1.8 (rerun of v1.7: every path A URL kept `<instance>`)
                R.add("V12", "error", "CHK-017", f"line {n}: the host `{hm.group(0).strip()}` is a placeholder; write the user's "
                      "instance host (question A10), or keep the placeholder only in the answer text, never in a saved file", p)
                n_cmd += 1
                continue
            if "now-sdk" not in line and "verify_readback" not in line and not re.search(r"https?://\S+\.do\?", line):
                continue
            n_cmd += 1
            if QUERY_CMD.search(line) and not re.search(r"\s(?:-q|--query)[\s=]", line) and not line.rstrip().endswith("\\"):
                R.add("V13", "error", "CHK-019", f"line {n}: `now-sdk query` with no `-q`: the SDK refuses it. Add a query, "
                      "for example -q \"sys_idISNOTEMPTY\" for all rows", p)
            bad = [m.group(1) for m in ALIAS_ARG.finditer(line) if placeholder_alias(m.group(1))]
            if not bad and re.search(r"<alias>|\bYOUR[_-]?ALIAS\b|\[-a\s", line, re.I):
                bad = [re.search(r"<alias>|\bYOUR[_-]?ALIAS\b|\[-a\s", line, re.I).group(0)]
            if bad:
                R.add("V11", "error", "CHK-017", f"line {n}: the alias `{bad[0]}` is a placeholder; write the user's alias "
                      "(question A8), or leave `-a` out to use the default alias", p)
        if not n_cmd:
            R.add("V11", "info", "CHK-017", "no now-sdk or verify_readback command and no URL in the file", p)
    return R


def read_dir(d, bad=None):
    """-> {sys_id: {table, row}}; `bad` (a dict) gets table -> [file, reason] for each file that is empty or not JSON."""
    rows = {}
    bad = {} if bad is None else bad
    for p in sorted(glob.glob(os.path.join(d, "*.json"))):
        table = os.path.basename(p).split(".")[0]
        txt = open(p, encoding="utf-8").read()
        if not txt.strip():
            bad.setdefault(table, []).append((p, "empty"))
            continue
        start = min([i for i in (txt.find("{"), txt.find("[")) if i >= 0] or [0])
        try:
            data = json.loads(txt[start:])
        except ValueError as e:
            bad.setdefault(table, []).append((p, f"not JSON: {e}"))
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


def name_key(table, row):
    """-> the key of a row of BY_NAME, or None."""
    ks = BY_NAME.get(table)
    return (table,) + tuple(norm(row.get(k, "")) for k in ks) if ks else None


def name_query(table, records):
    return "nameIN" + ",".join(sorted({norm(r["fields"].get("name", "")) for r in records if r["table"] == table}))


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
        if t in BY_NAME:
            out.append(f"{base.rstrip('/')}/{t}.do?JSONv2&sysparm_query={name_query(t, records)}   -> {os.path.join(d, t + '.json')}")
            continue
        for n in range(0, len(ids), CHUNK):
            name = t if len(ids) <= CHUNK else f"{t}.{n // CHUNK + 1}"
            out.append(f"{base.rstrip('/')}/{t}.do?JSONv2&sysparm_query=sys_idIN{','.join(ids[n:n + CHUNK])}   -> {os.path.join(d, name + '.json')}")
    acls = by.get("sys_security_acl", [])
    if acls:
        out.append(f"{base.rstrip('/')}/sys_security_acl_role.do?JSONv2&sysparm_query=sys_security_aclIN{','.join(acls)}   -> "
                   f"{os.path.join(d, 'sys_security_acl_role.byacl.json')}")
    return out


def commands(records, d, alias, all_fields, sdk="npx now-sdk"):
    by = {}
    skip = by_acl_roles(records)
    d = os.path.abspath(d)
    for r in records:
        if r["sys_id"] in skip:
            continue
        by.setdefault(r["table"], []).append(r)
    out = []
    a_part = f" -a {alias}" if alias else ""   # no alias: now-sdk uses the default alias (v1.6, CHK-017)
    for t, rs in by.items():
        fields = sorted({"sys_id", "sys_scope", "sys_policy"} | {k for r in rs for k in r["fields"]})
        ids = [r["sys_id"] for r in rs]
        if t in BY_NAME:
            f = "" if all_fields else f' -f "{",".join(fields)}"'
            out.append(f'{sdk} query {t}{a_part} -q "{name_query(t, records)}"{f} --limit 1000 2>/dev/null '
                       f"| grep -v '^\\[now-sdk\\]' > {os.path.join(d, t + '.json')}")
            continue
        for n in range(0, len(ids), CHUNK):
            part = ids[n:n + CHUNK]
            name = t if len(ids) <= CHUNK else f"{t}.{n // CHUNK + 1}"
            f = "" if all_fields else f' -f "{",".join(fields)}"'
            out.append(f'{sdk} query {t}{a_part} -q "sys_idIN{",".join(part)}"{f} 2>/dev/null '
                       f"| grep -v '^\\[now-sdk\\]' > {os.path.join(d, name + '.json')}")
    acls = [r["sys_id"] for r in by.get("sys_security_acl", [])]
    if acls:
        out.append(f'{sdk} query sys_security_acl_role{a_part} -q "sys_security_aclIN{",".join(acls)}" 2>/dev/null '
                   f"| grep -v '^\\[now-sdk\\]' > {os.path.join(d, 'sys_security_acl_role.byacl.json')}")
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("records", nargs="?")
    ap.add_argument("readback_dir", nargs="?")
    ap.add_argument("--alias", default="", help="the user's now-sdk alias (question A8); leave it out for the default alias")
    ap.add_argument("--check-commands", nargs="+", metavar="FILE", help="check saved command files for a placeholder alias (V11)")
    ap.add_argument("--commands-only", action="store_true")
    ap.add_argument("--all-fields", action="store_true", help="read every column (no -f), to see platform-filled fields")
    ap.add_argument("--urls", nargs="?", const="", default=None,
                    help="print browser URLs instead of now-sdk commands (path A with no global now-sdk); the host comes "
                         "from --instance (or, the older form, as the value of --urls)")
    ap.add_argument("--instance", default=None, help="the instance host name (question A10), for example dev12345.service-now.com")
    ap.add_argument("--global", dest="global_sdk", action="store_true",
                    help="print `now-sdk query` with no `npx`, for a global install (path A with now-sdk; v1.7)")
    a = ap.parse_args()
    if a.check_commands:
        R = check_command_files(a.check_commands)
        print(R.text())
        sys.exit(R.code())
    if not a.records or not a.readback_dir:
        ap.error("give <records.json> and <readback_dir> (or --check-commands <file>)")
    if a.alias and placeholder_alias(a.alias):
        # v1.6 (rerun of v1.5, T6/C saved `-a YOUR_ALIAS`): never print commands with a placeholder alias
        print(f"ERROR V11 (CHK-017): --alias `{a.alias}` is a placeholder, not an alias. Give the user's alias (question A8; "
              "`npx now-sdk auth --list` shows the aliases), or leave --alias out to use the default alias. No commands printed.")
        sys.exit(2)
    if a.instance is not None and a.urls is None:
        a.urls = ""   # --instance alone means --urls
    if a.urls is not None:
        host = a.instance if a.instance is not None else a.urls
        if a.instance is not None and a.urls and base_url(a.urls) != base_url(a.instance):
            print(f"ERROR V12 (CHK-017): --urls `{a.urls}` and --instance `{a.instance}` name two hosts. Give one. No URLs printed.")
            sys.exit(2)
        if placeholder_host(host):
            # v1.8 (rerun of v1.7: `--urls https://<instance>.service-now.com` printed URLs with exit 0)
            print(f"ERROR V12 (CHK-017): the instance host `{host}` is {'missing' if not host.strip() else 'a placeholder'}. Give the "
                  "user's host name (question A10), for example --instance dev12345.service-now.com. No URLs printed. With no "
                  "host, give the user this one command with the placeholder and tell them once to replace it.")
            sys.exit(2)
        a.urls = base_url(host)
    records = U.load_records(a.records)
    if a.urls and a.alias:
        print("# NOTE: --urls opens list URLs in the browser; the alias is not used")
    sdk = "now-sdk" if a.global_sdk else "npx now-sdk"
    cmds = urls(records, a.readback_dir, a.urls) if a.urls is not None else commands(records, a.readback_dir, a.alias, a.all_fields, sdk)
    have = os.path.isdir(a.readback_dir) and glob.glob(os.path.join(a.readback_dir, "*.json"))
    if a.commands_only or not have:
        if not a.urls and not a.alias:
            # v1.6 (rerun of v1.5): no alias = the default alias; the commands have no -a (never a placeholder)
            print("# NOTE V10 (CHK-017): no --alias: these commands have no -a, so now-sdk uses the default alias. Tell the user "
                  "once that the commands use the default alias. If the user named an alias, run this tool again with --alias <it>.")
        if a.urls:
            print("# Read-back URLs: open each one in the browser while signed in to the instance, and save the page as the "
                  "file named after the arrow (no now-sdk needed; the path A default)")
        elif a.global_sdk:
            print("# Commands for a global now-sdk (npm install -g @servicenow/sdk): they run from any folder")
        else:
            print("# Commands for npx: run them from a Fluent project folder (after npm install). Path A with no project: "
                  "use --urls --instance <host> (browser; the default when the user has no global now-sdk) "
                  "or --global (a global now-sdk)")
        print(f"# Read-back commands (run them; then run this tool again). Directory: {a.readback_dir}")
        print(f"mkdir -p {os.path.abspath(a.readback_dir)}")
        for c in cmds:
            print(c)
        print("# Also read sys_update_set_log of the local update set (path A) or syslog (path C) for errors (CHK-002!).")
        sys.exit(0)
    bad = {}
    rb = read_dir(a.readback_dir, bad)
    R = U.Report(f"verify_readback {a.records} vs {a.readback_dir}")
    for tb, fs in bad.items():
        for p, why in fs:
            R.add("V09", "warning", "CHK-001!", f"EMPTY: read-back file {p} is {why}; its rows are not checked. Run its read "
                  "command again (a full disk, a wrong alias or a failed login also leave an empty file)", tb)
    tables_read = {os.path.basename(p).split(".")[0] for p in glob.glob(os.path.join(a.readback_dir, "*.json"))}
    acl_roles = {}
    by_name = {name_key(x["table"], x["row"]): x for x in rb.values() if x["table"] in BY_NAME}
    for sid, x in rb.items():
        if x["table"] == "sys_security_acl_role":
            acl_roles.setdefault(norm(x["row"].get("sys_security_acl", "")), []).append(x["row"])
    for r in records:
        t, i, f = r["table"], r["sys_id"], r["fields"]
        where = f"{t} {i}"
        got = rb.get(i) or by_name.get(name_key(t, f))
        if got is None:
            if t == "sys_security_acl_role":
                acl = U.ref_value(f.get("sys_security_acl", ""))
                role = U.ref_value(f.get("sys_user_role", ""))
                rv = f.get("sys_user_role", "")
                rname = (rv.get("name") or rv.get("display_value") or "") if isinstance(rv, dict) else ""
                # v1.5 (rerun T1/C, T9/C): a role named only by name has an empty value; say the name, never `not :`
                sent = f"`{rname}` (by name)" if not role else (f"`{role}` ({rname})" if rname else f"`{role}`")
                twins = [x for x in acl_roles.get(acl, []) if role and norm(x.get("sys_user_role", "")) in (role, "")]
                if twins:
                    R.add("V02", "info", "ACC-014!", f"role row is on the instance under sys_id {norm(twins[0]['sys_id'])} (Acl() makes its own), "
                          f"bound to the role {sent} of the record list", where)
                    continue
                others = acl_roles.get(acl, [])
                if others:   # Acl() finds the role by name: it binds to the role of that name on the target (R14, R17)
                    o = others[0].get("sys_user_role", "")
                    got = norm(o)
                    shown = o.get("display_value") if isinstance(o, dict) and o.get("display_value") else ""
                    R.add("V02", "info", "ACC-014!", f"role row is on the instance under sys_id {norm(others[0]['sys_id'])}, bound to role "
                          f"`{got}`{' (' + shown + ')' if shown else ''}; the record list sent {sent}: Acl() finds the role by name, so it "
                          "took the role of that name that was already on the target. Check that this is the role you want "
                          f"(`sys_user_role` `sys_id={got}`)", where)
                    continue
            if t in bad:
                continue   # reported once as V09 (EMPTY) above: not MISSING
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
                rn = v.get('name') or v.get('display_value')
                sent = f"`{want[:40]}`" if want else "no sys_id (only the name)"
                R.add("V02", "info", "FLU-042", f"role reference is bound by name `{rn}`: "
                      f"sent {sent}, the instance has `{have_v[:40]}`. Check that this is the role `{rn}` you want", where)
                continue
            if want == "":
                R.add("V06", "info" if t in BY_NAME else "warning", "USP-006!", f"FILLED `{k}`: left empty, the instance has `{have_v[:120]}`", where)
            else:
                R.add("V07", "error", "CHK-003!", f"CHANGED `{k}`: sent `{want[:120]}`, instance has `{have_v[:120]}`", where)
        for k, v in row.items():
            # v1.8: `__status` (and any `__` key) is the envelope of a JSONv2 file, not a field (rerun of v1.7, T1/A)
            if k in IGNORE or k in f or k.startswith("sys_") or k.startswith("__"):
                continue
            hv = norm(v)
            if hv not in ("", "false", "0"):
                R.add("V06", "info", "USP-006!", f"FILLED `{k}` = `{hv[:120]}` (not in the record list)", where)
    print(R.text())
    sys.exit(R.code())


if __name__ == "__main__":
    main()
