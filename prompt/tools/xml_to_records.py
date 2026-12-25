#!/usr/bin/env python3
"""xml_to_records.py: read an XML file back into the JSON record list that to_update_set.py and to_fluent.py take.
Use it to change an existing exported page (keep the sys_ids, then use --previous) and for the round-trip self-test.

Usage:
  python3 -I prompt/tools/xml_to_records.py <file.xml | folder> [-o records.json] [--plain]

It reads three forms (v1.1):
  * an update set file (`<unload>` with `sys_update_xml` rows);
  * a plain record export: "Export > XML" of a list or form (`<unload>` with record elements such as
    `<sys_ux_macroponent action="INSERT_OR_UPDATE">`), for example the record page of a workspace (Section 4.5);
  * a Fluent build output: one `dist/app/update/<table>_<sys_id>.xml` file, or the folder `dist/app/update/`
    (so a Fluent source can be checked with check_page.py after `now-sdk build`, issue G38).

--plain: write reference fields as plain sys_id text (drop display_value and other attributes) and leave out the
writer hints (sys_name, target_name, table_field, translated); this is the short form a model writes.
Prints the scope of the set, for the --scope options of to_update_set.py.
"""
import argparse, json, os, sys
sys.dont_write_bytecode = True  # leave no __pycache__ in the prompt folder
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import uiblib as U


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file")
    ap.add_argument("-o", "--out")
    ap.add_argument("--plain", action="store_true")
    a = ap.parse_args()
    recs, form = U.any_to_records(a.file)
    if a.plain:
        recs = [dict(table=r["table"], sys_id=r["sys_id"], fields={k: U.ref_value(v) for k, v in r["fields"].items()})
                for r in recs]
    txt = json.dumps(recs, indent=1, ensure_ascii=False)
    if a.out:
        open(a.out, "w", encoding="utf-8").write(txt)
    else:
        print(txt)
    if form != "update set":
        print(f"# {len(recs)} records read from {form} (no update set wrapper, no update_guid)", file=sys.stderr)
        return
    us = U.read_update_set(a.file)
    s = us["sets"][0] if us["sets"] else {}
    print(f"# {len(recs)} records; set `{s.get('name', '')}`, application {s.get('application', '')} "
          f"({s.get('application_name', '')}), scope {s.get('application_scope', '')}, "
          f"version {s.get('application_version', '')}", file=sys.stderr)


if __name__ == "__main__":
    main()
