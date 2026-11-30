#!/usr/bin/env python3
"""Shared code of the transpiler tools (prompt/tools). Python 3 standard library only, no network.

The update set writer is a port of the wrapper code that worked on the instance:
tests/import/gen.py (class Gen, method record and xml), tests/uibt/_J-backlog1/jlib.py (JGen) and
tests/uibt/_K-backlog2/klib.py (tails, type labels). Field order, escaping, metadata fields, the
sys_translated_text tail, the Java string hash and the wrapper fields are kept exactly.

The JSON record list (the one form a model writes):
  [ {"table": "sys_ux_macroponent", "sys_id": "<32 hex>", "fields": {...}}, ... ]
Optional keys per record: "sys_name", "target_name", "table_field" (the <table> element of sys_update_xml),
"translated" (true/false: write the sys_translated_text tail), "payload_tail" (raw XML put before
</record_update>), "update_guid" (keep the guid of an earlier file).
Field values: a string; true/false; a number; a JSON object or list for a JSON field (written as indented
JSON text); or a reference object {"value": "<sys_id>", "display_value": "...", ...} whose other keys become
XML attributes.
"""
import json, re, secrets, time
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape

# ---- platform constants (monograph ch18 18.5; ledger ID-001, ID-002) ----
PAGE_TEMPLATE = "19be392623033300f4b4c50947bf65ba"
SHELL_WORKSPACE = "c276387cc331101080d6d3658940ddd2"
PARENT_APP_UNIFIED = "c86a62e2c7022010099a308dc7c26022"
ACL_UX_ROUTE = "b9eb8a1b873303002941b53046cb1234"
ACL_UX_BROKER = "6d9c40e9531210101cb3ddeeff7b12f6"
ACL_UX_PAGE = "b9eb8a1b873303002941b53046cb0b18"
ROLE_CANVAS = "8536f54bc713330072b211d4d8c26080"
ACL_TYPE_NAMES = {ACL_UX_ROUTE: "ux_route", ACL_UX_BROKER: "ux_data_broker", ACL_UX_PAGE: "ux_page"}
KNOWN_ROLES = {ROLE_CANVAS: "canvas_user"}
# stock data resources that write (monograph ch05 5.7.4; ledger DATA-009, DATA-015)
MUTATING_STOCK_BROKERS = {
    "beda4252770300108d070d74c810618f": "Create Record", "9b4b978353211010cbc2ddeeff7b1245": "Update Record",
    "00cd9b8353211010cbc2ddeeff7b1205": "Delete Record", "43f97dd2770300108d070d74c81061c2": "Update Multiple Records",
    "f97b8252770300108d070d74c81061a9": "Delete Multiple Records"}

# sys_update_xml.type per table (gen.py TYPE + jlib + klib type-labels.json)
TYPE = {
    "sys_ux_app_config": "UX App Configuration", "sys_ux_page_registry": "UX Application",
    "sys_security_acl": "Access Control", "sys_security_acl_role": "Access Roles",
    "sys_ux_page_property": "UX Page Property", "sys_ux_screen_type": "UX Screen Collection",
    "sys_ux_app_route": "UX App Route", "sys_ux_macroponent": "UX Macroponent Definition",
    "sys_ux_screen": "UX Screen", "sys_ux_data_broker_transform": "Data Broker Server Script",
    "sys_ux_client_script": "UX Client Script", "sys_uib_screen_test_values": "UIB Test Values",
    "sys_ux_applicability": "Audience", "sys_user_role": "Role",
    "par_dashboard": "Par Dashboard", "par_dashboard_tab": "Par Dashboard Tab",
    "par_dashboard_canvas": "PAR Dashboard Page Canvas", "par_dashboard_widget": "Par Dashboard Widget",
    "par_dashboard_visibility": "Par Dashboard Visibility", "par_dashboard_permission": "Par Dashboard Permission",
    "sys_ux_event": "UX Event", "sys_declarative_action_payload_definition": "Action Payload Definition",
    "sys_declarative_action_assignment": "Action Assignment",
    "sys_ux_m2m_action_assignment_action_config": "M2m Action Assig Ux Action Config",
    "sys_ux_addon_event_mapping": "UX Add-on Event Mapping", "sys_ux_composite_data": "EVAM Definition",
    "sys_ux_composite_datasource": "EVAM Datasource", "sys_ux_composite_data_m2m_datasource": "EVAM Datasource M2M",
    "sys_ux_composite_data_template": "View Template",
    "sys_ux_composite_data_template_predicate_bundle": "EVAM View Config Bundle",
    "sys_ux_composite_data_template_predicate": "EVAM View Config",
    "sys_ux_composite_data_m2m_predicate_bundle": "EVAM View Config Bundle M2M",
    "sys_ux_theme": "UX Theme", "sys_ux_theme_asset": "UX Theme Asset", "sys_ux_theme_m2m_asset": "UX Theme Assets",
    "m2m_app_config_theme": "UX App Theme", "sys_declarative_action_group": "Declarative Action Group",
    "sys_ux_form_action": "UX Form Actions", "sys_ux_form_action_layout_item": "UX Form Actions Layout Item",
    "sys_ux_m2m_action_layout_item": "Sys Ux M2m Action Layout Item",
    "sys_declarative_action_payload_field": "Action Payload Field",
    "sys_declarative_action_payload_mapping": "Action Payload Mapping",
    "sys_ux_client_script_include": "UX Client Script Include", "sys_metadata_link": "Metadata Snapshot",
    # labels read from the tested files (v1.1, issue G32); a table name as the label also imported (Z1-E)
    "m2m_app_theme": "UX Parent App Theme", "m2m_theme_style": "UX Theme Style", "sys_ux_style": "UX Style",
    "sys_ux_list": "UX List", "sys_ux_list_category": "UX List Category",
    "sys_ux_list_menu_config": "UX List Menu Configuration", "sys_ux_applicability_m2m_list": "List Applicability",
    "sys_ux_registry_m2m_category": "UX Application Category M2M", "sys_ux_screen_condition": "UX Screen Condition",
    "sys_ux_data_broker_composite": "Composite Data Broker", "sys_ux_data_broker_graphql": "GraphQL Data Broker",
}
# tables whose label is not known; the table name as the label imported in the tests (Z1-E, T8/A, T10/A)
TYPE_TABLE_NAME_OK = {"sys_ux_action_config", "sys_ux_applicability_m2m_screen", "sys_ux_form_action_layout",
                      "sys_ux_m2m_action_assignment_action_config"}
DOMAIN_TABLES = {"sys_ux_page_property": "global", "sys_ux_screen": "/"}   # sys_domain_path per table (gen.py)
TRANSLATED = {"sys_ux_app_config", "sys_ux_page_property", "sys_ux_macroponent", "sys_ux_screen",
              "sys_ux_app_route", "sys_ux_screen_type", "sys_ux_data_broker_transform", "sys_ux_client_script"}
# metadata fields the writer sets itself; a record list never needs them
WRITER_META = ["sys_class_name", "sys_created_by", "sys_created_on", "sys_id", "sys_mod_count", "sys_name", "sys_package",
               "sys_policy", "sys_scope", "sys_update_name", "sys_updated_by", "sys_updated_on"]
META = set(WRITER_META) | {"sys_overrides"}

# JSON fields per table (parsed by the checks; ledger PJ-002)
JSON_FIELDS = {
    "sys_ux_macroponent": ["composition", "layout", "data", "state_properties", "internal_event_mappings",
                           "form_factors", "props", "required_translations", "keyboard_shortcuts", "style_config",
                           "root_component_config", "output_prop_mapping", "state_persistence_config"],
    "sys_ux_screen": ["event_mappings", "macroponent_config", "required_translations"],
    "sys_ux_page_property": ["required_translations"],
    "sys_ux_data_broker_transform": ["props", "required_translations", "output_schema"],
    "sys_ux_client_script": ["required_translations"],
    "sys_ux_client_script_include": ["required_translations"],
    "sys_ux_event": ["props"],
    "sys_ux_theme": ["theme"],
}
SCOPE_GLOBAL = dict(id="global", name="Global", scope="global", version="")
HEX32 = re.compile(r"^[0-9a-f]{32}$")


def sid():
    return secrets.token_hex(16)


def J(o):
    return json.dumps(o, indent=4)


def java_hash(s):
    """Java String.hashCode of the payload (gen.py)."""
    h = 0
    b = s.encode("utf-16-be")
    for i in range(0, len(b), 2):
        h = (31 * h + ((b[i] << 8) | b[i + 1])) & 0xFFFFFFFF
    return h - 2 ** 32 if h >= 2 ** 31 else h


class Ref:
    """A reference value: sys_id text plus XML attributes such as display_value."""
    def __init__(self, value, **attrs):
        self.value, self.attrs = value, attrs


REF_KEYS = {"value", "display_value", "name", "source", "table", "link"}


def is_ref(v):
    return isinstance(v, dict) and "value" in v and isinstance(v.get("value"), str) and set(v) <= REF_KEYS


def ref_value(v):
    """Plain value of a field as written in a record list (reference objects give their value)."""
    if is_ref(v):
        return v["value"]
    if isinstance(v, Ref):
        return v.value
    return v


def field_text(v):
    """Text of a field value as the instance stores it."""
    v = ref_value(v)
    if v is None:
        return ""
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (int, float)):
        return str(v)
    if isinstance(v, (dict, list)):
        return J(v)
    return v


def to_writer_value(v):
    if is_ref(v):
        return Ref(v["value"], **{k: x for k, x in v.items() if k != "value"})
    return field_text(v)


# ---- record list -----------------------------------------------------------
def load_records(path):
    data = json.load(open(path, encoding="utf-8"))
    if isinstance(data, dict) and "records" in data:
        data = data["records"]
    if not isinstance(data, list):
        raise SystemExit(f"{path}: a record list must be a JSON list of {{table, sys_id, fields}}")
    out = []
    for n, r in enumerate(data):
        if not isinstance(r, dict) or "table" not in r or "fields" not in r:
            raise SystemExit(f"{path}: record {n} needs the keys table, sys_id and fields")
        r = dict(r)
        r.setdefault("sys_id", r["fields"].get("sys_id", ""))
        out.append(r)
    return out


def default_sys_name(table, fields):
    if table == "sys_uib_screen_test_values":
        return ""
    for k in ("name", "title", "label", "event_name"):
        v = field_text(fields.get(k, ""))
        if v:
            return v
    return ""


# ---- update set writer (port of gen.py Gen.record / Gen.xml) ---------------
class Writer:
    def __init__(self, setname, scope=None, user="admin", stamp=None, omit_sys_policy=False):
        self.S = scope or SCOPE_GLOBAL
        self.setname = setname
        self.user = user
        self.now = stamp or time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime())
        self.rows = []       # dict(table, sys_id, target, table_field, payload, update_guid)
        self.omit_sys_policy = omit_sys_policy

    def record(self, table, sys_id, fields, sys_name=None, target=None, table_field="", translated=None,
               payload_tail="", update_guid=None, omit=(), keep_meta=None):
        S = self.S
        i = sys_id or sid()
        f = {k: to_writer_value(v) for k, v in fields.items() if k not in META}
        if sys_name is None:
            sys_name = default_sys_name(table, fields)
        f.update(sys_class_name=table, sys_created_by=self.user, sys_created_on=self.now, sys_id=i, sys_mod_count="0",
                 sys_name=sys_name, sys_package=Ref(S["id"], display_value=S["name"], source=S["scope"]), sys_policy="",
                 sys_scope=Ref(S["id"], display_value=S["name"]), sys_update_name=f"{table}_{i}",
                 sys_updated_by=self.user, sys_updated_on=self.now)
        for k, v in (keep_meta or {}).items():   # creation fields of the row on the target (issue R20)
            if k in ("sys_created_on", "sys_created_by", "sys_mod_count") and v not in (None, ""):
                f[k] = str(v)
        if self.omit_sys_policy:
            del f["sys_policy"]
        for k in omit or ():
            f.pop(k, None)
        domain = None
        if table in DOMAIN_TABLES or "sys_domain" in fields or "sys_domain_path" in fields:
            domain = field_text(fields.get("sys_domain", "global")) or "global"
            f.update(sys_domain=domain,
                     sys_domain_path=field_text(fields.get("sys_domain_path", DOMAIN_TABLES.get(table, "/"))) or "/")
        if table == "sys_ux_screen":
            f["sys_overrides"] = to_writer_value(fields.get("sys_overrides", ""))
        out = []
        for k in sorted(f):
            v = f[k]
            attrs = ""
            if isinstance(v, Ref):
                attrs = "".join(f' {n}="{escape(str(x), {chr(34): "&quot;"})}"' for n, x in v.attrs.items())
                v = v.value
            out.append(f"<{k}{attrs}/>" if v in ("", None) else f"<{k}{attrs}>{escape(str(v))}</{k}>")
        dom = f' sys_domain="{escape(domain)}"' if domain else ""
        if translated is None:
            translated = table in TRANSLATED
        tail = f'<sys_translated_text action="delete_multiple" query="documentkey={i}"/>' if translated else ""
        payload = (f'<?xml version="1.0" encoding="UTF-8"?><record_update{dom} table="{table}"><{table} action="INSERT_OR_UPDATE">'
                   + "".join(out) + f"</{table}>{tail}{payload_tail or ''}</record_update>")
        self.rows.append(dict(table=table, sys_id=i, target=sys_name if target is None else target,
                              table_field=table_field or "", payload=payload, update_guid=update_guid))
        return i

    def xml(self, set_id=None, remote_id=None, history=None):
        """history: {sys_update_xml.name: "<guid>:<hash>[,...]"} of an earlier file (ledger ENV-002)."""
        S = self.S
        set_id, remote_id = set_id or sid(), remote_id or sid()
        self.set_id = set_id
        name = escape(self.setname)
        app = f'<application display_value="{escape(S["name"], {chr(34): "&quot;"})}">{S["id"]}</application>'
        ver = f'<application_version>{S["version"]}</application_version>' if S.get("version") else "<application_version/>"
        stamp = (f"<sys_created_by>{self.user}</sys_created_by>\n<sys_created_on>{self.now}</sys_created_on>\n<sys_id>%s</sys_id>\n"
                 f"<sys_mod_count>0</sys_mod_count>\n<sys_updated_by>{self.user}</sys_updated_by>\n<sys_updated_on>{self.now}</sys_updated_on>\n")
        o = [f'<?xml version="1.0" encoding="UTF-8"?><unload unload_date="{self.now}">\n<sys_remote_update_set action="INSERT_OR_UPDATE">\n'
             f'{app}\n<application_name>{escape(S["name"])}</application_name>\n<application_scope>{S["scope"]}</application_scope>\n{ver}\n'
             f'<collisions/>\n<commit_date/>\n<deleted/>\n<description/>\n<inserted/>\n<name>{name}</name>\n<origin_sys_id/>\n'
             f'<parent display_value=""/>\n<release_date/>\n<remote_base_update_set display_value=""/>\n<remote_parent_id/>\n'
             f'<remote_sys_id>{remote_id}</remote_sys_id>\n<state>loaded</state>\n<summary/>\n'
             f'<sys_class_name>sys_remote_update_set</sys_class_name>\n' + stamp % set_id +
             '<update_set display_value=""/>\n<update_source display_value=""/>\n<updated/>\n</sys_remote_update_set>\n']
        base = int(time.time() * 1000)
        self.guids = {}
        for n, r in enumerate(self.rows):
            table, i, target, tfield, payload = r["table"], r["sys_id"], r["target"], r["table_field"], r["payload"]
            h = java_hash(payload)
            guid = sid()
            hist = f"{guid}:{h}"
            key = f"{table}_{i}"
            if history and key in history:
                hist += "," + history[key]
            self.guids[key] = (guid, h)
            tn = f"<target_name>{escape(target)}</target_name>" if target else "<target_name/>"
            o.append('<sys_update_xml action="INSERT_OR_UPDATE">\n<action>INSERT_OR_UPDATE</action>\n' + app +
                     f"\n<category>customer</category>\n<comments/>\n<name>{key}</name>\n"
                     f"<payload>{escape(payload)}</payload>\n<payload_hash>{h}</payload_hash>\n"
                     f'<remote_update_set display_value="{name}">{set_id}</remote_update_set>\n'
                     "<replace_on_upgrade>false</replace_on_upgrade>\n" + stamp % sid() +
                     f"<sys_recorded_at>{base + n:x}0000001</sys_recorded_at>\n" +
                     (f"<table>{escape(tfield)}</table>\n" if tfield else "<table/>\n") +
                     f"{tn}\n<type>{escape(TYPE.get(table, table))}</type>\n<update_domain>global</update_domain>\n" +
                     f"<update_guid>{guid}</update_guid>\n<update_guid_history>{hist}</update_guid_history>\n" +
                     '<update_set display_value=""/>\n<view/>\n</sys_update_xml>\n')
        o.append("</unload>\n")
        return "".join(o)


# ---- update set reader -----------------------------------------------------
def _text(e, tag):
    c = e.find(tag)
    return None if c is None else (c.text or "")


def parse_payload(payload):
    """-> (record_update element, record element) or raises ET.ParseError."""
    ru = ET.fromstring(payload)
    rec = None
    for c in ru:
        if c.tag != "sys_translated_text" and c.get("action") is not None:
            rec = c
            break
    return ru, rec


def read_update_set(path):
    """Parse an update set file. Returns dict(set=fields of sys_remote_update_set, rows=[...]).
    Each row: dict(name, fields=wrapper fields, payload, table, sys_id, record=dict, attrs=dict, action, tails, error)."""
    tree = ET.parse(path)
    root = tree.getroot()
    res = dict(root=root.tag, sets=[], rows=[])
    for s in root.findall("sys_remote_update_set"):
        d = {c.tag: (c.text or "") for c in s}
        app = s.find("application")
        d["_app_attrs"] = dict(app.attrib) if app is not None else {}
        res["sets"].append(d)
    for n, x in enumerate(root.findall("sys_update_xml")):
        w = {c.tag: (c.text or "") for c in x}
        row = dict(index=n, name=w.get("name", ""), wrapper=w, payload=w.get("payload", ""), table=None, sys_id=None,
                   record={}, attrs={}, action=None, tails=[], error=None, record_update_attrs={})
        try:
            ru, rec = parse_payload(row["payload"])
            row["record_update_attrs"] = dict(ru.attrib)
            if rec is None:
                row["error"] = "payload has no record element"
            else:
                row["table"], row["action"] = rec.tag, rec.get("action")
                for c in rec:
                    row["record"][c.tag] = c.text or ""
                    if c.attrib:
                        row["attrs"][c.tag] = dict(c.attrib)
                row["sys_id"] = row["record"].get("sys_id")
                row["children"] = [c.tag for c in rec]
            row["tails"] = [c for c in ru if c is not rec]
        except ET.ParseError as e:
            row["error"] = f"payload is not well-formed XML: {e}"
        res["rows"].append(row)
    return res


def update_set_to_records(path, keep_meta=False):
    """Turn an update set file back into a JSON record list (reference attributes kept)."""
    us = read_update_set(path)
    out = []
    for r in us["rows"]:
        if r["error"] or not r["table"]:
            continue
        fields = {}
        for k, v in r["record"].items():
            if k in META and not keep_meta:
                continue
            a = r["attrs"].get(k)
            fields[k] = dict(value=v, **a) if a else v
        omit = [m for m in WRITER_META if m not in r["record"]]
        rec = dict(table=r["table"], sys_id=r["sys_id"], fields=fields,
                   sys_name=r["record"].get("sys_name", ""), target_name=r["wrapper"].get("target_name", ""),
                   table_field=r["wrapper"].get("table", ""))
        if omit:
            rec["omit"] = omit
        # raw text after the record element, kept byte for byte (attachment rows of a theme asset, UIBT-107)
        p = r["payload"]
        end = p.rfind(f"</{r['table']}>")
        raw = p[end + len(r["table"]) + 3:p.rfind("</record_update>")] if end >= 0 else ""
        std = f'<sys_translated_text action="delete_multiple" query="documentkey={r["sys_id"]}"/>'
        rec["translated"] = raw.startswith(std)
        raw = raw[len(std):] if rec["translated"] else raw
        if raw:
            rec["payload_tail"] = raw
        if r["wrapper"].get("update_guid"):
            rec["update_guid"] = r["wrapper"]["update_guid"]
        out.append(rec)
    return out


def plain_records(path, keep_meta=False):
    """Read a file that is NOT an update set: an Export > XML file of a list (`<unload>` with record elements,
    issue R21), one built Fluent file (`<record_update table=...>`, dist/app/update/*.xml), or a folder of such
    files. Returns a record list in the form of update_set_to_records()."""
    import os
    paths = sorted(os.path.join(path, f) for f in os.listdir(path) if f.endswith(".xml")) if os.path.isdir(path) else [path]
    out = []
    for p in paths:
        root = ET.parse(p).getroot()
        elems = []
        if root.tag == "record_update":
            elems = [c for c in root if c.get("action") is not None and c.tag != "sys_translated_text"]
        elif root.tag == "unload":
            elems = [c for c in root if c.get("action") is not None and c.tag not in ("sys_update_xml", "sys_remote_update_set")]
        for rec in elems:
            fields = {}
            for c in rec:
                if c.tag in META and not keep_meta:
                    continue
                v = c.text or ""
                fields[c.tag] = dict(value=v, **c.attrib) if c.attrib and set(c.attrib) <= REF_KEYS else v
            sid_ = (rec.find("sys_id").text or "") if rec.find("sys_id") is not None else ""
            out.append(dict(table=rec.tag, sys_id=sid_, fields=fields))
    return out


def any_to_records(path, keep_meta=False):
    """An update set file, or else a plain export / built Fluent file / folder (plain_records)."""
    import os
    if not os.path.isdir(path):
        recs = update_set_to_records(path, keep_meta)
        if recs:
            return recs, "update set"
    return plain_records(path, keep_meta), "plain records"


def scope_of_set(us):
    """Scope string of an update set file (application_scope of the first sys_remote_update_set)."""
    if us["sets"]:
        return us["sets"][0].get("application_scope") or "global"
    return "global"


# ---- findings --------------------------------------------------------------
class Report:
    SEV = {"error": 2, "warning": 1, "info": 0}

    def __init__(self, title):
        self.title = title
        self.items = []

    def add(self, cid, sev, rule, msg, where=""):
        self.items.append(dict(id=cid, severity=sev, rule=rule, message=msg, where=where))

    def extend(self, items, prefix=""):
        for it in items:
            it = dict(it)
            if prefix:
                it["where"] = prefix + (": " + it["where"] if it["where"] else "")
            self.items.append(it)

    def code(self):
        return max([self.SEV[i["severity"]] for i in self.items] + [0])

    def counts(self):
        c = {"error": 0, "warning": 0, "info": 0}
        for i in self.items:
            c[i["severity"]] += 1
        return c

    def text(self, show_info=True):
        c = self.counts()
        lines = [f"== {self.title}", f"   {c['error']} error(s), {c['warning']} warning(s), {c['info']} note(s)"]
        for sev in ("error", "warning", "info"):
            for i in self.items:
                if i["severity"] != sev or (sev == "info" and not show_info):
                    continue
                tag = {"error": "ERROR", "warning": "WARN ", "info": "NOTE "}[sev]
                where = f" [{i['where']}]" if i["where"] else ""
                lines.append(f"{tag} {i['id']} ({i['rule']}){where}: {i['message']}")
        lines.append("RESULT: " + {0: "clean", 1: "warnings", 2: "errors"}[self.code()])
        return "\n".join(lines)
