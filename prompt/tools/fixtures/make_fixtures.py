#!/usr/bin/env python3
"""Make the self-test fixtures from tested files under tests/uibt (no instance access). Deterministic.

  python3 -I prompt/tools/fixtures/make_fixtures.py

good/  page_setc.json            set C page (UIBT-23 "UIBM Gen C") in the page-object form of check_page.py
       t23x_records.json         record list of tests/uibt/UIBT-23-XML/out/uibm-t23x.xml (xml_to_records)
       escapes_records.json      one client script whose text holds a backslash, ${, a backtick, quotes, < > &
readback_good/                   rows of uibm-t23x read back after the commit (UIBT-23-XML/rows-after-commit.json)
readback_bad/                    the same with the client script row removed and the page layout changed
       v110_records.json         one app with the right form for every check that v1.10 added (CP45 to CP58), and a
                                 controller row, a dock, and one page in two collections
bad/   page_*.json               broken copies of page_setc.json, one fault each
       v110_*.json               broken copies of good/v110_records.json, one fault each
       us_*.xml                  broken copies of tested update set files, one fault each
"""
import copy, hashlib, json, os, re, sys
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


# ---- v1.10: one app with the right forms, and one broken copy per new check ----
def hid(name):
    return hashlib.md5(("uibt v1.10 fixture " + name).encode()).hexdigest()


def lit(v):
    return {"type": "JSON_LITERAL", "value": v}


def words(message):
    return {"type": "TRANSLATION_LITERAL", "value": {"code": None, "comment": "", "message": message}}


def bind(kind, *address, **more):
    return {"type": kind, "binding": dict(address=list(address), **more)}


def concat(*values):
    return {"type": "CLIENT_TRANSFORM", "transform": {"operator": "CONCAT", "operands": {"type": "LIST_CONTAINER", "container": list(values)}}}


def node(eid, comp, pv=None, **more):
    return dict(dict(definition={"id": comp, "type": "MACROPONENT"}, elementId=eid, elementLabel=eid.replace("_", " ").capitalize(),
                     eventMappings=[], isHidden=lit(None), preset=None, propertyValues=pv or {}, slot=None, styles=None), **more)


def inside(children, styles):
    return {"overrides": {"composition": children, "layout": {"default": {"children": None, "items": [
        {"element_id": c["elementId"], "styles": {}} for c in children], "root": None, "rules": None, "styles": styles, "type": "flex"},
        "version": "3.1.0"}}}


def heard(api_name, *targets):
    return {"eventMappingId": targets[0]["targetId"].rsplit("_", 1)[0], "isConfiguration": False, "offRowStorageId": None, "sourceEventApiName": api_name,
            "sourceEventCorrelationId": None, "sourceEventDefinition": {"apiName": api_name, "id": None, "type": "UXEVENT"}, "sourceEventSysId": None,
            "targets": list(targets)}


def run(script, target_id):
    return {"broker": None, "clientScript": {"payload": lit({}), "sysId": hid(script)}, "conditional": None, "declarativeAction": None,
            "event": None, "operation": None, "targetId": target_id, "type": "CLIENT_SCRIPT"}


HEADING, BUTTON, CONTAINER = "1f6e0643eca7a637e36bd7833549ec9e", "d37ce8abca89d02905fed903c8e34d8e", "d356d14b6e293a3020a244b63d278d8f"
STYLIZED, AUDIO = "4335ba6dca80378f7ba7a67cd6667bec", "48058b886ca5dc3a5cb3f5de8bc2f40c"
INPUT, TEXTAREA = "bb0f92e8d7eff1590624bfe69d316f23", "d667a5e769598b2e5c6e92ebe73394f6"
SCREEN_PROP = {"name": "screen", "label": "screen", "description": None, "readOnly": False, "fieldType": "json", "mandatory": False,
               "defaultValue": None, "valueType": "string", "typeMetadata": None, "selectable": False}
SCRIPTS = {"start": """function handler({api, event, helpers, imports}) {
    // no window.setTimeout and no document here: these words stand in a comment
    imports['global.uibt_counter'](api, helpers).start();
}
""", "active": """function handler({api, event, helpers, imports}) {
    const { name, value } = event.payload || {};
    if (name === 'screen' && value && value.isActive === false) helpers.timing.clearTimeout(api.state.timer);
}
"""}
INCLUDE = """function include({ imports }, api, helpers) {
    const fetch = () => { 'use strict'; return api.data.look_up_records_1.refresh(); };
    const tick = () => {
        api.setState('count', ({ currentValue }) => currentValue + 1);
        if (/document.|'/.test(`${api.context.props.kind} fetch(`)) fetch();
        api.setState('timer', () => helpers.timing.setTimeout(tick, 1000));
    };
    return { start: tick };
}
"""


def v110_page(name, comp, **more):
    f = dict(name=name, category="page", extends=U.PAGE_TEMPLATE, schema_version="1.0.0", props=[], bundles=[], data=[], state_properties=[],
             internal_event_mappings={}, keyboard_shortcuts={}, style_config={}, required_translations=[], form_factors={
                 "custom_ff_1": {"max-width": 640, "reference": "macroponent"}}, composition=comp, layout={"default": {
                     "children": None, "items": [{"element_id": n["elementId"], "styles": {}} for n in comp if "hoistedContent" not in n],
                     "root": None, "rules": None, "styles": {"flex-direction": "column"}, "type": "flex"}, "version": "3.1.0"})
    return dict(table="sys_ux_macroponent", sys_id=hid(name), fields=dict(f, **more))


def v110_screen(name, page, group, parent):
    return dict(table="sys_ux_screen", sys_id=hid(name), fields=dict(name=name, macroponent=hid(page), screen_type=hid(group),
                parent_macroponent=parent, event_mappings=[], macroponent_config={}))


def v110_fields():
    """A required Input and a required Textarea in the form that worked (PV110-PROBE); each one fills a client state."""
    out = []
    for eid, comp, api, label in (("subject", INPUT, "sn_input.NOW_INPUT", "Subject"), ("details", TEXTAREA, "sn_textarea.NOW_TEXTAREA", "Details")):
        put = {"broker": None, "clientScript": None, "conditional": None, "declarativeAction": None, "operation": None,
               "targetId": eid + "_value_set_1", "type": "EVENT", "event": {
                   "apiName": "sn_uxf.MACROPONENT_STATE_UPDATE_REQUESTED", "sysId": "32408b42ff7a10109046e490703bf176", "payload": {
                       "type": "MAP_CONTAINER", "container": {"propName": lit(eid), "value": bind("EVENT_PAYLOAD_BINDING", "value")}}}}
        out.append(node(eid, comp, {"label": words(label), "required": lit(True), "manageInvalid": lit(True), "invalid": lit(False),
                                    "value": bind("STATE_BINDING", eid)}, eventMappings=[heard(api + "#VALUE_SET", put)]))
    return out


def v110_records(setc_data):
    title = node("title", HEADING, {"level": lit("1"), "size": {"type": "CLIENT_RESPONSIVE_QUERY", "value": {
        "default": lit("md"), "queries": [{"queryId": "custom_ff_1", "value": lit("sm")}]}},
        "label": concat(lit("Newest: "), bind("DATA_OUTPUT_BINDING", "look_up_records_1", "results", 0, "number", "displayValue"),
                        lit(", place "), bind("STATE_BINDING", "place", "name"))}, preset={"id": hid("preset")})
    start = node("start", BUTTON, {"label": words("Start")}, eventMappings=[{
        "eventMappingId": "start_clicked", "isConfiguration": False, "offRowStorageId": None, "sourceEventApiName": "sn_button.NOW_BUTTON#CLICKED",
        "sourceEventCorrelationId": None, "sourceEventDefinition": {"apiName": "sn_button.NOW_BUTTON#CLICKED", "id": None, "type": "UXEVENT"},
        "sourceEventSysId": None, "targets": [run("start", "start_clicked_1")]}])
    hint = node("hint", STYLIZED, {"tag": lit("p"), "text": words("Start"), "css": lit("p { margin: 0; } @keyframes a { to { opacity: 0; } } :host { flex: 1; }")})
    sound = node("sound", AUDIO, {"sources": lit(["data:audio/wav;base64,UklGRg=="]), "autoplay": lit(True)},
                 eventMappings=[heard("sn_audio_player.SN_AUDIO_PLAYER#ENDED", run("active", "sound_ended_1"))])
    row = node("row", CONTAINER, styles={"default": {"padding": "8px"}}, **inside([title, start, hint, sound, *v110_fields()], {
        "flex-direction": "row", "gap": "16px", "align-items": "center"}))
    menu = node("menu", "9c14401e25035251d5ea66326d73bdfb", preset={"id": "259c0fea9323ce154fa0d7f25995808e", "controllerElementId": "list_ctrl"})
    dock = node("dock_1", CONTAINER, hoistedContent={"id": "zoneThreeHoistTarget", "position": "windowManager", "type": "INJECTION_POINT_SOURCE"},
                **inside([node("dock_title", HEADING, {"level": lit("2"), "label": words("Notes")})], {"flex-direction": "column"}))
    ctrl = {"definition": {"id": "5865e308432021105571609dc7b8f23b", "type": "CONTROLLER"}, "elementId": "list_ctrl", "elementLabel": "List controller",
            "eventMappings": [], "inputValues": {}, "readEvaluationMode": "EAGER"}
    states = [dict(description=None, fieldType=t, initialValue=lit(v), label=n, name=n, shape="", valueType=t)
              for n, t, v in (("count", "number", 0), ("timer", "number", 0), ("place", "json", {"name": "Desk"}), ("subject", "string", ""), ("details", "string", ""))]
    part = lambda n: [node("part_title", HEADING, {"level": lit("2"), "label": lit(n)})]
    script = lambda n, text: dict(table="sys_ux_client_script", sys_id=hid(n), fields=dict(name=n, macroponent=hid("home"), type="default",
                target="macroponent", script_api_version="2.0.0", required_translations=[], includes=hid("counter") if n == "start" else "", script=text))
    return [
        v110_page("home", [row, menu, dock], props=[SCREEN_PROP], data=setc_data + [ctrl], state_properties=states,
                  required_translations=[{"message": m, "comment": ""} for m in ("Start", "Notes", "Subject", "Details")],
                  internal_event_mappings={"MACROPONENT_PROPERTY_CHANGED": [run("active", "page_changed_1")]},
                  keyboard_shortcuts={hid("shortcut"): [run("start", "page_shortcut_1")]}),
        script("start", SCRIPTS["start"]), script("active", SCRIPTS["active"]),
        dict(table="sys_ux_client_script_include", sys_id=hid("counter"), fields=dict(name="uibt_counter", api_name="global.uibt_counter",
             includes="", script_api_version="2.0.0", required_translations=[], script=INCLUDE)),
        dict(table="sys_ux_component_preset", sys_id=hid("preset"), fields=dict(name="Title", component=HEADING, controller="", allow_extended_component="false")),
        v110_page("part a", part("A")), v110_page("part b", part("B")), v110_page("shared part", part("Shared")),
        dict(table="sys_ux_macroponent", sys_id=hid("own controller"), fields=dict(name="Own controller", category="controller", composition=[], layout={},
             data=[], props=[], state_properties=[], internal_event_mappings={})),
        v110_screen("home default", "home", "group home", U.SHELL_WORKSPACE),
        v110_screen("part a default", "part a", "group parts", hid("home")), v110_screen("part b default", "part b", "group parts", hid("other")),
        v110_screen("shared 1", "shared part", "group one", hid("home")), v110_screen("shared 2", "shared part", "group two", hid("other")),
    ]


def v110_bad(good):
    """{name: record list} with one fault each."""
    out = {}

    def add(name, change):
        d = copy.deepcopy(good)
        change({r["fields"]["name"]: r["fields"] for r in d}, d)
        out[name] = d
    kids = lambda f: f["home"]["composition"][0]["overrides"]["composition"]

    def query(f, d):
        v = kids(f)[0]["propertyValues"]["size"]
        v.update(v.pop("value"))
    add("responsive_no_value", query)
    add("two_parents", lambda f, d: d.append(v110_screen("part a second", "part a", "group parts", hid("other"))))
    add("bare_timer", lambda f, d: f["start"].update(script=f["start"]["script"].replace(
        "    imports", "    setTimeout(() => document.title, 100);\n    imports")))
    add("old_state", lambda f, d: f["uibt_counter"].update(script=INCLUDE.replace("({ currentValue }) => currentValue + 1", "api.state.count + 1")))
    add("old_state_inline", lambda f, d: f["active"].update(script=f["active"]["script"].replace(
        "helpers.timing.clearTimeout(api.state.timer)", "helpers.timing.setTimeout(() => helpers.focus(api.state.next), 100)")))
    add("container_gap", lambda f, d: f["home"]["composition"][0]["styles"]["default"].update({"gap": "24px", "flex-wrap": "wrap"}))
    add("shortcut_only", lambda f, d: kids(f)[1].update(eventMappings=[]))
    add("timer_no_handler", lambda f, d: f["home"].update(internal_event_mappings={}))
    add("timer_no_screen_prop", lambda f, d: f["home"].update(props=[]))
    add("preset_of_other", lambda f, d: f["Title"].update(component=BUTTON))
    add("preset_list_menu", lambda f, d: f["home"]["composition"][1]["definition"].update(id="d5119191a4d27b765b12d0b563e00ee6"))
    add("concat_field", lambda f, d: kids(f)[0]["propertyValues"]["label"]["transform"]["operands"]["container"][1]["binding"]["address"].pop())
    add("concat_state", lambda f, d: kids(f)[0]["propertyValues"]["label"]["transform"]["operands"]["container"][3]["binding"]["address"].pop())
    add("dock_no_hoist", lambda f, d: f["home"]["composition"][2].pop("hoistedContent"))

    def root_child(f, d):
        kids(f)[0].update(elementId="root")
        f["home"]["composition"][0]["overrides"]["layout"]["default"]["items"][0].update(element_id="root")

    def root_data(f, d):
        f["home"]["data"][-1].update(elementId="root")
        f["home"]["composition"][1]["preset"].update(controllerElementId="root")

    def second_player(f, d):
        kids(f).append(node("sound_2", AUDIO, {"sources": lit([])}))
        f["home"]["composition"][0]["overrides"]["layout"]["default"]["items"].append({"element_id": "sound_2", "styles": {}})
    add("root_child", root_child)
    add("root_data", root_data)
    add("root_conditional", lambda f, d: kids(f)[3].update(conditionals=[{"item": node("root", HEADING, {"level": lit("2"), "label": lit("A")})}]))
    add("strict_include", lambda f, d: f["uibt_counter"].update(script=INCLUDE.replace("helpers) {", "helpers) {\n    'use strict';")))
    add("strict_handler", lambda f, d: f["active"].update(script=f["active"]["script"].replace("imports}) {", 'imports}) { // strict\n    "use strict"')))
    add("audio_two_sources", lambda f, d: kids(f)[3]["propertyValues"]["sources"]["value"].append("/other.wav"))
    add("audio_two_players", second_player)
    add("required_input", lambda f, d: [kids(f)[4]["propertyValues"].pop(k) for k in ("manageInvalid", "invalid")])
    add("required_textarea", lambda f, d: kids(f)[5]["propertyValues"]["manageInvalid"].update(value=False))
    for name, css in (("host", ":host { flex: 1; }"), ("keyframes", "/* p first */ @keyframes a { to { opacity: 0; } }"), ("media", "@media print { p { margin: 0; } }")):
        add("css_" + name, lambda f, d: kids(f)[2]["propertyValues"]["css"].update(value=css + " p { margin: 0; }"))
    return out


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
    good = v110_records(json.loads(page["page"]["data"]))
    w(os.path.join(HERE, "good", "v110_records.json"), good)
    for name, recs in v110_bad(good).items():
        w(os.path.join(HERE, "bad", f"v110_{name}.json"), recs)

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
