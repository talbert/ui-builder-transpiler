#!/usr/bin/env python3
"""Make the self-test fixtures from tested files under tests/uibt (no instance access). Deterministic.

  python3 -I prompt/tools/fixtures/make_fixtures.py

good/  page_setc.json            set C page (UIBT-23 "UIBM Gen C") in the page-object form of check_page.py
       t23x_records.json         record list of tests/uibt/UIBT-23-XML/out/uibm-t23x.xml (xml_to_records)
       escapes_records.json      one client script whose text holds a backslash, ${, a backtick, quotes, < > &
readback_good/                   rows of uibm-t23x read back after the commit (UIBT-23-XML/rows-after-commit.json)
readback_bad/                    the same with the client script row removed and the page layout changed
bad/   page_*.json               broken copies of page_setc.json, one fault each
       us_*.xml                  broken copies of tested update set files, one fault each
"""
import copy, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.dirname(HERE)
ROOT = os.path.abspath(os.path.join(TOOLS, "..", ".."))
sys.path.insert(0, TOOLS)
import uiblib as U
import to_update_set as T

UIBT = os.path.join(ROOT, "tests", "uibt")
STAMP = "2026-11-29 12:00:00"


def w(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if isinstance(obj, str):
        open(path, "w", encoding="utf-8").write(obj)
    else:
        json.dump(obj, open(path, "w", encoding="utf-8"), indent=1)


def page_variant(base, fn):
    d = copy.deepcopy(base)
    mp = d["page"]
    parsed = {k: json.loads(mp[k]) for k in ("composition", "layout", "data") if mp.get(k)}
    fn(d, parsed)
    for k, v in parsed.items():
        mp[k] = json.dumps(v, indent=4)
    return d


def main():
    src = json.load(open(os.path.join(UIBT, "UIBT-23-XML", "rows-source-gen-c.json")))
    page = dict(page=src["sys_ux_macroponent"][0], screen=src["sys_ux_screen"][0],
                client_scripts=src["sys_ux_client_script"], scope="global")
    w(os.path.join(HERE, "good", "page_setc.json"), page)
    # ---- bad pages ----
    def no_em(d, p):
        del p["composition"][0]["eventMappings"]

    def dup_id(d, p):
        child = copy.deepcopy(p["composition"][0])
        p["composition"][1]["overrides"] = {"composition": [child]}       # a child under the button, same elementId

    def flat_styles(d, p):
        p["composition"][0]["styles"] = {"color": "red"}

    def not_in_layout(d, p):
        p["layout"]["default"]["items"] = p["layout"]["default"]["items"][:1]

    def no_script(d, p):
        d["client_scripts"] = []

    def bad_query(d, p):
        p["layout"]["queries"][0]["queryId"] = "custom_ff_9"

    def relay(d, p):
        ev = {"apiName": "global.MODAL_SELECTED_RELAY_" + d["page"]["sys_id"], "sysId": "0123456789abcdef0123456789abcdef",
              "payload": {"type": "JSON_LITERAL", "value": {}}}
        p["composition"][1]["eventMappings"][0]["targets"].append(
            {"broker": None, "clientScript": None, "conditional": None, "declarativeAction": None, "event": ev,
             "operation": None, "targetId": "t_relay", "type": "EVENT"})

    def named_slot(d, p):
        inp = {"definition": {"id": "bb0f92e8d7eff1590624bfe69d316f23", "type": "MACROPONENT"}, "elementId": "input_1",
               "elementLabel": "Input 1", "eventMappings": [], "isHidden": {"type": "JSON_LITERAL", "value": None},
               "preset": None, "propertyValues": {}, "slot": None, "styles": None,
               "overrides": {"composition": [dict(copy.deepcopy(p["composition"][0]), elementId="heading_2", slot="start")],
                             "layout": {"default": {"items": [{"element_id": "heading_2", "styles": {}}], "type": "flex"}}}}
        p["composition"].append(inp)
        p["layout"]["default"]["items"].append({"element_id": "input_1", "styles": {}})

    def bad_json(d, p):
        d["page"]["state_properties"] = d["page"]["state_properties"][:-3]

    def eager_write(d, p):
        p["data"][0]["definition"]["id"] = "beda4252770300108d070d74c810618f"   # Create Record, still EAGER

    def placeholder(d, p):
        p["composition"][1]["propertyValues"]["label"]["value"]["message"] = "Count ${n}"

    for name, fn in [("no_eventmappings", no_em), ("dup_elementid", dup_id), ("flat_styles", flat_styles),
                     ("root_not_in_layout", not_in_layout), ("client_script_missing", no_script),
                     ("query_not_in_form_factors", bad_query), ("relay_not_dispatched", relay),
                     ("named_slot_layout", named_slot), ("bad_json", bad_json), ("eager_write", eager_write),
                     ("translation_placeholder", placeholder)]:
        w(os.path.join(HERE, "bad", f"page_{name}.json"), page_variant(page, fn))

    # ---- record lists ----
    t23 = os.path.join(UIBT, "UIBT-23-XML", "out", "uibm-t23x.xml")
    recs = U.update_set_to_records(t23)
    w(os.path.join(HERE, "good", "t23x_records.json"), recs)
    esc = [dict(table="sys_ux_client_script", sys_id="5f1c0d2b8a7e4c3b9d6e1f2a3b4c5d6e", fields=dict(
        name="Escape probe", macroponent="7c381e4468390c5214ad48a8c5d47c70", type="default", target="macroponent",
        script_api_version="2.0.0", includes="", required_translations="[]",
        script="function handler({api, event, helpers, imports}) {\n    const re = /\\d+\\s/;\n    const t = `${api.state.x}`;\n"
               "    api.setState('msg', \"it's <b>&amp;</b> \" + re.source + '\\\\' + t);\n}"))]
    w(os.path.join(HERE, "good", "escapes_records.json"), esc)

    # ---- read-back ----
    after = json.load(open(os.path.join(UIBT, "UIBT-23-XML", "rows-after-commit.json")))
    for t, rows in after.items():
        w(os.path.join(HERE, "readback_good", t + ".json"), {"ok": True, "hasMore": False, "records": rows})
        rows2 = copy.deepcopy(rows)
        if t == "sys_ux_client_script":
            rows2 = []
        if t == "sys_ux_macroponent":
            lay = json.loads(rows2[0]["layout"])
            lay["default"]["items"].reverse()
            rows2[0]["layout"] = json.dumps(lay)
        w(os.path.join(HERE, "readback_bad", t + ".json"), {"ok": True, "hasMore": False, "records": rows2})
    # ACL rows were not part of that read; record the tested ACL pair as read back by its own values
    acl = [r for r in recs if r["table"].startswith("sys_security_acl")]
    for t in ("sys_security_acl", "sys_security_acl_role"):
        rows = [dict({k: U.ref_value(v) for k, v in r["fields"].items()}, sys_id=r["sys_id"], sys_class_name=t)
                for r in acl if r["table"] == t]
        w(os.path.join(HERE, "readback_good", t + ".json"), {"ok": True, "records": rows})
        w(os.path.join(HERE, "readback_bad", t + ".json"), {"ok": True, "records": rows})

    # ---- bad update sets ----
    def xml_from(records, name, scope=None):
        _, x, _ = T.build(records, name, scope or dict(U.SCOPE_GLOBAL), stamp=STAMP)
        return x
    r1 = copy.deepcopy(recs)
    for r in r1:
        if r["table"] == "sys_ux_app_config":
            r["fields"]["landing_path"] = "/now/uibm-t23x/home"
    w(os.path.join(HERE, "bad", "us_landing_full_path.xml"), xml_from(r1, "bad landing_path"))
    xscope = dict(id="6388e0404f5e45199962da3ba184869c", name="UIBM Scope Test A", scope="x_906694_uibm_a", version="0.0.1")
    w(os.path.join(HERE, "bad", "us_route_acl_now_in_x_scope.xml"), xml_from(copy.deepcopy(recs), "bad ACL name form", xscope))
    r3 = [r for r in copy.deepcopy(recs) if r["table"] != "sys_security_acl_role"]
    w(os.path.join(HERE, "bad", "us_route_acl_no_role.xml"), xml_from(r3, "bad ACL without role"))
    r4 = copy.deepcopy(recs)
    for r in r4:
        if r["table"] == "sys_security_acl":
            del r["fields"]["decision_type"]
            del r["fields"]["admin_overrides"]
    w(os.path.join(HERE, "bad", "us_acl_no_decision_type.xml"), xml_from(r4, "bad ACL fields"))
    p = U.update_set_to_records(os.path.join(UIBT, "UIBT-114", "out", "uibm-t114p.xml"))
    for r in p:
        if r["table"] == "sys_declarative_action_assignment":
            r["fields"]["specificity"] = ""
    w(os.path.join(HERE, "bad", "us_empty_specificity.xml"), xml_from(p, "bad specificity"))
    x = open(t23, encoding="utf-8").read()
    names = re.findall(r"<name>(sys_ux_screen_type_[0-9a-f]{32})</name>", x)
    w(os.path.join(HERE, "bad", "us_name_not_table_sysid.xml"), x.replace(names[0], names[0][:-4] + "beef", 1))
    w(os.path.join(HERE, "bad", "us_not_well_formed.xml"), x[: len(x) // 2])
    r5 = copy.deepcopy(recs)
    for r in r5:
        if r["table"] == "sys_ux_macroponent":
            r["fields"]["sys_policy"] = "read"
            r.pop("omit", None)
    xx = xml_from(r5, "bad sys_policy").replace("&lt;sys_policy/&gt;&lt;sys_scope", "&lt;sys_policy/&gt;&lt;sys_scope")
    # the writer always writes sys_policy empty; put the value in by text, as a model might
    i = xx.find("sys_ux_macroponent action=")
    j = xx.find("&lt;sys_policy/&gt;", i)
    xx = xx[:j] + "&lt;sys_policy&gt;read&lt;/sys_policy&gt;" + xx[j + len("&lt;sys_policy/&gt;"):]
    w(os.path.join(HERE, "bad", "us_sys_policy_read.xml"), xx)
    print("fixtures written under", HERE)


if __name__ == "__main__":
    main()
