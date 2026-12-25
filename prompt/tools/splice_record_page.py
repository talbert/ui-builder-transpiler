#!/usr/bin/env python3
"""splice_record_page.py: copy an exported page (for example the record page of a workspace) into a record list,
under a new sys_id and name (Section 4.5, issues G28, R21, R28).

Usage:
  python3 -I prompt/tools/splice_record_page.py <records.json> --export <export.xml | folder>
        [--source-sys-id <page sys_id in the export>] [--into <sys_id of the stand-in row>] [-o <out.json>]

The tool never writes over <records.json> (v1.4, v1.3 rerun T7/A): a spliced list has no stand-in row left, so a
second run on it stops. Without -o it writes <records>.spliced.json next to the input; -o equal to the input is
refused (exit 2). Run to_update_set.py on the spliced file.
v1.5 (rerun T7/A): the tool prints the number of rows it wrote (`wrote <out>: <n> rows`). Quote that number; the
splice fills the stand-in row, so the page is not one more row (CHK-017).

The record list holds one stand-in page row that says where the copy goes:
  {"table": "sys_ux_macroponent", "sys_id": "<new 32 hex>", "copy_from_export": true,
   "fields": {"name": "<My Workspace> Record Default"}}
--export reads every form that xml_to_records.py reads: "Export > XML" of the page in its list (a plain `<unload>`
file), an update set file, or a Fluent build output folder (`dist/app/update/`).

What the tool does:
  * copies every field of the exported page row into the stand-in row, except the metadata fields, `sys_policy`
    and `sys_tags`; keeps the stand-in sys_id and name; writes `category` page, the Page Template `extends`,
    and `schema_version` 1.0.0 when the export has it empty (the record page of Workspace() has it empty);
  * copies the page's own client script rows (`sys_ux_client_script` with `macroponent` = the old page) when the
    export holds them, under new sys_ids, and changes every reference in the page JSON (SCR-006!);
  * stops when the page JSON names its own old sys_id (relay events `..._RELAY_<old page>`): a copy needs new
    relay rows (EVT-002!), which this tool does not make;
  * stops when the page names a handler client script that is not in the export;
  * marks the row "copied_page": true, so that to_update_set.py and the checks treat its stock forms as notes;
  * lists the other sys_ids the page names: they must exist on the target (they do when the page came from the
    same instance).
Exit code 0 when the copy was made, 2 when it stopped.
"""
import argparse, json, os, re, sys
sys.dont_write_bytecode = True  # leave no __pycache__ in the prompt folder
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import uiblib as U

DROP = U.META | {"sys_policy", "sys_tags", "sys_domain", "sys_domain_path"}
HEX_IN = re.compile(r"(?<![0-9a-f])[0-9a-f]{32}(?![0-9a-f])")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("records")
    ap.add_argument("--export", required=True)
    ap.add_argument("--source-sys-id")
    ap.add_argument("--into")
    ap.add_argument("-o", "--out")
    a = ap.parse_args()
    out = a.out or (a.records[:-5] if a.records.endswith(".json") else a.records) + ".spliced.json"
    if os.path.abspath(out) == os.path.abspath(a.records):
        print(f"STOP: -o names the input file {a.records}. Write the spliced list to a new file "
              "(for example -o records.spliced.json): a spliced list has no stand-in row, so a second run on it stops.")
        sys.exit(2)
    rows = json.load(open(a.records, encoding="utf-8"))
    exp, form = U.any_to_records(a.export)
    pages = [r for r in exp if r["table"] == "sys_ux_macroponent"
             and U.field_text(r["fields"].get("category", "page")) in ("page", "")]
    if a.source_sys_id:
        pages = [r for r in pages if r["sys_id"] == a.source_sys_id]
    if len(pages) != 1:
        print(f"STOP: found {len(pages)} page rows in the export ({form}); pass --source-sys-id")
        sys.exit(2)
    src = pages[0]
    old = src["sys_id"]
    if a.into:
        tgt = [r for r in rows if r.get("sys_id") == a.into]
    else:
        tgt = [r for r in rows if r.get("copy_from_export")]
    if len(tgt) != 1:
        print("STOP: the record list needs exactly one stand-in row (\"copy_from_export\": true, or --into <sys_id>)")
        sys.exit(2)
    tgt = tgt[0]
    new = tgt["sys_id"]
    fields = {k: U.ref_value(v) for k, v in src["fields"].items() if k not in DROP}
    blob = json.dumps(fields)
    if old in blob:
        print(f"STOP: the exported page names its own sys_id {old} (relay events, EVT-002!). A copy needs new "
              "sys_ux_event relay rows and screen mappings; this tool does not make them. Take a page without relays, "
              "or write the relay rows yourself (Section 3.7) and replace the id by hand.")
        sys.exit(2)
    # handler client scripts of the page (CLIENT_SCRIPT targets) must come along under new ids (SCR-006!)
    handler_ids = set(re.findall(r'\\"clientScript\\":\s*\{[^{}]*?\\"sysId\\":\s*\\"([0-9a-f]{32})', blob))
    handler_ids |= set(re.findall(r'"clientScript":\s*\{[^{}]*?"sysId":\s*"([0-9a-f]{32})', blob))
    scripts = {r["sys_id"]: r for r in exp if r["table"] == "sys_ux_client_script"
               and U.ref_value(r["fields"].get("macroponent", "")) == old}
    missing = sorted(h for h in handler_ids if h not in scripts)
    if missing:
        print("STOP: the page runs handler client scripts that are not in the export: " + ", ".join(missing)
              + ". Export the page's sys_ux_client_script rows too (query macroponent=" + old + ").")
        sys.exit(2)
    idmap = {sid: U.sid() for sid in scripts}
    def remap(v):
        if isinstance(v, str):
            return HEX_IN.sub(lambda m: idmap.get(m.group(0), m.group(0)), v)
        return v
    fields = {k: remap(v) for k, v in fields.items()}
    fields["name"] = U.field_text(tgt["fields"].get("name", "")) or U.field_text(fields.get("name", ""))
    fields["description"] = U.field_text(tgt["fields"].get("description", ""))
    if fields["description"].startswith("REPLACE"):
        fields["description"] = ""
    fields["category"] = "page"
    fields["extends"] = U.PAGE_TEMPLATE
    if not U.field_text(fields.get("schema_version", "")):
        fields["schema_version"] = "1.0.0"
    tgt["fields"] = fields
    tgt.pop("copy_from_export", None)
    tgt["copied_page"] = True
    for sid, r in scripts.items():
        f = {k: remap(U.ref_value(v)) for k, v in r["fields"].items() if k not in DROP}
        f["macroponent"] = new
        rows.append(dict(table="sys_ux_client_script", sys_id=idmap[sid], fields=f))
    named = sorted(set(HEX_IN.findall(json.dumps(fields))) - {new, U.PAGE_TEMPLATE} - set(idmap.values()))
    json.dump(rows, open(out, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(f"copied page {old} -> {new} ({fields['name']}) from {form}; {len(scripts)} client script row(s) copied "
          f"under new sys_ids; wrote {out}")
    print(f"wrote {out}: {len(rows)} rows (the stand-in row is now the page; quote this number, CHK-017)")
    print(f"the page names {len(named)} other sys_ids; each must exist on the target (true when the page came from "
          "the same instance):")
    for x in named:
        print("   ", x)
    sys.exit(0)


if __name__ == "__main__":
    main()
