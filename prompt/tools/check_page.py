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
A sys_ux_macroponent row with `category` `controller` gets the checks of its bindings, state and scripts, not those of a
page row (extends, layout), since v1.10.
JSON fields may be JSON text (as stored) or JSON objects.

Exit code: 0 clean (notes allowed), 1 warnings, 2 errors.
The component catalogue (prompt/tools/catalog.json, a compact copy of test B1-06) is read when present, for the slot
and component checks. Each check has an id (CP..; P.. before prompt v1.4), a severity and the ledger rule it enforces (prompt/LEDGER.md).
"""
import argparse, json, os, re, sys
sys.dont_write_bytecode = True  # leave no __pycache__ in the prompt folder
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
CONTAINER_ID = "d356d14b6e293a3020a244b63d278d8f"
CHILD_STYLE_WORDS = ("gap", "flex-wrap", "align-items", "justify-content")   # the outer element of a Container drops these
STYLIZED_TEXT, AUDIO_PLAYER = "4335ba6dca80378f7ba7a67cd6667bec", "48058b886ca5dc3a5cb3f5de8bc2f40c"
LOOK_UP_RECORDS = "b997a84053021010cbc2ddeeff7b1228"   # "Look up multiple records": each field of a row is an object


def load_catalog(path):
    if not path or not os.path.exists(path):
        return None
    cat = {}
    for e in json.load(open(path, encoding="utf-8")):
        d = e.get("definition") or {}
        if d.get("id"):
            slots = (e.get("slots") or {}).get("definition_available_slots") or []
            cat[d["id"]] = dict(label=e.get("label", ""), slots=slots,
                                props={p["name"] for p in e.get("properties") or [] if isinstance(p, dict) and "name" in p},
                                presets=set(e.get("presets") or []))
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
    """Yield (node, path, parent, container) for every node at every depth (PJ-005!)."""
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

    # CP04 page row fields (PJ-001!, UPG-003!); a controller of your own is not a page (v1.10)
    controller = U.field_text(page.get("category", "")) == "controller"
    if controller:
        R.add("CP04", "info", "PJ-001!", "`category` is `controller`: not a page; only its bindings, state and scripts are checked", "category")
    elif "category" in page and U.field_text(page["category"]) not in ("page", "sub_page"):
        R.add("CP04", "error", "PJ-001!", f"`category` is `{U.field_text(page['category'])}`; a page needs `page`", "category")
    if not controller and "extends" in page and U.field_text(page["extends"]) != U.PAGE_TEMPLATE:
        R.add("CP04", "error", "PJ-001!", f"`extends` must be the Page Template {U.PAGE_TEMPLATE}", "extends")
    if "schema_version" in page and U.field_text(page["schema_version"]) != "1.0.0":
        R.add("CP04", soft("error"), "PJ-001!", "`schema_version` must be 1.0.0" + (" (stock form of the copied page)" if copied else ""), "schema_version")
    for f in ("category", "extends", "schema_version"):
        if f not in page and not controller:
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
        if old == ["extensionPoints"] and (node.get("definition") or {}).get("type") == "MACROPONENT_VIEWPORT":
            old = []     # v1.10: tabs from a page collection name it in `extensionPoints` (Appendix H.4 (4), OPS-1)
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
        # CP49 words about the place of the children in the styles of a Container (LAY-017, v1.10)
        if isinstance(st, dict) and isinstance(d, dict) and d.get("id") == CONTAINER_ID and isinstance((node.get("overrides") or {}).get("layout"), dict):
            inner = node["overrides"]["layout"]
            pairs = [("default", st.get("default"), (inner.get("default") or {}).get("styles"))]
            for q in st.get("queries") or []:
                same = next((x for x in inner.get("queries") or [] if isinstance(x, dict) and x.get("queryId") == q.get("queryId")), {}) if isinstance(q, dict) else {}
                pairs.append(("queries", q.get("styles") if isinstance(q, dict) else None, (same.get("layout") or {}).get("styles")))
            for where, outer, own in pairs:
                lost = [k for k in CHILD_STYLE_WORDS if isinstance(outer, dict) and outer.get(k) not in (None, "") and outer[k] != (own or {}).get(k)]
                if lost:
                    R.add("CP49", soft("warning"), "LAY-017", f"Container `styles.{where}` holds " + ", ".join(f"`{k}`" for k in lost)
                          + f": no effect there (the children stand in an inner element); write this in `overrides.layout.{where}`, in its `styles`", p)
        # CP52 the preset belongs to another component (CMP-015, v1.10)
        pre = node.get("preset")
        if isinstance(pre, dict) and isinstance(d, dict) and pre.get("id"):
            row = ctx.get("presets", {}).get(pre["id"])
            owners = {U.field_text(row.get("component", ""))} - {""} if row is not None else {
                c for c, e in (cat or {}).items() if pre["id"] in e.get("presets", ())}
            if owners and d.get("id") not in owners and not (row and U.field_text(row.get("allow_extended_component", "")) == "true"):
                R.add("CP52", "error", "CMP-015", f"preset {pre['id']} belongs to component {', '.join(sorted(owners))}, not to `definition.id` "
                      f"{d.get('id')}; use that component, or a preset of this one", p)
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
    if controller:
        pass
    elif layout is None:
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
            if isinstance(n.get("hoistedContent"), dict):   # utility panel or dock (v1.10: this was an error)
                R.add("CP17", "info", "CMP-005", f"root `{e}` has `hoistedContent` and is not in the layout: the right form of a utility panel or dock", "layout.default.items")
            elif e in modal_refs or OVERLAY_RX.search(lab):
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
    # CP45 a value per breakpoint without `value` (LAY-013!, v1.10): the server stops and the page is white
    for f in ("composition", "data", "internal_event_mappings"):
        for o, q in iter_values(parsed.get(f), f):
            if o.get("type") == "CLIENT_RESPONSIVE_QUERY" and not isinstance(o.get("value"), dict):
                R.add("CP45", "error", "LAY-013!", "CLIENT_RESPONSIVE_QUERY has no `value` object: the whole page is white, with an empty console. "
                      "Write {\"type\": \"CLIENT_RESPONSIVE_QUERY\", \"value\": {\"default\": ..., \"queries\": [...]}}", q)
    # CP54 the name `root` (ID-043!, v1.10): the top node of every page has it, and the browser code then calls itself with no end
    for f in ("composition", "data"):
        for o, q in iter_values(parsed.get(f), f):
            if o.get("elementId") == "root" and "definition" in o:
                R.add("CP54", "error", "ID-043!", "elementId `root` is the name of the top node of the page: the page stays at \"Loading...\", "
                      "with an empty console. Use another name, such as `page_root`", q)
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
        if mode not in READ_MODES and not (mode is None and t == "CONTROLLER"):   # a dialog controller has none (H.4 (7))
            R.add("CP22", "warning", "DATA-015", f"`readEvaluationMode` `{mode}` is not EAGER or EXPLICIT", p)
        mut = d.get("id") in U.MUTATING_STOCK_BROKERS
        br = ctx.get("brokers", {}).get(d.get("id"))
        if br is not None and U.field_text(br.get("mutates_server_data", "")) == "true":
            mut = True
        if mut and mode == "EAGER":
            R.add("CP22", "error", "DATA-009!", "a data resource that writes runs EAGER (it writes on every page load); use EXPLICIT", p)
        for k in ("definition", "elementId", "elementLabel", "eventMappings", "inputValues", "readEvaluationMode"):
            if k not in dent and not (k == "readEvaluationMode" and t == "CONTROLLER"):
                R.add("CP23", "warning", "DATA-013", f"data entry has no `{k}`", p)
    # ---- targets and bindings over the whole page JSON ----
    scripts = ctx.get("scripts", {})
    dispatched = set(comma_list(page.get("dispatched_events", "")))
    screens = ctx.get("screens") or []
    screen_maps = " ".join(U.field_text(s.get("event_mappings", "")) for s in screens)
    state_names = {s.get("name") for s in parsed.get("state_properties") or [] if isinstance(s, dict)}
    prop_names = {s.get("name") for s in parsed.get("props") or [] if isinstance(s, dict)}
    scan = {k: parsed.get(k) for k in ("composition", "data", "internal_event_mappings", "keyboard_shortcuts")}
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
                elif csid and U.field_text(scripts[csid].get("type", "")) != "transform":
                    R.add("CP37", "warning", "SCR-008", f"the property names client script {csid}, whose `type` is not `transform`", q)
                continue
            if t == "CLIENT_SCRIPT" or "scriptSysId" in o:
                csid = (o.get("clientScript") or {}).get("sysId") if t == "CLIENT_SCRIPT" else o.get("scriptSysId")
                if not csid:
                    R.add("CP24", "error", "SCR-001!", "CLIENT_SCRIPT target with no `clientScript.sysId`", q)
                elif csid not in scripts:
                    R.add("CP24", soft("error"), "SCR-001!", f"client script {csid} is not in the given script rows" +
                          ("" if scripts else " (no script rows were given)"), q)
                else:
                    if U.field_text(scripts[csid].get("type", "")) == "transform":
                        R.add("CP37", "warning", "SCR-002!", f"a handler names client script {csid}, whose `type` is `transform`, not `default`", q)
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
                if op.get("operationName") not in ("REFRESH", "EXECUTE") and not str(op.get("operationName")).startswith("UXF#"):   # UXF#...: a controller (H.4 (7))
                    R.add("CP30", soft("warning"), "DATA-002!", f"operationName `{op.get('operationName')}` is not REFRESH or EXECUTE", q)
            if t == "DATA_OUTPUT_BINDING":
                addr = (o.get("binding") or {}).get("address") or []
                if addr and addr[0] not in data_ids:
                    R.add("CP31", "error", "DATA-008!", f"DATA_OUTPUT_BINDING address starts with `{addr[0]}`, not a data elementId", q)
            if t == "STATE_BINDING":
                addr = (o.get("binding") or {}).get("address") or []
                if addr and addr[0] not in state_names:
                    R.add("CP32", "warning", "STATE-005", f"STATE_BINDING names `{addr[0]}`, not a `state_properties` name", q)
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
    shortcut_script_checks(parsed, scripts, R)
    concat_checks(comp, parsed, data_ids, R)
    media_checks([(n, p) for n, p, _, _ in nodes if n is not None], R)
    if not controller:
        page_timer_checks(page, parsed, scripts, ctx.get("includes") or {}, screens, sys_id, R)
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
            kind = U.field_text(s.get("type", "")) or "default"
            code = U.field_text(s.get("script", ""))
            if kind not in ("default", "transform"):
                R.add("CP37", "warning", "SCR-002!", f"client script `type` is `{kind}`, not `default` or `transform`", sp)
            if kind == "transform":                       # the script of a computed property (P19), not a handler
                if code and not re.search(r"\bfunction\s+evaluateProperty\s*\(", code):
                    R.add("CP37", "warning", "SCR-008", "a `transform` script does not define `function evaluateProperty({api, helpers})`", sp)
            elif code and "function handler(" not in code:
                R.add("CP37", "warning", "SCR-002!", "script does not define `function handler({api, event, helpers, imports})`", sp)
            elif code and top_level_code(code):
                R.add("CP43", "error", "SCR-025!", "code stands outside `function handler` (it begins `" + top_level_code(code) + "`); "
                      "the script then does nothing, with no error. Put helper functions inside `handler`", sp)
            bare = strip_js(code)
            if re.search(r"\bwindow\s*\.", bare):
                R.add("CP38", "warning", "SCR-003!", "script uses `window` (a client script has none)", sp)
            if "GlideAjax" in bare:
                R.add("CP38", "warning", "SCR-003!", "script calls GlideAjax; use a transform broker", sp)
            script_text_checks(code, bare, sp, R)


STATE_SET_EVENT = "sn_uxf.MACROPONENT_STATE_UPDATE_REQUESTED"
TEXT_FIELDS = {"bb0f92e8d7eff1590624bfe69d316f23", "d667a5e769598b2e5c6e92ebe73394f6",      # Input, Textarea (both seen in a browser)
               "0a530a398537e35bae12515e081fb62b", "b14f0ac8bb74ad073bee48ebdc206756"}      # Input password, Input URL (same rule in their code)
SET_FROM_PAYLOAD_RX = r"""setState\(\s*['"](\w+)['"]\s*,\s*[^)]*event\.payload\.value"""
CLEAR_RX = r"""setState\(\s*['"]{name}['"]\s*,\s*(?:''|""|null)\s*\)"""


def input_state_checks(comp, parsed, scripts, sys_id, R):
    """CP44 (STATE-006!): a field component whose VALUE_SET writes a client state (the "Set client state parameter"
    handler with a literal propName, or a page script that sets the state from `event.payload.value`) needs (a) its
    `value` bound to that state and, on a page that writes (an EXECUTE operation or a script that calls
    `.execute(`), (b) a clear of the state (`api.setState('<name>', '')`, or the handler with a literal empty value).
    Without (b) a reopened modal shows an empty field while the state keeps the last text, and a second Save with an
    empty field sends the old text (prompt v1.8 rerun, test T4, both paths).
    CP58 (STATE-006!): such a field is a text field with `required` true, no `manageInvalid` and no INVALID_SET handler."""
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
        set_names, scripted = set(), False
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
                    scripted = scripted or "setState(" in page_scripts[cs]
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
        # CP58 a required text field that the user empties is invalid, and an invalid field sends no VALUE_SET (v1.10, PV110-PROBE)
        def literal(prop):
            v = (node.get("propertyValues") or {}).get(prop)
            return v.get("value") if isinstance(v, dict) and v.get("type") == "JSON_LITERAL" else None if v is None else "bound"
        if (set_names or scripted) and (node.get("definition") or {}).get("id") in TEXT_FIELDS and literal("required") is True \
                and literal("manageInvalid") in (None, False) \
                and not any(isinstance(em, dict) and em.get("targets") and str(em.get("sourceEventApiName") or "").endswith("#INVALID_SET")
                            for em in node.get("eventMappings") or []):
            R.add("CP58", "warning", "STATE-006!", f"`{node.get('elementId')}` is `required` and fills "
                  f"{'the client state `' + ', '.join(sorted(str(n) for n in set_names)) + '`' if set_names else 'a client state'} on VALUE_SET: when the user empties it, no VALUE_SET comes, the state "
                  "keeps the old text, and a Save sends it. Add `manageInvalid` true and `invalid` false", p)


# ---- text of client scripts (v1.10) ----
def strip_js(code):
    """The same text with comments, strings and regular expressions blanked (same length, `${...}` of a template kept)."""
    out, i, n = list(code), 0, len(code)
    stack = []          # brace depth at each open `${`
    depth = 0

    def blank(a, b):
        for k in range(a, min(b, n)):
            if out[k] != "\n":
                out[k] = " "

    def template(j):    # j: first character inside the template text; -> index after "`" or after "${"
        a = j
        while j < n:
            if code[j] == "\\":
                j += 2
                continue
            if code[j] == "`":
                blank(a, j)
                return j + 1
            if code.startswith("${", j):
                blank(a, j)
                stack.append(depth)
                return j + 2
            j += 1
        blank(a, n)
        return n
    while i < n:
        c = code[i]
        if code.startswith("//", i) or code.startswith("/*", i):
            j = code.find("\n", i) if code[i + 1] == "/" else code.find("*/", i + 2)
            j = n if j < 0 else j if code[i + 1] == "/" else j + 2
            blank(i, j)
            i = j
        elif c in "'\"":
            j = i + 1
            while j < n and code[j] != c and code[j] != "\n":
                j += 2 if code[j] == "\\" else 1
            blank(i + 1, j)
            i = j + 1
        elif c == "`":
            i = template(i + 1)
        elif c == "/" and re.search(r"(^|[(,=:\[!&|?{};+\-*%~^<>]|\breturn|\btypeof)\s*$", "".join(out[max(0, i - 40):i])):
            j, cls = i + 1, False
            while j < n and code[j] != "\n" and (cls or code[j] != "/"):
                cls = True if code[j] == "[" else False if code[j] == "]" else cls
                j += 2 if code[j] == "\\" else 1
            blank(i + 1, j)
            i = j + 1
        elif c == "{":
            depth += 1
            i += 1
        elif c == "}" and stack and stack[-1] == depth:
            stack.pop()
            i = template(i + 1)
        else:
            depth -= c == "}"
            i += 1
    return "".join(out)


def js_args(bare, i):
    """bare[i] is "(": -> (list of the argument texts, index after the closing parenthesis)."""
    depth, j, a, args = 0, i, i + 1, []
    while j < len(bare):
        c = bare[j]
        if c in "([{":
            depth += 1
        elif c in ")]}":
            depth -= 1
            if depth == 0:
                return args + [bare[a:j].strip()], j + 1
        elif c == "," and depth == 1:
            args.append(bare[a:j].strip())
            a = j + 1
        j += 1
    return args + [bare[a:].strip()], len(bare)


def local_functions(bare):
    """{name: (start, end) of the body} of the functions that a script declares by name (also `const f = (...) => ...`)."""
    out = {}
    for m in re.finditer(r"\bfunction\s+(\w+)\s*\(|\b(?:const|let|var)\s+(\w+)\s*=\s*(?:async\s+)?(?:function\s*\w*\s*(?=\()|(?=\(|\w+\s*=>))", bare):
        i = m.end() - 1 if m.group(1) else m.end()
        if bare[i:i + 1] == "(":
            _, i = js_args(bare, i)
        else:
            i += re.match(r"\w*", bare[i:]).end()
        rest = re.match(r"\s*(=>)?\s*", bare[i:])
        if m.group(2) and not rest.group(1) and "function" not in m.group(0):
            continue                                       # `const x = (a + b)`: not a function
        i += rest.end()
        if bare[i:i + 1] == "{":
            depth, j = 0, i
            while j < len(bare):
                depth += (bare[j] == "{") - (bare[j] == "}")
                j += 1
                if depth == 0:
                    break
        else:
            depth, j = 0, i
            while j < len(bare):
                if bare[j] in "([{":
                    depth += 1
                elif bare[j] in ")]}":
                    depth -= 1
                if depth < 0 or (depth == 0 and bare[j] in ";,"):
                    break
                j += 1
        out[m.group(1) or m.group(2)] = (i, j)
    return out


def js_timers(bare):
    """[(kind, callback text, delay text)] for each setTimeout and setInterval call."""
    out = []
    for m in re.finditer(r"\b(setTimeout|setInterval)\s*(?=\()", bare):
        args, _ = js_args(bare, m.end())
        out.append((m.group(1), args[0] if args else "", args[1] if len(args) > 1 else ""))
    return out


NO_GLOBAL = {"setTimeout": r"\s*\(", "setInterval": r"\s*\(", "clearTimeout": r"\s*\(", "clearInterval": r"\s*\(", "fetch": r"\s*\(",
             "document": r"\s*[.\[]", "globalThis": r"\b", "crypto": r"\s*\.", "performance": r"\s*\.", "window": r"\b(?!\s*[.:])",
             "localStorage": r"\s*[.\[]", "sessionStorage": r"\s*[.\[]", "navigator": r"\s*[.\[]", "location": r"\s*[.\[]",
             "requestAnimationFrame": r"\s*\(", "alert": r"\s*\(", "confirm": r"\s*\(", "prompt": r"\s*\("}


def strict_refused(code, bare):
    """True when a 'use strict' stands at the start of a function whose parameters are not plain names (CP55)."""
    for m in re.finditer(r"""(['"])use strict\1""", code):
        if bare[m.start()] != m.group(1):
            continue                                       # inside a comment or another string
        head = re.sub(r"""(?:(['"]) *\1\s*;?\s*)+$""", "", bare[:m.start()].rstrip()).rstrip()   # other directives before it
        if not head.endswith("{"):
            continue
        head = re.sub(r"\s*=>$", "", head[:-1].rstrip())
        if not head.endswith(")"):
            continue
        depth, j = 0, len(head)
        while j:
            j -= 1
            depth += (head[j] == ")") - (head[j] == "(")
            if depth == 0:
                break
        if re.search(r"[{\[=]|\.\.\.", head[j:]) and not re.search(r"\b(?:if|for|while|switch|catch|with)\s*$", head[:j]):
            return True
    return False


def script_text_checks(code, bare, where, R):
    """CP47: a global name that a client script does not have (SCR-003!). CP48: `api.state` read in code that runs
    later (SCR-026!): `api` holds a copy of the state from the start of the handler. bare: strip_js(code).
    CP48 reports a read in the callback itself. A function that the callback names is reported only when the old value
    must do harm: it writes the same state, or it starts itself again."""
    if strict_refused(code, bare):                         # CP55 (SCR-032)
        R.add("CP55", "error", "SCR-032", "'use strict' stands in a function that has `{ }`, `[ ]`, `...` or a default value in its brackets: "
              "\"Illegal 'use strict' directive in function with non-simple parameter list\", and the script does not run. Take the line out", where)
    names = []
    for name, after in NO_GLOBAL.items():
        own = (rf"\b(?:const|let|var|function)\s+{name}\b|[{{,]\s*(?:\w+\s*:\s*)?{name}\s*(?:,[^{{}}()]*)?\}}\s*(?:=|\)|,)"
               rf"|\([^()]*\b{name}\b[^()]*\)\s*(?:=>|\{{)|\b{name}\s*=>")
        if re.search(rf"(?<![\w$.]){name}{after}", bare) and not re.search(own, bare):
            names.append(name)
    if names:
        timers = [x for x in names if "Timeout" in x or "Interval" in x]
        R.add("CP47", "warning", "SCR-003!", "script uses " + ", ".join(f"`{x}`" for x in names) + ": a client script has no such global name"
              + (" (use `helpers.timing.setTimeout(fn, ms)` and `helpers.timing.clearTimeout(id)`)" if timers else ""), where)
    funcs = local_functions(bare)
    state_rx = re.compile(r"\bapi\s*\.\s*state\b")

    def harms(name):
        i, j = funcs[name]
        body = bare[i:j]
        if not state_rx.search(body):
            return False
        read = set(re.findall(r"\bapi\s*\.\s*state\s*\.\s*(\w+)", body))
        for m in re.finditer(r"\{([^{}]*)\}\s*=\s*api\s*\.\s*state\b", body):
            read |= {x.split(":")[0].split("=")[0].strip() for x in m.group(1).split(",")}
        again = any(re.search(rf"(?<![\w$.]){name}\b", cb) for _, cb, _ in js_timers(body))
        return again or bool(read & set(re.findall(r"""setState\(\s*['"](\w+)['"]""", code[i:j])))

    def reads(text):
        named = {text} if re.fullmatch(r"\w+", text) else set(re.findall(r"(?<![\w$.])(\w+)\s*\(", text))
        return bool(state_rx.search(text)) or any(n in funcs and harms(n) for n in named)
    later = [(k, cb) for k, cb, _ in js_timers(bare)]
    for m in re.finditer(r"\.\s*then\s*(?=\()", bare):
        later += [("then", x) for x in js_args(bare, m.end())[0]]
    old = {}                                               # {name: the state that it is a copy of, None for all of `api.state`}
    for m in re.finditer(r"\b(?:const|let|var)\s+(?:\{([^{}]*)\}|(\w+))\s*=\s*api\s*\.\s*state\b(?:\s*\.\s*(\w+))?", bare):
        for x in (m.group(1) or "").split(","):
            state, _, own = x.split("=")[0].partition(":")
            if state.strip() and not m.group(3):
                old[(own or state).strip()] = state.strip()
        if m.group(2):
            old[m.group(2)] = m.group(3)

    def copies(cb):
        i = bare.find(cb)
        for m in re.finditer(r"\bsetState\s*(?=\()", cb):
            args, _ = js_args(cb, m.end())
            name = re.match(r"""\(\s*['"](\w+)['"]""", code[i + m.end():])
            if name and len(args) > 1 and not re.match(r"(?:async\s+)?(?:function\b|\w+\s*=>|\([^()]*\)\s*=>)", args[1]) and any(
                    re.search(rf"(?:(?<=\.\.\.)|(?<![\w$.])){x}\b" + ("" if of else rf"\s*\.\s*{name.group(1)}\b"), args[1]) and of in (None, name.group(1))
                    for x, of in old.items()):
                return True
        return False
    kinds = sorted({k for k, cb in later if reads(cb) or copies(cb)})
    if kinds:
        R.add("CP48", "warning", "SCR-026!", "`api.state` is read in code that runs later (" + ", ".join(f"`{k}`" for k in kinds)
              + "): it is a copy from the start of the handler. Use `api.setState('<name>', ({currentValue}) => ...)`", where)


def includes_of(row, includes):
    """The client script includes that a script row names, also through another include (rows of the list only)."""
    todo, seen = comma_list(row.get("includes", "")), {}
    while todo:
        i = todo.pop()
        if i in includes and i not in seen:
            seen[i] = includes[i]
            todo += comma_list(includes[i].get("includes", ""))
    return seen


def timer_repeats(bare, cb):
    """True when the callback of a setTimeout reaches (also through other functions) a function that sets a timer with
    a callback that comes back to it, or when the callback is a name that the script does not declare as a function."""
    funcs = local_functions(bare)

    def reach(text):
        todo, seen = [text], set()
        while todo:
            for x in set(re.findall(r"(?<![\w$.])\w+", todo.pop())) & set(funcs) - seen:
                seen.add(x)
                todo.append(bare[slice(*funcs[x])])
        return seen
    if re.fullmatch(r"\w+", cb) and cb not in funcs:
        return True
    return any(f in reach(t) for f in reach(cb) for _, t, _ in js_timers(bare[slice(*funcs[f])]))


def page_timer_checks(page, parsed, scripts, includes, screens, sys_id, R):
    """CP51 (EVT-028!): a page of a workspace stays alive after the user leaves it, and its timers go on. A page that
    runs an interval, a timer of 1 second or more, or a timer with a delay that is not a plain number needs a
    MACROPONENT_PROPERTY_CHANGED handler and a page property `screen`. Short one-time timers (focus, tab name) are
    left alone, and so are sub-pages and pages of another shell than the Workspace App Shell."""
    if U.field_text(page.get("category", "page")) == "sub_page":
        return
    parents = {U.field_text(s.get("parent_macroponent", "")) for s in screens} - {""}
    if parents and U.SHELL_WORKSPACE not in parents:
        return
    found = []
    for csid, s in scripts.items():
        if sys_id and U.field_text(s.get("macroponent", "")) not in ("", sys_id):
            continue
        for row in [s, *includes_of(s, includes).values()]:
            bare = strip_js(U.field_text(row.get("script", "")))
            for kind, cb, delay in js_timers(bare):
                const = re.search(rf"\bconst\s+{delay}\s*=\s*(\d+)\s*[;,\n]", bare) if re.fullmatch(r"\w+", delay) else None
                num = re.fullmatch(r"\d+", const.group(1) if const else delay)
                if kind == "setInterval" or ((delay and not num) or (num and int(num.group()) >= 1000)) and timer_repeats(bare, cb):
                    found.append(U.field_text(row.get("name", "")) or csid)
    if not found:
        return
    lacks = []
    if not any("MACROPONENT_PROPERTY_CHANGED" in k and v for k, v in (parsed.get("internal_event_mappings") or {}).items()):
        lacks.append("no `MACROPONENT_PROPERTY_CHANGED` handler in `internal_event_mappings`")
    if not any(isinstance(x, dict) and x.get("name") == "screen" for x in parsed.get("props") or []):
        lacks.append("no `screen` entry in `props`")
    if lacks:
        R.add("CP51", "warning", "EVT-028!", f"the page starts a timer (script {', '.join(sorted(set(found)))}) and has " + " and ".join(lacks)
              + ": the timer goes on after the user leaves the page. Stop it when `screen.isActive` turns false", "internal_event_mappings")


def shortcut_script_checks(parsed, scripts, R):
    """CP50 (EVT-031): a script that only `keyboard_shortcuts` names is not sent to the browser."""
    def named(*fields):
        return {(o.get("clientScript") or {}).get("sysId") for f in fields for o, _ in iter_values(parsed.get(f))
                if o.get("type") == "CLIENT_SCRIPT" and isinstance(o.get("clientScript"), dict)}
    for csid in sorted(x for x in named("keyboard_shortcuts") - named("composition", "data", "internal_event_mappings") if x):
        R.add("CP50", "warning", "EVT-031", f"client script {csid} ({U.field_text(scripts.get(csid, {}).get('name', '')) or 'name not known'}) is named only in "
              "`keyboard_shortcuts`: the browser never gets it, and the key does nothing. Name it in a component or page event too, "
              "or let the shortcut send a page event that the page handles", "keyboard_shortcuts")


def concat_checks(comp, parsed, data_ids, R):
    """CP53 (PJ-038): an object as an operand of CONCAT gives an empty text. Only what the page itself proves: a
    literal object, a state whose first value is an object there, the whole output, row or field of "Look up multiple
    records", and the same through the item of a repeater or inside STRING and SLICE (the form seen empty, OPS-1)."""
    first = {}
    for s in parsed.get("state_properties") or []:
        iv = s.get("initialValue") if isinstance(s, dict) else None
        if isinstance(iv, dict) and iv.get("type") == "JSON_LITERAL":
            first[s.get("name")] = iv.get("value")

    def at(v, address):
        for a in address:
            if isinstance(v, dict) and a in v:
                v = v[a]
            elif isinstance(v, list) and isinstance(a, int) and 0 <= a < len(v):
                v = v[a]
            else:
                return None
        return v

    def is_object(o, item):
        t, b = o.get("type"), o.get("binding") if isinstance(o.get("binding"), dict) else {}
        addr = b.get("address") if isinstance(b.get("address"), list) else []
        if t == "JSON_LITERAL":
            return isinstance(o.get("value"), dict)
        if t == "STATE_BINDING" and addr:
            return isinstance(at(first.get(addr[0]), addr[1:]), dict)
        if t == "DATA_OUTPUT_BINDING" and addr:
            return data_ids.get(addr[0]) == LOOK_UP_RECORDS and (len(addr) == 1 or (
                len(addr) in (3, 4) and addr[1] == "results" and str(addr[2]).isdigit()))
        if t == "REPEATER_ITEM_BINDING" and b.get("category") == "value" and item is not None:
            if item == "row":
                return len(addr) <= 1
            return isinstance(at(item, addr), dict)
        return False

    def item_of(rw):
        if not isinstance(rw, dict):
            return None
        b = rw.get("binding") if isinstance(rw.get("binding"), dict) else {}
        addr = b.get("address") or []
        if rw.get("type") == "DATA_OUTPUT_BINDING" and len(addr) == 2 and addr[1] == "results" and data_ids.get(addr[0]) == LOOK_UP_RECORDS:
            return "row"
        lst = rw.get("value") if rw.get("type") == "JSON_LITERAL" else at(first.get(addr[0]), addr[1:]) if rw.get("type") == "STATE_BINDING" and addr else None
        return lst[0] if isinstance(lst, list) and lst else None

    def go(o, path, item):
        if isinstance(o, list):
            for i, v in enumerate(o):
                go(v, f"{path}[{i}]", item)
            return
        if not isinstance(o, dict):
            return
        if "repeatWith" in o:
            item = item_of(o["repeatWith"])
        tr = o.get("transform") if o.get("type") == "CLIENT_TRANSFORM" else None
        if isinstance(tr, dict) and tr.get("operator") == "CONCAT":
            for x in (tr.get("operands") or {}).get("container") or []:
                while isinstance(x, dict) and isinstance(x.get("transform"), dict) and x["transform"].get("operator") in ("STRING", "SLICE"):
                    x = ((x["transform"].get("operands") or {}).get("container") or [None])[0]
                if isinstance(x, dict) and is_object(x, item):
                    b = x.get("binding") or {}
                    R.add("CP53", "warning", "PJ-038", f"CONCAT joins an object ({x.get('type')} {json.dumps(b.get('address', x.get('value')))}): the whole text can stay empty. "
                          "Bind a plain value, such as the `displayValue` of the field", path)
        for k, v in o.items():
            go(v, f"{path}.{k}", item)
    go(comp, "composition", None)
    go(parsed.get("data"), "data", None)
    go(parsed.get("internal_event_mappings"), "internal_event_mappings", None)


def media_checks(nodes, R):
    """CP56 (CMP-027): more than one address in the literal `sources` of an Audio player, or ENDED of a player mapped on
    a page with two or more players. CP57 (CMP-023): the literal `css` of a Stylized text begins with `:host` or an at-rule."""
    def of(cid):
        return [(n, p) for n, p in nodes if isinstance(n.get("definition"), dict) and n["definition"].get("id") == cid]

    def literal(n, name):
        v = (n.get("propertyValues") or {}).get(name)
        return v.get("value") if isinstance(v, dict) and v.get("type") == "JSON_LITERAL" else None
    players = of(AUDIO_PLAYER)
    for n, p in players:
        src = literal(n, "sources")
        if isinstance(src, list) and len(src) > 1:
            R.add("CP56", "warning", "CMP-027", f"`sources` of an Audio player holds {len(src)} addresses: they are joined with a comma "
                  "into one address that does not load. Write exactly one", p)
        if len(players) > 1 and any(isinstance(m, dict) and m.get("targets") and str(m.get("sourceEventApiName")).endswith("#ENDED")
                                    for m in n.get("eventMappings") or []):
            R.add("CP56", "warning", "CMP-027", f"ENDED of an Audio player is mapped, and the page has {len(players)} players: the event can come "
                  "from the wrong player. Use a timer", p)
    for n, p in of(STYLIZED_TEXT):
        css = literal(n, "css")
        first = re.match(r"(?:\s|/\*.*?\*/)*(:host\b|@[\w-]+)", css, re.S) if isinstance(css, str) else None
        if first:
            R.add("CP57", "warning", "CMP-023", f"the `css` of a Stylized text begins with `{first.group(1)}`: the component puts `div ` before the "
                  "first rule, and that rule is lost. Put a `p { ... }` rule first", p)


def screen_parent_checks(records, R, prefix=""):
    """CP46 (OVL-018): one page in two screens of ONE collection with different parents: the second parent shows
    "No content available.". The same page in screens of different collections is a normal stock form."""
    seen = {}
    for r in records:
        if r["table"] == "sys_ux_screen":
            f = lambda k: U.field_text(r["fields"].get(k, ""))
            if f("macroponent") and f("screen_type") and f("parent_macroponent"):
                seen.setdefault((f("macroponent"), f("screen_type")), {}).setdefault(f("parent_macroponent"), r["sys_id"])
    for (mp, st), parents in seen.items():
        if len(parents) > 1:
            R.add("CP46", "error", "OVL-018", f"page {mp} stands in {len(parents)} screens of collection {st} with different `parent_macroponent` values ("
                  + ", ".join(parents) + "); only one parent shows it, the other says \"No content available.\". Write the page, its screen and its route once for each parent",
                  f"{prefix}sys_ux_screen " + ", ".join(parents.values()))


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
                events=rows("sys_ux_event"), includes=rows("sys_ux_client_script_include"),
                presets=rows("sys_ux_component_preset"), brokers=brokers, catalog=catalog, keys=keys, keys_source=keys_source,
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
    screen_parent_checks(list(target_rows or []) + list(records), R, prefix)
    for r in records:      # an include runs in the same place as a page script (CP47, CP48)
        if r["table"] == "sys_ux_client_script_include":
            code = U.field_text(r["fields"].get("script", ""))
            script_text_checks(code, strip_js(code), f"{prefix}sys_ux_client_script_include {r['sys_id']}", R)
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
                       includes=idx(doc.get("includes")), presets=idx(doc.get("presets")),
                       catalog=catalog, keys=keys, keys_source=src, set_ids=set())
            check_page(page, ctx, R)
    print(R.text(show_info=not a.quiet))
    sys.exit(R.code())


if __name__ == "__main__":
    main()
