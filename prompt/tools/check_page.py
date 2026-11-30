#!/usr/bin/env python3
"""check_page.py: lint one UI Builder page (a sys_ux_macroponent row) offline.

Usage:
  python3 -I prompt/tools/check_page.py <page.json> [--catalog <catalog.json>] [--target-rows <records.json>]
        [--copied <page sys_id>[,...]] [--old-nodes] [--quiet]

--target-rows: rows that are already on the target (for example the record list of the export you changed). They
  are not checked, but the checks may name them (client scripts, events, brokers), issue G36.
--old-nodes: the older 13-key node form and node `styles` {} are notes, not warnings (since v1.4 they are warnings:
  a generator writes the 9-key form). Use it for a page that exists on the target, or a tested file older than v1.4.
--copied: pages that are copies of a stock or Workspace() page (or records with "copied_page": true). On these the
  older stock forms (flat styles, layout items of a parent level, transform scripts not in the set) are notes,
  not errors (issue R22). New nodes you add to such a page still get every check.

<page.json> is one of:
  * {"page": {<sys_ux_macroponent fields, sys_id>}, "screen": {...} | "screens": [...],
     "client_scripts": [...], "events": [...], "brokers": [...], "scope": "global"}
  * a bare sys_ux_macroponent row (an object with "composition")
  * a JSON record list [{"table","sys_id","fields"}] (every page row in it is checked with the rows around it)
JSON fields may be JSON text (as stored) or JSON objects.

Exit code: 0 clean (notes allowed), 1 warnings, 2 errors.
The component catalogue (prompt/tools/catalog.json, a compact copy of test B1-06) is read when present, for the slot
and component checks. Each check has an id (CP..; P.. before prompt v1.4), a severity and the ledger rule it enforces (prompt/LEDGER.md).
"""
import argparse, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import uiblib as U

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
DEFAULT_CATALOG = os.path.join(HERE, "catalog.json")
if not os.path.exists(DEFAULT_CATALOG):   # the full catalogue of the repository, when the compact copy is missing
    DEFAULT_CATALOG = os.path.join(ROOT, "tests", "uibt", "B1-06", "catalog.json")
OLD_NODES_OK = False   # --old-nodes: the older 13-key node form and `styles` {} are notes (pages you did not write)
FLEX_ZERO_RX = re.compile(r"^\s*\d+(\.\d+)?\s+\d+(\.\d+)?\s+0(px|%)?\s*$")

# node keys the builder of UI Builder 30.1.12 writes (ledger PJ-020; B1-06 node_keys)
BUILDER_KEYS = ["definition", "elementId", "elementLabel", "eventMappings", "isHidden", "preset", "propertyValues",
                "slot", "styles"]
REQUIRED_KEYS = {"definition": "ID-010!", "elementId": "ID-005!", "eventMappings": "PJ-004!"}
BUILTIN_QUERIES = {"now_medium", "now_small"}
DATA_TYPES = {"COMPOSITE", "GRAPHQL", "CLIENT_STATE", "TRANSFORM", "SCRIPTLET", "REST", "CONTROLLER", "DELEGATE"}
READ_MODES = {"EAGER", "EXPLICIT"}
NODE_TYPES_SELF_ID = {"MACROPONENT_VIEWPORT_HEADLESS", "REPEATER", "CONDITIONAL"}
OVERLAY_RX = re.compile(r"modal|popover|dialog", re.I)
RELAY_RX = re.compile(r"^(?P<scope>[^.]+)\.(?P<name>.+_RELAY_(?P<mp>[0-9a-f]{32}))$")
PLACEHOLDER_RX = re.compile(r"\$\{|\{\d+\}")
MODAL_REF_RX = re.compile(r"\[component-id\$='([^']+)'\]")


def load_catalog(path):
    if not path or not os.path.exists(path):
        return None
    cat = {}
    for e in json.load(open(path, encoding="utf-8")):
        d = e.get("definition") or {}
        if d.get("id"):
            slots = (e.get("slots") or {}).get("definition_available_slots") or []
            cat[d["id"]] = dict(label=e.get("label", ""), slots=slots,
                                props={p["name"] for p in e.get("properties") or [] if isinstance(p, dict) and "name" in p})
    return cat


def resolved_key_set():
    """The node key set. Conflict C16 is settled in the ledger (PJ-020 [C16], 2026-11-28): the 9 builder keys,
    `preset` always written (null or the preset object); the older 13-key form is accepted on read only."""
    return BUILDER_KEYS, None


def as_json(v):
    """-> (value, error). Text is parsed; objects pass through; '' gives (None, None)."""
    v = U.ref_value(v)
    if isinstance(v, (dict, list)):
        return v, None
    if v is None or (isinstance(v, str) and v.strip() == ""):
        return None, None
    if not isinstance(v, str):
        return v, None
    try:
        return json.loads(v), None
    except ValueError as e:
        return None, str(e)


def comma_list(v):
    v = U.field_text(v)
    return [x.strip() for x in v.split(",") if x.strip()]


def walk(nodes, path, depth=0):
    """Yield (node, path, parent, container) for every node at every depth (PJ-005)."""
    if not isinstance(nodes, list):
        return
    for n, node in enumerate(nodes):
        if not isinstance(node, dict):
            yield None, f"{path}[{n}]", None, nodes
            continue
        p = f"{path}[{n}]({node.get('elementId', '?')})"
        yield node, p, None, nodes
        ov = node.get("overrides")
        if isinstance(ov, dict) and ov.get("composition"):
            for x in walk(ov["composition"], p + ".overrides.composition", depth + 1):
                yield x
        if isinstance(node.get("composition"), list):
            for x in walk(node["composition"], p + ".composition", depth + 1):
                yield x
        for c, cond in enumerate(node.get("conditionals") or []):
            if isinstance(cond, dict) and isinstance(cond.get("item"), dict):
                for x in walk([cond["item"]], p + f".conditionals[{c}].item", depth + 1):
                    yield x


def iter_values(o, path=""):
    """Yield (dict, path) for every dict inside o."""
    if isinstance(o, dict):
        yield o, path
        for k, v in o.items():
            yield from iter_values(v, f"{path}.{k}")
    elif isinstance(o, list):
        for i, v in enumerate(o):
            yield from iter_values(v, f"{path}[{i}]")


def check_page(page, ctx, R):
    """page: dict of sys_ux_macroponent fields. ctx: dict(sys_id, scripts{id:row}, screens[list], events{id:row},
    brokers{id:row}, catalog, keys, set_ids). R: uiblib.Report."""
    sys_id = U.field_text(page.get("sys_id", "")) or ctx.get("sys_id", "")
    cat = ctx.get("catalog")
    parsed = {}
    copied = bool(ctx.get("copied"))
    soft = lambda sev: "info" if copied else sev      # stock forms of a copied page are notes (issue R22)
    oldsev = "info" if (copied or OLD_NODES_OK) else "warning"   # older node forms (v1.4 fix 4)

    # CP01 every JSON field parses (PJ-002!)
    for f in U.JSON_FIELDS["sys_ux_macroponent"]:
        if f not in page:
            continue
        v, err = as_json(page[f])
        if err:
            R.add("CP01", "error", "PJ-002!", f"field `{f}` is not valid JSON: {err}", f)
        else:
            parsed[f] = v
    comp = parsed.get("composition")
    layout = parsed.get("layout")
    data = parsed.get("data")
    ff = parsed.get("form_factors")
    if "composition" not in page:
        R.add("CP01", "error", "PJ-002!", "the page has no `composition` field", "composition")
    for f, want in (("composition", list), ("data", list), ("state_properties", list), ("props", list),
                    ("layout", dict), ("form_factors", dict), ("internal_event_mappings", dict),
                    ("required_translations", list)):
        v = parsed.get(f)
        if v is not None and not isinstance(v, want):
            R.add("CP02", "error", "PJ-002!", f"`{f}` must be a JSON {want.__name__}, found {type(v).__name__}", f)
        if f in ("data", "props", "state_properties", "internal_event_mappings", "form_factors") and f in page:
            if not isinstance(U.ref_value(page[f]), (dict, list)) and U.field_text(page[f]).strip() == "":
                R.add("CP03", "info", "PJ-013", f"`{f}` is empty; UI Builder writes [] or {{}} on a new page", f)
    if "bundles" in page and not isinstance(U.ref_value(page["bundles"]), list) and U.field_text(page["bundles"]).strip() == "":
        R.add("CP03", "info", "EDT-004", "`bundles` is empty text; write [] (the default since v1.4: a Save stores [])", "bundles")

    # CP04 page row fields (PJ-001!, UPG-003!)
    if "category" in page and U.field_text(page["category"]) not in ("page", "sub_page"):
        R.add("CP04", "error", "PJ-001!", f"`category` is `{U.field_text(page['category'])}`; a page needs `page`", "category")
    if "extends" in page and U.field_text(page["extends"]) != U.PAGE_TEMPLATE:
        R.add("CP04", "error", "PJ-001!", f"`extends` must be the Page Template {U.PAGE_TEMPLATE}", "extends")
    if "schema_version" in page and U.field_text(page["schema_version"]) != "1.0.0":
        R.add("CP04", soft("error"), "PJ-001!", "`schema_version` must be 1.0.0" + (" (stock form of the copied page)" if copied else ""), "schema_version")
    for f in ("category", "extends", "schema_version"):
        if f not in page:
            R.add("CP04", "warning", "PJ-001!", f"`{f}` is not given; the check cannot see it", f)
    if "sys_policy" in page:
        if U.field_text(page["sys_policy"]):
            R.add("CP05", "error", "UPG-003!", f"`sys_policy` = `{U.field_text(page['sys_policy'])}` makes the row read-only for everyone", "sys_policy")
        else:
            R.add("CP05", "info", "UPG-003!", "`sys_policy` is present but empty: the tested shape (UPG-003!)", "sys_policy")

    if not isinstance(comp, list):
        return
    # ---- nodes ----
    keys = ctx.get("keys") or BUILDER_KEYS
    lay0 = parsed.get("layout") if isinstance(parsed.get("layout"), dict) else {}
    ctx = dict(ctx, column_query=any(isinstance(q, dict) and ((q.get("layout") or {}).get("styles") or {}).get("flex-direction") == "column"
                                     for q in lay0.get("queries") or []))
    nodes = list(walk(comp, "composition"))
    ids = {}
    roots = [n for n in comp if isinstance(n, dict)]
    root_ids = {n.get("elementId") for n in roots}
    text_all = json.dumps(parsed, sort_keys=True)
    modal_refs = set(MODAL_REF_RX.findall(text_all))
    for node, p, _, _ in nodes:
        if node is None:
            R.add("CP06", "error", "PJ-002!", "a composition item is not a JSON object", p)
            continue
        for k, rule in REQUIRED_KEYS.items():
            if k not in node:
                R.add("CP06", "error", rule, f"node has no `{k}`" + (" (the editor's orphaned-handler rule fails on each open)" if k == "eventMappings" else ""), p)
        if "eventMappings" in node and not isinstance(node["eventMappings"], list):
            R.add("CP06", "error", "PJ-004!", "`eventMappings` must be a list", p)
        if "elementLabel" not in node:
            R.add("CP07", "warning", "PJ-021", "node has no `elementLabel` (content tree row has no name)", p)
        missing = [k for k in keys if k not in node and k not in REQUIRED_KEYS and k != "elementLabel"]
        # the older 13-key form (isHero, isNonDestructive, extensionPoints, items, overrides null; no preset).
        # A node-level `items` alone is the tested form of a Tabs node (PV1-T6), so it does not count here.
        old = [k for k in ("isHero", "isNonDestructive", "extensionPoints") if k in node]
        if old:   # accepted when reading (PJ-020 [C16], PJ-027); a warning since v1.4 (A.2 of v1.3 had this form)
            R.add("CP07", oldsev, "PJ-020", "older 13-key node form (" + ", ".join(f"`{k}`" for k in old) + ")"
                  + (f"; lacks {', '.join(f'`{k}`' for k in missing)}" if missing else "")
                  + ": write the 9 keys of Section 2.3 (no `isHero`, `isNonDestructive`, `extensionPoints`, `items`,"
                  " `overrides: null`; `preset` null; `styles` null). On a page you did not write, keep it (--old-nodes or --copied)", p)
        elif missing:
            R.add("CP07", soft("warning"), "PJ-020", "node lacks builder key(s) " + ", ".join(f"`{k}`" for k in missing)
                  + " (write all 9 keys; `preset` null when no preset)", p)
        if isinstance(node.get("composition"), list):
            R.add("CP08", "error", "PJ-005!", "children are under `composition` on a node; write them in `overrides.composition`", p)
        eid = node.get("elementId")
        if eid is not None:
            if eid in ids:
                R.add("CP09", "error", "ID-005!", f"elementId `{eid}` is used twice (also at {ids[eid]})", p)
            else:
                ids[eid] = p
        d = node.get("definition")
        if isinstance(d, dict):
            t, did = d.get("type"), d.get("id")
            if t in NODE_TYPES_SELF_ID and did not in (t, None, ""):
                R.add("CP10", "warning", "PJ-023", f"`definition.id` of a {t} node should be the type name", p)
            if t in ("MACROPONENT", "MACROPONENT_VIEWPORT"):
                if not isinstance(did, str) or not U.HEX32.match(did or ""):
                    R.add("CP10", "error", "PJ-006!", f"`definition.id` `{did}` is not a 32-hex sys_id", p)
                elif did == "61c315e9ccb8970546c30f3e2da41a32":
                    R.add("CP10", soft("warning"), "OVL-008", "legacy Viewport Modal definition id; write a Custom modal with a headless viewport", p)
                elif cat is not None and did not in cat and did not in ctx.get("set_ids", set()):
                    R.add("CP10", soft("warning"), "PJ-006!", f"`definition.id` {did} is not in the component catalogue or the set; check it exists on the target", p)
        elif "definition" in node:
            R.add("CP10", "error", "PJ-006!", "`definition` must be an object {id, type}", p)
        # styles (LAY-001!)
        st = node.get("styles")
        if isinstance(st, dict) and st and not set(st) <= {"default", "queries"}:
            R.add("CP11", soft("error"), "LAY-001!", "flat `styles` map; write {\"default\": {...}}" + (" (stock form of the copied page)" if copied else ""), p)
        elif st is not None and not isinstance(st, dict):
            R.add("CP11", "error", "LAY-001!", "`styles` must be null or an object", p)
        elif isinstance(st, dict) and not st:   # `{}`: the older node form (v1.4 fix 4)
            R.add("CP11", oldsev, "LAY-001!", "node `styles` is `{}`; write `null`, or {\"default\": {...}} when the node has styles", p)
        # slots (CMP-002!)
        ov = node.get("overrides") if isinstance(node.get("overrides"), dict) else None
        if ov and isinstance(d, dict):
            info = cat.get(d.get("id")) if cat else None
            named = [s for s in (info or {}).get("slots", []) if s and s != "@default"]
            if cat is None:
                pass
            elif info and named and ov.get("layout"):
                R.add("CP12", "error", "CMP-002!", f"`overrides.layout` on a parent with named slots ({', '.join(named)}); all slots stay empty", p)
            if info and named:
                tabs = {i.get("id") for i in node.get("propertyValues", {}).get("items", {}).get("value", []) or []
                        if isinstance(i, dict)} if isinstance(node.get("propertyValues", {}).get("items"), dict) else set()
                tabs |= {i.get("id") for i in node.get("items") or [] if isinstance(i, dict)}   # the tested form: node-level `items` (PV1-T6)
                for ch in ov.get("composition") or []:
                    if isinstance(ch, dict) and ch.get("slot") not in (None, *named, *tabs):
                        R.add("CP12", "warning", "CMP-002!", f"child `{ch.get('elementId')}` has slot `{ch.get('slot')}`, not a slot of the parent ({', '.join(named)})", p)
            # overrides.layout items name children of the same overrides.composition (LAY-006!)
            olay = ov.get("layout")
            if isinstance(olay, dict):
                kids = {c.get("elementId") for c in ov.get("composition") or [] if isinstance(c, dict)}
                for it in (olay.get("default") or {}).get("items") or []:
                    if isinstance(it, dict) and it.get("element_id") not in kids:
                        R.add("CP13", soft("error"), "LAY-006!", f"`overrides.layout` item `{it.get('element_id')}` is not a child in the same `overrides.composition`", p)
        # every non-empty overrides.layout has a version (LAY-003!, v1.1 issue R1: without it the children of a
        # Container or Custom modal draw at 0 by 0 px, with no message, tests T4 to T6)
        if ov and isinstance(ov.get("layout"), dict) and ov["layout"] and "version" not in ov["layout"]:
            R.add("CP39", "error", "LAY-003!", "`overrides.layout` has no `version`; the children draw at 0 by 0 px. Write \"version\": \"3.1.0\" (\"3.0.0\" on a page that is not responsive)", p)
        # repeater shape (CMP-011, v1.1 issue R7: `repeatWith` is a key of the node itself, test Z2-G-P04, T3)
        if isinstance(d, dict) and d.get("type") == "REPEATER":
            pv = node.get("propertyValues") if isinstance(node.get("propertyValues"), dict) else {}
            if "repeatWith" in pv:
                R.add("CP40", "error", "CMP-017!", "`repeatWith` is inside `propertyValues`; move it to the node itself (next to `propertyValues`). UI Builder shows \"Data array = null\" and nothing repeats", p)
            elif "repeatWith" not in node and node.get("preset"):
                R.add("CP40", "info", "CMP-017!", "REPEATER node has no `repeatWith`; its preset gives the data (stock form)", p)
            elif "repeatWith" not in node:
                R.add("CP40", "error", "CMP-017!", "REPEATER node has no `repeatWith` key", p)
        # a zero flex basis on a node of a page that stacks in a query (LAY-016, v1.1 issue R2, test T5)
        if isinstance(st, dict) and isinstance(st.get("default"), dict) and ctx.get("column_query"):
            fx = st["default"].get("flex")
            if isinstance(fx, str) and FLEX_ZERO_RX.match(fx) and not any(
                    isinstance(q, dict) and isinstance(q.get("styles"), dict) and "flex" in q["styles"] for q in st.get("queries") or []):
                R.add("CP41", "warning", "LAY-016", f"`styles.default.flex` `{fx}` has a 0 basis and the page stacks in a column query: on a phone the node is only its padding high (test T5). Set `flex` again in a `styles.queries` entry for that query, for example `0 0 auto`", p)
        # translation literals (PJ-003!)
        for o, q in iter_values(node.get("propertyValues"), p + ".propertyValues"):
            if o.get("type") == "TRANSLATION_LITERAL" and isinstance(o.get("value"), dict):
                msg = o["value"].get("message")
                if isinstance(msg, str) and PLACEHOLDER_RX.search(msg):
                    R.add("CP14", "error", "PJ-003!", f"TRANSLATION_LITERAL message `{msg}` holds `${{` or `{{0}}`; write a JSON_LITERAL", q)
    if cat is None:
        R.add("CP12", "info", "CMP-002!", "no component catalogue: the named-slot and component-id checks were skipped", "")
    if ctx.get("keys_source"):
        R.add("CP07", "info", "PJ-020", f"node key set read from {ctx['keys_source']}", "")

    # ---- layout (LAY-002!, LAY-003!, LAY-004!, LAY-006!) ----
    items = []
    if layout is None:
        if roots:
            R.add("CP15", "error", "LAY-002!", "the page has nodes but no `layout`", "layout")
    elif isinstance(layout, dict):
        if "version" not in layout:
            R.add("CP15", "error", "LAY-003!", "`layout` has no `version` (the page is blank); write \"3.1.0\"", "layout")
        default = layout.get("default") or {}
        items = [i.get("element_id") for i in default.get("items") or [] if isinstance(i, dict)]
        for e in items:
            if e not in root_ids:
                R.add("CP16", "error", "LAY-006!", f"layout item `{e}` names no root node", "layout.default.items")
        if (default.get("styles") or {}).get("flex-direction") is None and default:
            R.add("CP15", "info", "LAY-003!", "`layout.default.styles` has no `flex-direction` (the builder writes column)", "layout.default")
        for n in roots:
            e = n.get("elementId")
            if e in items:
                continue
            d = n.get("definition") or {}
            lab = " ".join(str(x) for x in (e, n.get("elementLabel"), (cat or {}).get(d.get("id"), {}).get("label", "")))
            if e in modal_refs or OVERLAY_RX.search(lab):
                R.add("CP17", "info", "OVL-007", f"root `{e}` is not in the layout; taken as an overlay", "layout.default.items")
            else:
                R.add("CP17", "error", "LAY-002!", f"root node `{e}` is not in `layout.default.items` (it gets a 0 by 0 box)", "layout.default.items")
        qids = [q.get("queryId") for q in layout.get("queries") or [] if isinstance(q, dict)]
        ffk = set(ff) if isinstance(ff, dict) else set()
        for q in qids:
            if q not in ffk and q not in BUILTIN_QUERIES:
                R.add("CP18", "error", "LAY-004!", f"`layout.queries` id `{q}` is not a `form_factors` key nor built-in", "layout.queries")
    # node style queries and CLIENT_RESPONSIVE_QUERY (LAY-004!)
    ffk = set(ff) if isinstance(ff, dict) else set()
    for o, q in iter_values(comp, "composition"):
        if "queryId" in o and isinstance(o.get("queryId"), str) and o["queryId"] not in ffk | BUILTIN_QUERIES:
            R.add("CP18", "error", "LAY-004!", f"query id `{o['queryId']}` is not a `form_factors` key", q)
    if isinstance(ff, dict):
        for k, v in ff.items():
            if not isinstance(v, dict) or "max-width" not in v or "reference" not in v:
                R.add("CP19", "error", "LAY-005!", f"form factor `{k}` needs `max-width` and `reference`", "form_factors")
            elif v.get("reference") not in ("macroponent", "page"):
                R.add("CP19", "warning", "LAY-005!", f"form factor `{k}` reference `{v.get('reference')}` is not macroponent or page", "form_factors")

    # ---- data resources (DATA-001!, DATA-007!, DATA-008!, DATA-009!) ----
    data_ids, data_def = {}, {}
    for n, dent in enumerate(data or []):
        p = f"data[{n}]"
        if not isinstance(dent, dict):
            R.add("CP20", "error", "PJ-002!", "data entry is not an object", p)
            continue
        e = dent.get("elementId")
        d = dent.get("definition") or {}
        if e in data_ids:
            R.add("CP20", "error", "DATA-007!", f"data elementId `{e}` is used twice", p)
        data_ids[e] = d.get("id")
        if e in ids:
            R.add("CP20", "warning", "ID-005!", f"data elementId `{e}` is also a node elementId", p)
        t = d.get("type")
        if t not in DATA_TYPES:
            R.add("CP21", "error", "DATA-015", f"`definition.type` `{t}` is not one of {', '.join(sorted(DATA_TYPES))}", p)
        if t not in ("CLIENT_STATE",) and not U.HEX32.match(str(d.get("id") or "")):
            R.add("CP21", "error", "DATA-007!", f"`definition.id` `{d.get('id')}` is not a 32-hex sys_id", p)
        mode = dent.get("readEvaluationMode")
        if mode not in READ_MODES:
            R.add("CP22", "warning", "DATA-015", f"`readEvaluationMode` `{mode}` is not EAGER or EXPLICIT", p)
        mut = d.get("id") in U.MUTATING_STOCK_BROKERS
        br = ctx.get("brokers", {}).get(d.get("id"))
        if br is not None and U.field_text(br.get("mutates_server_data", "")) == "true":
            mut = True
        if mut and mode == "EAGER":
            R.add("CP22", "error", "DATA-009!", "a data resource that writes runs EAGER (it writes on every page load); use EXPLICIT", p)
        for k in ("definition", "elementId", "elementLabel", "eventMappings", "inputValues", "readEvaluationMode"):
            if k not in dent:
                R.add("CP23", "warning", "DATA-013", f"data entry has no `{k}`", p)
    # ---- targets and bindings over the whole page JSON ----
    scripts = ctx.get("scripts", {})
    dispatched = set(comma_list(page.get("dispatched_events", "")))
    screens = ctx.get("screens") or []
    screen_maps = " ".join(U.field_text(s.get("event_mappings", "")) for s in screens)
    state_names = {s.get("name") for s in parsed.get("state_properties") or [] if isinstance(s, dict)}
    prop_names = {s.get("name") for s in parsed.get("props") or [] if isinstance(s, dict)}
    scan = {k: parsed.get(k) for k in ("composition", "data", "internal_event_mappings")}
    # the `script` object of a CLIENT_TRANSFORM_SCRIPT value names a transform script, not a handler script row
    # of this page (stock record page `initiallyCollapsed`, issue R22)
    transform_scripts = set()
    for field, obj in scan.items():
        for o, q in iter_values(obj, field):
            if o.get("type") == "CLIENT_TRANSFORM_SCRIPT" and isinstance(o.get("script"), dict):
                transform_scripts.add(id(o["script"]))
    for field, obj in scan.items():
        for o, q in iter_values(obj, field):
            t = o.get("type")
            if id(o) in transform_scripts:
                csid = o.get("scriptSysId")
                if csid and csid not in scripts:
                    R.add("CP24", soft("warning"), "SCR-006!", f"transform script {csid} is not in the set; check that it exists on the target"
                          + (" (the copied page names it; a copy of a customer page needs new script rows: SCR-006!)" if copied else ""), q)
                continue
            if t == "CLIENT_SCRIPT" or "scriptSysId" in o:
                csid = (o.get("clientScript") or {}).get("sysId") if t == "CLIENT_SCRIPT" else o.get("scriptSysId")
                if not csid:
                    R.add("CP24", "error", "SCR-001!", "CLIENT_SCRIPT target with no `clientScript.sysId`", q)
                elif csid not in scripts:
                    R.add("CP24", soft("error"), "SCR-001!", f"client script {csid} is not in the given script rows" +
                          ("" if scripts else " (no script rows were given)"), q)
                else:
                    mp = U.field_text(scripts[csid].get("macroponent", ""))
                    if sys_id and mp and mp != sys_id:
                        R.add("CP25", "error", "SCR-002!", f"client script {csid} has `macroponent` {mp}, not this page", q)
            if t == "EVENT" and isinstance(o.get("event"), dict):
                ev = o["event"]
                api = ev.get("apiName") or ""
                if ev.get("sysId") in (None, ""):
                    R.add("CP26", soft("warning"), "EVT-002!", f"EVENT target `{api}` has `sysId` null (UI Builder reports an error per target)", q)
                m = RELAY_RX.match(api)
                if m:
                    if ev.get("sysId") and ev["sysId"] not in dispatched:
                        R.add("CP27", "error", "EVT-002!", f"relay `{api}`: event row {ev['sysId']} is not in `dispatched_events`", q)
                    elif not ev.get("sysId") and not dispatched:
                        R.add("CP27", "error", "EVT-002!", f"relay `{api}`: `dispatched_events` is empty", q)
                    if sys_id and m.group("mp") != sys_id:
                        R.add("CP28", "warning", "EVT-010", f"relay `{api}` is named after page {m.group('mp')}, not this page {sys_id}", q)
                    if screens and m.group("name") not in screen_maps:
                        R.add("CP29", "error", "EVT-002!", f"relay `{m.group('name')}` has no mapping in `sys_ux_screen.event_mappings`", q)
                    evrow = ctx.get("events", {}).get(ev.get("sysId"))
                    if evrow is not None and U.field_text(evrow.get("event_name", "")) != m.group("name"):
                        R.add("CP29", "error", "EVT-002!", f"event row {ev['sysId']} has event_name `{U.field_text(evrow.get('event_name'))}`, not `{m.group('name')}`", q)
            if t == "DATABROKER_OP" and isinstance(o.get("operation"), dict):
                op = o["operation"]
                pr = op.get("parentResourceId")
                if pr not in data_ids:
                    R.add("CP30", "error", "DATA-001!", f"DATABROKER_OP `parentResourceId` `{pr}` is not a data elementId", q)
                elif op.get("dataBrokerId") != data_ids[pr]:
                    R.add("CP30", "error", "DATA-001!", f"DATABROKER_OP `dataBrokerId` {op.get('dataBrokerId')} is not the definition.id of `{pr}`", q)
                if op.get("operationName") not in ("REFRESH", "EXECUTE"):
                    R.add("CP30", soft("warning"), "DATA-002!", f"operationName `{op.get('operationName')}` is not REFRESH or EXECUTE", q)
            if t == "DATA_OUTPUT_BINDING":
                addr = (o.get("binding") or {}).get("address") or []
                if addr and addr[0] not in data_ids:
                    R.add("CP31", "error", "DATA-008!", f"DATA_OUTPUT_BINDING address starts with `{addr[0]}`, not a data elementId", q)
            if t == "STATE_BINDING":
                addr = (o.get("binding") or {}).get("address") or []
                if addr and addr[0] not in state_names:
                    R.add("CP32", "warning", "STATE-001!", f"STATE_BINDING names `{addr[0]}`, not a `state_properties` name", q)
            if t == "CONTEXT_BINDING":
                b = o.get("binding") or {}
                addr = b.get("address") or []
                if b.get("category") == "props" and addr and addr[0] not in prop_names:
                    R.add("CP33", "warning", "STATE-001!", f"CONTEXT_BINDING props `{addr[0]}` is not in `props` (fine only for a Page Template property)", q)
    for mref in modal_refs:
        if mref not in ids:
            R.add("CP34", "error", "OVL-003!", f"handler names `[component-id$='{mref}']` but no node has that elementId", "")
    # required_translations covers every TRANSLATION_LITERAL message (PJ-016)
    rt = parsed.get("required_translations")
    if isinstance(rt, list):
        have = {x.get("message") for x in rt if isinstance(x, dict)}
        for o, q in iter_values(comp, "composition"):
            if o.get("type") == "TRANSLATION_LITERAL" and isinstance(o.get("value"), dict):
                msg = o["value"].get("message")
                if msg and msg not in have:
                    R.add("CP35", "warning", "PJ-016", f"message `{msg}` is not in `required_translations`", q)
    # ---- CP44 an Input that writes a client state for a later write (STATE-006!, v1.9; rerun of v1.8, T4) ----
    input_state_checks(comp, parsed, scripts, sys_id, R)
    # ---- screens (EXP-010!) ----
    for s in screens:
        sp = f"sys_ux_screen {U.field_text(s.get('sys_id', ''))}"
        if not U.field_text(s.get("macroponent", "")) or not U.field_text(s.get("screen_type", "")):
            R.add("CP36", "error", "EXP-010!", "`macroponent` or `screen_type` is empty", sp)
        if "event_mappings" in s and not isinstance(U.ref_value(s["event_mappings"]), list) and U.field_text(s["event_mappings"]).strip() == "":
            R.add("CP03", "info", "EDT-004", "screen `event_mappings` is empty text; write [] (the default since v1.4: a Save stores [])", sp)
        for f in ("event_mappings", "macroponent_config"):
            if f in s:
                _, err = as_json(s[f])
                if err:
                    R.add("CP01", "error", "PJ-002!", f"screen `{f}` is not valid JSON: {err}", sp)
        if U.field_text(s.get("sys_policy", "")):
            R.add("CP05", "error", "UPG-003!", "screen has `sys_policy`", sp)
    # ---- scripts (SCR-002!, SCR-003!) ----
    for csid, s in scripts.items():
        sp = f"sys_ux_client_script {csid}"
        mp = U.field_text(s.get("macroponent", ""))
        if not mp:
            R.add("CP37", "error", "SCR-002!", "client script has no `macroponent`", sp)
        if sys_id and mp == sys_id:
            if U.field_text(s.get("type", "default")) not in ("default", ""):
                R.add("CP37", "warning", "SCR-002!", f"client script `type` is `{U.field_text(s.get('type'))}`, not `default`", sp)
            code = U.field_text(s.get("script", ""))
            if code and "function handler(" not in code:
                R.add("CP37", "warning", "SCR-002!", "script does not define `function handler({api, event, helpers, imports})`", sp)
            elif code and top_level_code(code):
                R.add("CP43", "error", "SCR-025!", "code stands outside `function handler` (it begins `" + top_level_code(code) + "`); "
                      "the script then does nothing, with no error. Put helper functions inside `handler`", sp)
            if re.search(r"\bwindow\s*\.", code):
                R.add("CP38", "warning", "SCR-003!", "script uses `window` (a client script has none)", sp)
            if "GlideAjax" in code:
                R.add("CP38", "warning", "SCR-003!", "script calls GlideAjax; use a transform broker", sp)


STATE_SET_EVENT = "sn_uxf.MACROPONENT_STATE_UPDATE_REQUESTED"
SET_FROM_PAYLOAD_RX = r"""setState\(\s*['"](\w+)['"]\s*,\s*[^)]*event\.payload\.value"""
CLEAR_RX = r"""setState\(\s*['"]{name}['"]\s*,\s*(?:''|""|null)\s*\)"""


def input_state_checks(comp, parsed, scripts, sys_id, R):
    """CP44 (STATE-006!): a field component whose VALUE_SET writes a client state (the "Set client state parameter"
    handler with a literal propName, or a page script that sets the state from `event.payload.value`) needs (a) its
    `value` bound to that state and, on a page that writes (an EXECUTE operation or a script that calls
    `.execute(`), (b) a clear of the state (`api.setState('<name>', '')`, or the handler with a literal empty value).
    Without (b) a reopened modal shows an empty field while the state keeps the last text, and a second Save with an
    empty field sends the old text (prompt v1.8 rerun, test T4, both paths)."""
    page_scripts = {k: U.field_text(s.get("script", "")) for k, s in scripts.items()
                    if not sys_id or U.field_text(s.get("macroponent", "")) in ("", sys_id)}
    # writes on this page
    writes = False
    for o, _ in iter_values({"c": comp, "i": parsed.get("internal_event_mappings")}):
        op = o.get("operation") if o.get("type") == "DATABROKER_OP" else None
        if isinstance(op, dict) and op.get("operationName") == "EXECUTE":
            writes = True
    writes = writes or any(re.search(r"\.execute\(", c) for c in page_scripts.values())
    # literal clears by the set-state handler anywhere on the page
    handler_clears = set()
    for o, _ in iter_values({"c": comp, "i": parsed.get("internal_event_mappings")}):
        ev = o.get("event") if o.get("type") == "EVENT" else None
        if isinstance(ev, dict) and ev.get("apiName") == STATE_SET_EVENT:
            cont = ((ev.get("payload") or {}).get("container") or {})
            pn, val = cont.get("propName") or {}, cont.get("value") or {}
            if pn.get("type") == "JSON_LITERAL" and val.get("type") == "JSON_LITERAL" and val.get("value") in ("", None):
                handler_clears.add(pn.get("value"))
    for node, p, _, _ in walk(comp, "composition"):
        if not isinstance(node, dict):
            continue
        set_names = set()
        for em in node.get("eventMappings") or []:
            if not isinstance(em, dict) or not str(em.get("sourceEventApiName") or "").endswith("#VALUE_SET"):
                continue
            for t in em.get("targets") or []:
                if not isinstance(t, dict):
                    continue
                ev = t.get("event") if t.get("type") == "EVENT" else None
                if isinstance(ev, dict) and ev.get("apiName") == STATE_SET_EVENT:
                    cont = ((ev.get("payload") or {}).get("container") or {})
                    pn, val = cont.get("propName") or {}, cont.get("value") or {}
                    if pn.get("type") == "JSON_LITERAL" and val.get("type") == "EVENT_PAYLOAD_BINDING":
                        set_names.add(pn.get("value"))
                cs = (t.get("clientScript") or {}).get("sysId") if t.get("type") == "CLIENT_SCRIPT" else None
                if cs and cs in page_scripts:
                    set_names.update(re.findall(SET_FROM_PAYLOAD_RX, page_scripts[cs]))
        for name in sorted(n for n in set_names if n):
            val = (node.get("propertyValues") or {}).get("value") or {}
            addr = ((val.get("binding") or {}).get("address") or []) if isinstance(val, dict) else []
            if not (isinstance(val, dict) and val.get("type") == "STATE_BINDING" and addr[:1] == [name]):
                R.add("CP44", "warning", "STATE-006!", f"`{node.get('elementId')}` writes the client state `{name}` on VALUE_SET, "
                      f"but its `value` is not bound to it; bind `propertyValues.value` to STATE_BINDING [\"{name}\"]", p)
            if writes and name not in handler_clears and not any(re.search(CLEAR_RX.format(name=re.escape(name)), c)
                                                                    for c in page_scripts.values()):
                R.add("CP44", "warning", "STATE-006!", f"nothing clears the client state `{name}` that `{node.get('elementId')}` fills: "
                      f"a second Save with an empty field sends the old text. Add api.setState('{name}', '') to the success "
                      "script (and clear it when a modal opens)", p)


def top_level_code(code, fname="handler"):
    """Code at the top level of a client script other than `function <fname>(...) {...}` and comments
    (SCR-025!: a function declared before `handler` makes the script do nothing, PV11-T4). Returns the first
    piece of such code, or "" when there is none."""
    i, n, depth, out, seen = 0, len(code), 0, [], False
    start = None
    while i < n:
        c = code[i]
        if code.startswith("//", i):
            j = code.find("\n", i); i = n if j < 0 else j + 1; continue
        if code.startswith("/*", i):
            j = code.find("*/", i + 2); i = n if j < 0 else j + 2; continue
        if c in "'\"`":
            j = i + 1
            while j < n and code[j] != c:
                j += 2 if code[j] == "\\" else 1
            if depth == 0:
                out.append(code[i:j + 1])
            i = j + 1; continue
        if depth == 0 and code.startswith(f"function {fname}", i) and not seen:
            seen = True
            j = code.find("(", i)
            if j < 0:
                return code[i:i + 40]
            pd = 0
            while j < n:                      # skip the parameter list, which may hold `{api, event}`
                pd += {"(": 1, ")": -1}.get(code[j], 0)
                j += 1
                if pd == 0:
                    break
            j = code.find("{", j)
            if j < 0:
                return code[i:i + 40]
            i, depth = j + 1, 1; continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
        elif depth == 0 and not c.isspace() and c != ";":
            if start is None:
                start = i
            out.append(c)
        i += 1
    if not out:
        return ""
    return " ".join(code[start:start + 40].split()) if start is not None else "".join(out)[:40]


def context_from_records(records, catalog, keys, keys_source):
    by_table = {}
    for r in records:
        by_table.setdefault(r["table"], []).append(r)
    rows = lambda t: {r["sys_id"]: dict(r["fields"], sys_id=r["sys_id"]) for r in by_table.get(t, [])}
    brokers = {}
    for t in by_table:
        if t.startswith("sys_ux_data_broker"):
            brokers.update(rows(t))
    return dict(scripts=rows("sys_ux_client_script"), screens=list(rows("sys_ux_screen").values()),
                events=rows("sys_ux_event"), brokers=brokers, catalog=catalog, keys=keys, keys_source=keys_source,
                set_ids={r["sys_id"] for r in records})


def check_records(records, catalog, R, prefix="", target_rows=None, copied=()):
    """Check every page row of a record list (used by check_update_set.py too). target_rows: rows already on the
    target (named by the checks, not checked). copied: sys_ids of pages copied from a stock page."""
    keys, src = resolved_key_set()
    ctx = context_from_records(list(target_rows or []) + list(records), catalog, keys, src)
    copied = set(copied or ())
    n = 0
    for r in records:
        if r["table"] != "sys_ux_macroponent":
            continue
        f = dict(r["fields"], sys_id=r["sys_id"])
        if U.field_text(f.get("category", "page")) not in ("page", "sub_page") and "composition" not in f:
            continue
        n += 1
        sub = U.Report("")
        c = dict(ctx, sys_id=r["sys_id"], copied=r.get("copied_page") is True or r["sys_id"] in copied)
        c["screens"] = [s for s in ctx["screens"] if U.field_text(s.get("macroponent", "")) == r["sys_id"]]
        check_page(f, c, sub)
        R.extend(sub.items, prefix=f"{prefix}page {r['sys_id']} ({U.field_text(f.get('name', ''))})")
    # a theme for one experience (G1) that sets the Unified Navigation header variable (THM-015, v1.1 issue R25)
    g1 = {U.ref_value(r["fields"].get("theme", "")) for r in records if r["table"] == "m2m_app_config_theme"}
    for r in records:
        if r["table"] == "sys_ux_theme" and r["sys_id"] in g1:
            th = U.field_text(r["fields"].get("theme", ""))
            if "--now-unified-nav_header--background-color" in th and "--now-canvas-header-container--background-color" not in th:
                R.add("CP42", "warning", "THM-015", "this theme of one experience sets `--now-unified-nav_header--background-color`, which a "
                      "portal page does not read (the header stays white); write `--now-canvas-header-container--background-color`",
                      f"{prefix}sys_ux_theme {r['sys_id']}")
    return n


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file")
    ap.add_argument("--catalog", default=DEFAULT_CATALOG)
    ap.add_argument("--quiet", action="store_true", help="hide notes")
    ap.add_argument("--target-rows", help="record list of rows already on the target (named, not checked)")
    ap.add_argument("--copied", default="", help="comma list of page sys_ids copied from a stock page")
    ap.add_argument("--old-nodes", action="store_true", help="older 13-key nodes and styles {} are notes (pages you did not write)")
    a = ap.parse_args()
    global OLD_NODES_OK
    OLD_NODES_OK = a.old_nodes
    catalog = load_catalog(a.catalog)
    target = U.load_records(a.target_rows) if a.target_rows else []
    copied = {x.strip() for x in a.copied.split(",") if x.strip()}
    R = U.Report(f"check_page {a.file}")
    try:
        doc = json.load(open(a.file, encoding="utf-8"))
    except ValueError as e:
        R.add("CP00", "error", "PJ-002!", f"input is not valid JSON: {e}")
        print(R.text()); sys.exit(2)
    keys, src = resolved_key_set()
    if isinstance(doc, list):
        records = U.load_records(a.file)
        if check_records(records, catalog, R, target_rows=target, copied=copied) == 0:
            R.add("CP00", "error", "-", "no sys_ux_macroponent page row in the record list")
    else:
        page = doc.get("page") if "page" in doc else doc
        if not isinstance(page, dict) or "composition" not in page:
            R.add("CP00", "error", "-", "no page found: give {\"page\": {...}} or a sys_ux_macroponent row with `composition`")
        else:
            screens = doc.get("screens") or ([doc["screen"]] if doc.get("screen") else [])
            idx = lambda lst: {U.field_text(x.get("sys_id", "")): x for x in lst or []}
            ctx = dict(sys_id=U.field_text(page.get("sys_id", "")), scripts=idx(doc.get("client_scripts")),
                       screens=screens, events=idx(doc.get("events")), brokers=idx(doc.get("brokers")),
                       catalog=catalog, keys=keys, keys_source=src, set_ids=set())
            check_page(page, ctx, R)
    print(R.text(show_info=not a.quiet))
    sys.exit(R.code())


if __name__ == "__main__":
    main()
