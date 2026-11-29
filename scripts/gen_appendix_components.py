# Builds monograph/appE-components.md from the toolbox sweep catalogue (test B1-06).
# Run: python3 -I scripts/gen_appendix_components.py
# Input: tests/uibt/B1-06/catalog.json (486 objects). The script reads this one file and writes one file.
import os as _os
__ROOT__ = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))) + '/'
import json,re,itertools,collections
R=__ROOT__
SRC='tests/uibt/B1-06/catalog.json'
cat=json.load(open(R+SRC))
B=[o for o in cat if o['source']=='builder-written']
D=[o for o in cat if o['source']!='builder-written']

MAXP=40   # property rows shown for one component
MAXE=30   # event rows shown for one component
MAXV=60   # characters of a default value
MAXJ=110  # a JSON object that fits in this many characters stays on one line
CATS={'common':'Common','controls':'Controls','content':'Content','indicator':'Indicator','navigation':'Navigation',
 'data_viz_analytics':'Data viz & analytics','list_form':'List & form','playbook':'Playbook','utilities':'Utilities',
 'others':'Others','layouts':'Layouts (tab Layouts)'}
# Components that get the full node JSON: catalogue label -> why. For a bundle the root node is printed.
FULL={'Heading':'','Button':'','Stylized text':'','Flexbox':'This is the Container definition, added from the tab Layouts.',
 'Grid':'This is the Container definition with a grid layout, added from the tab Layouts.','Image':'','Input':'','Dropdown':'',
 'Record list':'The toolbox has no plain "List" entry. The list entry is this bundle. The JSON below is the root node of the bundle.',
 'Form':'The JSON below is the root node `form_default` of the bundle.','Tabs':'',
 'Single score':'The toolbox does not show "Data visualization" itself. Single score is the data visualization entry that the builder wrote.'}

# ---------- text helpers ----------
def esc(s):
    """Plain text for a table cell: no line breaks, pipes and backticks escaped."""
    s=re.sub(r'\s+',' ',str(s if s is not None else '')).strip()
    return s.replace('\\','\\\\').replace('|','\\|').replace('`','\\`').replace('<','&lt;').replace('>','&gt;')
def code(s):
    """Code span for a table cell. A longer fence is used when the text holds backticks. Pipes are escaped."""
    s=re.sub(r'\s+',' ',str(s)).strip()
    if not s: return ''
    runs=[len(m) for m in re.findall(r'`+',s)]
    f='`'*(max(runs)+1 if runs else 1)
    pad=' ' if runs else ''
    return f+pad+s.replace('|','\\|')+pad+f
def cut(s,n=MAXV):
    return s if len(s)<=n else s[:n-1]+'…'
def jshort(v,n=MAXV):
    return cut(json.dumps(v,ensure_ascii=False,separators=(',',':')),n)
def num(n): return f'{n:,}'
def pj(o,ind=0):
    """Pretty JSON that keeps a small object or list on one line."""
    one=json.dumps(o,ensure_ascii=False,separators=(', ',': '))
    if not isinstance(o,(dict,list)) or not o or len(one)+ind<=MAXJ: return one
    sp=' '*(ind+1)
    if isinstance(o,dict):
        return '{\n'+',\n'.join(sp+json.dumps(k,ensure_ascii=False)+': '+pj(v,ind+1) for k,v in o.items())+'\n'+' '*ind+'}'
    return '[\n'+',\n'.join(sp+pj(v,ind+1) for v in o)+'\n'+' '*ind+']'

# ---------- catalogue helpers ----------
def nodes(o):
    b=o['builder']
    return b['nodes'] if b.get('is_bundle') else [b['node']]
def main_node(o):
    """The node whose property values the entry shows: the single node, or the root node of a bundle that has the most values."""
    ns=nodes(o)
    if not o['builder'].get('is_bundle'): return ns[0]
    roots=[n for n in ns if (n.get('bundleLink') or {}).get('elementType')=='root'] or ns
    return max(roots,key=lambda n:len(n.get('propertyValues') or {}))
def vtype(v):
    if isinstance(v,dict) and isinstance(v.get('type'),str) and v['type'].isupper(): return v['type']
    return 'plain JSON (no type wrapper)'
def written_value(v):
    """Short text of the value the builder wrote."""
    if not isinstance(v,dict): return jshort(v)
    t=v.get('type')
    if t=='JSON_LITERAL': return jshort(v.get('value'))
    if t=='TRANSLATION_LITERAL': return jshort((v.get('value') or {}).get('message'))
    if t in('CONTEXT_BINDING','STATE_BINDING'): return cut('binding to '+'.'.join(str(x) for x in (v.get('binding') or {}).get('address',[])))
    return jshort(v.get('value',v))
PLAIN=['definition','elementId','elementLabel','eventMappings','isHidden','preset','propertyValues','slot','styles']
def differs(v,default):
    """Short text of the written value when it is not the default of the definition; else ''."""
    if not isinstance(v,dict) or v.get('type') not in ('JSON_LITERAL','TRANSLATION_LITERAL'): return ''
    w=v.get('value') if v['type']=='JSON_LITERAL' else (v.get('value') or {}).get('message')
    if w==default: return ''
    if isinstance(default,str):
        try:
            if json.loads(default)==w: return ''
        except ValueError: pass
    return jshort(w,40)
def dangling(o): return [e for e in o['events']['dispatched'] if not e.get('row_exists')]
def defn(o): return o.get('definition') or {}
def trow(o): return o.get('toolbox_row') or {}

out=[]
W=out.append

# ---------- numbers used in the prose ----------
keyc=collections.Counter(len(n) for o in B if not o['builder'].get('is_bundle') for n in nodes(o))
nsingle=sum(keyc.values())
vt=collections.Counter(vtype(v) for o in B for n in nodes(o) for v in (n.get('propertyValues') or {}).values())
bundles=[o for o in B if o['builder'].get('is_bundle')]
layouts=[o for o in B if o['toolbox_categories']==['layouts']]
builtin=[o for o in B if defn(o).get('type')!='MACROPONENT']
internal=[o for o in D if trow(o).get('internal_component')=='true']
refs=sum(len(o['events']['dispatched']) for o in cat)
dang=[(o,e) for o in cat for e in dangling(o)]
cutp=[o for o in B if max(len(o['properties']),len(main_node(o).get('propertyValues') or {}))>MAXP]
cute=[o for o in B if len(o['events']['dispatched'])>MAXE]
head=next(o for o in B if o['label']=='Heading')
tl=next(v for v in head['builder']['node']['propertyValues'].values() if v.get('type')=='TRANSLATION_LITERAL')

# ---------- introduction ----------
W('# Appendix E. Component catalogue\n')
W('## E.1 What this appendix is\n')
W(f'''This appendix lists every component that the UI Builder toolbox knows on one instance. It has {len(cat)} entries.
For each component it gives the properties, the default values, the events and the slots.
A script makes this file. The script is `scripts/gen_appendix_components.py`. It reads `{SRC}`. Do not edit this file by hand.

**How we made the catalogue.** The data comes from test B1-06, the toolbox sweep. We ran it on 2026-11-28 on the personal developer instance dev435256, in the Global scope.
The version was UI Builder 30.1.12. The test did five things:

1. It read the {len(D)+len(B)-len(layouts)-len(builtin)} rows of the table `sys_uib_toolbox_component` and the `sys_ux_macroponent` definitions they point to. It also read the `sys_ux_event` rows.
2. It made an empty experience with 12 empty pages.
3. It read the list that the editor toolbox shows on the tab Components. The list has {len(B)-len(layouts)} different entries.
4. It added every entry to a page in the editor, in toolbox order, and saved. Then it added the {len(layouts)} layouts of the tab Layouts and saved again.
5. It read each page row back from `sys_ux_macroponent.composition` and built the catalogue.

The editor's own code made every node. No page content was written through the Table API.

**The two kinds of entry.**

- **Builder-written** ({len(B)} entries, Part 1). We added the component in the editor, saved the page and read the node back. The node JSON is what UI Builder 30.1.12 really writes. This kind has the {len(B)-len(layouts)} toolbox entries and the {len(layouts)} layouts.
- **From definition, not builder-written** ({len(D)} entries, Part 2). The row is in `sys_uib_toolbox_component`, but the editor toolbox does not show it. So no node could be made. The data comes only from the definition row in `sys_ux_macroponent`.

**Limits. Read these before you use the data.**

- The events come from the field `sys_ux_macroponent.dispatched_events` of the definition. We did not read the Events tab by eye for each component.
- The mandatory marks come from `mandatory` in `sys_ux_macroponent.props` of the definition. We did not check the mandatory mark by eye in the Configure panel.
- We checked the editor's own model against the tables for 37 components. 35 were equal. 2 were different only because the definition names events that have no `sys_ux_event` row. We read the Events tab by eye for 1 component.
- The runtime was not checked. The test shows what the builder writes. It does not show that the 12 pages render.
- The overlay roots (modals, modeless dialogs, popovers) belong to test B1-08. They are in Part 2 only.
- The data is true for this instance and this version. Another instance has other plugins and other rows.

**What we shortened.** The full data is too long for a book. This appendix keeps these limits:

- A default value shows at most {MAXV} characters. A cut value ends with "…".
- A property table shows at most {MAXP} properties. A line below the table gives the count of the rest. This affects {len(cutp)} components ({', '.join(o['label'] for o in cutp)}).
- An event table shows at most {MAXE} events. {('This affects '+', '.join(o['label'] for o in cute)+'.') if cute else 'No component has more, so no event is cut.'}
- The full node JSON is printed for {len(FULL)} components only. In the JSON, a small object stays on one line. Nothing is left out of it.
- Part 2 gives one table row for each component, with no property list.

The full JSON for all {len(cat)} entries is in `{SRC}`. The key `n` there is the catalogue number in this appendix.
''')

# ---------- general rules ----------
W('## E.2 General rules of a builder-written node\n')
W(f'''These rules come from the {nsingle} single nodes and the {len(bundles)} bundles that the builder wrote in test B1-06. Chapter 17b and Chapter 18 use the same facts.

**The 9 keys.** A plain node has exactly 9 keys:

| Key | What the builder writes for a new component |
|---|---|
| `definition` | `{{"id": <sys_id of the sys_ux_macroponent row>, "type": "MACROPONENT"}}` |
| `elementId` | The id of the node on the page. See the rule below. |
| `elementLabel` | The toolbox label plus a space and a number, for example "Button 1". |
| `eventMappings` | `[]` |
| `isHidden` | `{{"type": "JSON_LITERAL", "value": null}}` |
| `preset` | `null` |
| `propertyValues` | One key for each property of the definition. |
| `slot` | `null` |
| `styles` | `null`. A container gets an object. |

Key counts in the catalogue: {', '.join(f'{keyc[k]} node{"s" if keyc[k]!=1 else ""} with {k} keys' for k in sorted(keyc))}.
A node with 8 keys has no `preset` key. Its component has no preset.
A node with more than 9 keys adds `overrides` (it holds a child or slot content), or `overrides`, `extensionPoints` and `items` (Contextual sidebar and Tabs), or `overrides` and `scratchPad` (column layouts), or `conditionals` (Conditional renderer).
An empty slot writes nothing.

**Every property, with its default.** The builder does not write a minimal node. It writes every property of `sys_ux_macroponent.props`, also the ones that nobody changed. Each value has a wrapper with a `type`. The catalogue holds these types:

| Type | Count | When the builder uses it |
|---|---|---|
''' + '\n'.join(f'| {code(t)} | {num(c)} | {w} |' for t,c,w in [(t,c,{
 'JSON_LITERAL':'A plain value: text, number, true or false, null, or a JSON object. The value is the default of the definition.',
 'TRANSLATION_LITERAL':'A property that is marked translatable. The value is an object with `code`, `comment` and `message`.',
 'LIST_CONTAINER':'A JSON list default that holds translatable text. Each item is wrapped again.',
 'MAP_CONTAINER':'A JSON object default that holds translatable text. Each key is wrapped again.',
 'CONTEXT_BINDING':'A default that is a binding to the page context, for example `app.appId` or `session.user`.',
 'STATE_BINDING':'A default that is a binding to a client state parameter, for example `parFilters`.',
 'CLIENT_RESPONSIVE_QUERY':'A value that changes with the screen width, for example `singleColumn` of Resizable panes.',
 }.get(t,'The value has no wrapper: `activeRoute` of Tabs and Contextual sidebar, and an empty `configAria` on three bundle root nodes.')) for t,c in vt.most_common()]) + f'''

**The `code` of a `TRANSLATION_LITERAL`.** The pattern is `global.uxf.<sys_ux_app_config sys_id>.<page sys_ux_macroponent sys_id>.<elementId>.<property>`.
Example from the Heading node: {code(tl['value']['code'])}. The `message` is the default text. The `comment` is an empty string.

**The `elementId` rule.** Take the toolbox label. Make it lower case. Replace each character that is not a letter or a digit with `_`. Add `_` and a number.
"Now Trigger - Create" gives `now_trigger___create_1`. "Analytics Q&A" gives `analytics_q_a_1`. "Email composer (mini)" gives `email_composer__mini__1`.

**The three built-in elements.** Viewport, Conditional renderer and Repeater have no `sys_ux_macroponent` row and no `sys_uib_toolbox_component` row. Their `definition` holds a type name, not a sys_id:
`{{"id": "MACROPONENT_VIEWPORT_HEADLESS", "type": "MACROPONENT_VIEWPORT_HEADLESS"}}`, `{{"id": "CONDITIONAL", "type": "CONDITIONAL"}}` and `{{"id": "REPEATER", "type": "REPEATER"}}`.

**Bundles.** {len(bundles)} toolbox entries are bundles: {', '.join(o['label'] for o in bundles)}. A bundle adds more than one node. It writes three things:

- The page field `sys_ux_macroponent.bundles` gets an entry `{{"definitionId": <bundle sys_id>, "instanceId": "_1", "name": "<label> 1", "useByReference": false}}`.
- Each node of the bundle gets a key `bundleLink` with `bundleInstanceId`, `elementType` ("root" or "member") and `originalElementId`.
- Each controller of the bundle goes to the page field `sys_ux_macroponent.data` with a key `bundleLinks`. This key is a list.

Some bundles open a dialog "Select configuration for ...". With the preselected option, the builder also adds 11 page properties and URL parameters to the route (`sys_ux_app_route.fields` and `sys_ux_app_route.optional_parameters`).

**Column layouts.** The tab Layouts has {len(layouts)} entries. All use the Container definition `d356d14b6e293a3020a244b63d278d8f`.
The 8 column layouts make a node `column_layout_<n>` with a key `scratchPad` (`scratchPad.uib.layout.columnSection`) and child Containers. A child has a random id like `__<random>__column_1`.
The column widths are in `overrides.layout.default.styles["grid-template-columns"]`, for example `50fr 50fr` or `20fr 80fr`.
A column layout writes only two properties: `hideEmptyStateUi` and `slotWrapperBehavior`.
Flexbox and Grid write all 7 Container properties and have no `scratchPad`.

**Inheritance through `extends`.** A definition can name a parent in `sys_ux_macroponent.extends`. Then the builder also writes the properties of the parent.
Single score has 12 properties of its own, but its node has 115 keys. Catalog Item has 15 of its own and 22 keys.
In Part 1, a property that is not in the component's own definition has "not known" in the column Mandatory, because the parent definition is not in the catalogue.
''')

# ---------- Part 1 ----------
W('## E.3 Part 1. Builder-written components\n')
W(f'''This part has {len(B)} entries in toolbox order. An entry can be in more than one toolbox category. It is listed one time, under the first category where the toolbox shows it. The small table names the other categories.

How to read a property table:

- **Written as** is the wrapper type of the value in the node. "not written" means that the definition has the property but the node does not. When the builder wrote a value that is not the default, the cell also gives that value (at most 40 characters).
- **Default value** is `defaultValue` from the definition. For a property that is not in the component's own definition, it is the value that the builder wrote.
- **Mandatory** is "yes" or "no" from the definition, or "not known".

| Toolbox category | Entries listed here |
|---|---|''')
groups=[(k,list(g)) for k,g in itertools.groupby(B,key=lambda o:o['toolbox_categories'][0])]
assert len(groups)==len({k for k,_ in groups}), 'catalogue is not in category order'
for k,g in groups: W(f'| {esc(CATS.get(k,k))} | {len(g)} |')
W('')

def entry(o):
    b=o['builder']; d=defn(o); t=trow(o); isb=bool(b.get('is_bundle')); mn=main_node(o)
    pv=mn.get('propertyValues') or {}
    own=o['properties']; ownnames=[p['name'] for p in own]
    extra=[k for k in pv if k not in ownnames]
    W(f"\n#### {esc(o['label'])}\n")
    if o.get('description'): W(esc(cut(o['description'],240))+'\n')
    W('| Item | Value |\n|---|---|')
    W(f"| Catalogue number | {o['n']} |")
    W(f"| Toolbox category | {esc(', '.join(CATS.get(c,c) for c in o['toolbox_categories']))} |")
    did=code(d.get('id',''))
    if d.get('type')!='MACROPONENT': did+=' (built-in element type, not a sys_id)'
    elif d.get('name') and d['name']!=o['label']: did+=f" ({esc(d['name'])})"
    W(f"| `definition.id` | {did} |")
    if t.get('sys_id'): W(f"| `sys_uib_toolbox_component` sys_id | {code(t['sys_id'])} |")
    if d.get('extends'): W(f"| `sys_ux_macroponent.extends` | {code(d['extends'])} |")
    W(f"| `elementId` | {', '.join(code(e) for e in b['element_ids'])} |")
    W(f"| Properties: in the definition / written | {len(own)} / {len(pv)}{' (on the root node '+code(mn['elementId'])+')' if isb else ''} |")
    if not isb and len(mn)!=9: W(f"| Node keys | {len(mn)}: the 9 plain keys{''.join(' + '+code(k) for k in mn if k not in PLAIN)}{''.join(' - '+code(k) for k in PLAIN if k not in mn)} |")
    W(f"| Bundle | {'yes, '+str(len(nodes(o)))+' nodes' if isb else 'no'} |")
    # bundle parts
    if isb:
        W(f"\nBundle entry in `sys_ux_macroponent.bundles` of the page: {code(json.dumps(b['bundle_entry'],ensure_ascii=False))}.")
        W('\n| Node `elementId` | `bundleLink.elementType` | `definition.id` | Values written |\n|---|---|---|---|')
        for n in nodes(o):
            W(f"| {code(n['elementId'])} | {esc((n.get('bundleLink') or {}).get('elementType') or 'none')} | {code(n['definition']['id'])} | {len(n.get('propertyValues') or {})} |")
        dr=b.get('data_resources_added') or []
        if dr: W('\nControllers added to `sys_ux_macroponent.data`: '+', '.join(f"{code(x.get('elementId'))} ({esc(x.get('elementLabel'))})" for x in dr)+'.')
    if b.get('config_dialog'): W('\nDialog: '+esc(b['config_dialog']))
    # properties
    rows=[]
    for p in own:
        v=pv.get(p['name'])
        rows.append((p['name'], vtype(v) if p['name'] in pv else ('not on the root node' if isb else 'not written'), jshort(p.get('defaultValue')), 'yes' if p.get('mandatory') else 'no', differs(v,p.get('defaultValue')) if p['name'] in pv else ''))
    for k in extra: rows.append((k, vtype(pv[k]), written_value(pv[k]), 'not known', ''))
    if rows:
        W('\n| Property | Written as | Default value | Mandatory |\n|---|---|---|---|')
        for nme,ty,dv,m,df in rows[:MAXP]:
            W(f"| {code(nme)} | {code(ty) if ty.isupper() else esc(ty)}{', value '+code(df) if df else ''} | {code(dv)} | {m} |")
        if len(rows)>MAXP: W(f"\nThe table shows the first {MAXP} of {len(rows)} properties. {len(rows)-MAXP} more are in `{SRC}`.")
        if extra and own: W(f"\n{len(extra)} of the written keys are not in the component's own definition. They are at the end of the list.")
        elif extra and isb: W('\nThe bundle definition has no properties. The table shows the values on the root node.')
    else:
        W('\nProperties: none.')
    # events
    ev=o['events']['dispatched']
    if ev:
        W('\n| Event label | API name |\n|---|---|')
        for e in ev[:MAXE]:
            if e.get('row_exists'): W(f"| {esc(e.get('label'))} | {code(e.get('api_name'))} |")
            else: W(f"| (no `sys_ux_event` row; the editor does not list it) | sys_id {code(e['sys_id'])} |")
        if len(ev)>MAXE: W(f"\nThe table shows the first {MAXE} of {len(ev)} events.")
    else:
        W('\nEvents: none.')
    # slots
    s=o.get('slots') or {}
    sl=s.get('definition_available_slots') or []
    kids={k:v for k,v in (s.get('node_slot_children') or {}).items() if v}
    if sl: W('\nSlots: '+', '.join(code(x) for x in sl)+'.')
    if kids and not isb:
        W('\nChild nodes that the builder made: '+', '.join(code(x) for v in kids.values() for x in (v if isinstance(v,list) else [y for z in v.values() for y in z]))+'.')
    # full JSON
    if o['label'] in FULL:
        W(f"\nFull node JSON as the builder wrote it. {FULL[o['label']]}".rstrip()+'\n')
        W('```json\n'+pj(mn)+'\n```')

for k,g in groups:
    W(f"\n### {CATS.get(k,k)} ({len(g)} entries)")
    for o in g: entry(o)

# ---------- Part 2 ----------
W('\n## E.4 Part 2. Components from the definition only\n')
nonint=[o for o in D if o not in internal]
W(f'''This part has {len(D)} entries. Each one has a row in `sys_uib_toolbox_component`, but the editor toolbox does not show it. The builder wrote no node for them.
{len(internal)} rows have `sys_uib_toolbox_component.internal_component` = true. {len(nonint)} rows do not, and the toolbox hides them for another reason.
The column "Why hidden" gives the reason when the tables show one. "not known" means that the tables give no reason.
The column "Category" is the exact value of `sys_ux_macroponent.category`. The columns "Props" and "Events" are counts from the definition.
`{SRC}` holds the full property list of each entry. It also holds predicted default property values. A rule made these values. The builder did not write them.
''')
def why(o):
    t=trow(o); c=(defn(o).get('category') or '')
    r=[]
    if t.get('internal_component')=='true': r.append('`internal_component` = true')
    if t.get('group') or t.get('group_category'):
        r.append('chart type of the data visualization group'+(f" ({esc(t['group_category'])})" if t.get('group_category') else ''))
    if c in ('modal','popover','modeless_dialog','modeless_dialog_bundle'): r.append('overlay ('+c.replace('_',' ')+')')
    if c=='client_state_data_broker': r.append('data broker row, not a visual component')
    if not r and defn(o).get('id')=='d356d14b6e293a3020a244b63d278d8f': r.append('Container definition; the tab Layouts adds it')
    return '; '.join(r) or 'not known'
def bucket(o):
    t=trow(o); c=(defn(o).get('category') or '').lower()
    if t.get('internal_component')!='true':
        if t.get('group') or t.get('group_category'): return 0
        if c in ('modal','popover','modeless_dialog','modeless_dialog_bundle'): return 1
        if c=='client_state_data_broker': return 2
        return 3
    if c=='component': return 4
    if c in ('primitive','primitives'): return 5
    return 6
BN=['Chart types of the data visualization group (not internal)','Overlays: modals, popover and modeless dialogs (not internal)',
 'Data broker rows (not internal)','Other rows that are not internal','Internal rows, definition category "component"',
 'Internal rows, definition category "primitive" or "primitives"','Internal rows, other definition categories']
for i,name in enumerate(BN):
    g=[o for o in D if bucket(o)==i]
    if not g: continue
    W(f'\n### {name} ({len(g)} entries)\n')
    W('| n | Label | Definition name | `definition.id` | Category | Props | Events | Why hidden |\n|---|---|---|---|---|---|---|---|')
    for o in g:
        d=defn(o)
        W(f"| {o['n']} | {esc(o['label'])} | {esc(d.get('name','')) if d.get('name')!=o['label'] else 'same'} | {code(d['id']) if d.get('id') else 'none: `sys_uib_toolbox_component.macroponent` is empty'} | {code(d.get('category') or '')} | {len(o['properties'])} | {len(o['events']['dispatched'])} | {why(o)} |")

# ---------- counts ----------
W('\n## E.5 Counts and dangling event references\n')
W('| What | Count |\n|---|---|')
for a,c in [('Entries in the catalogue',len(cat)),('Builder-written entries (Part 1)',len(B)),
 ('of these: toolbox entries with a `sys_uib_toolbox_component` row',sum(1 for o in B if trow(o).get('sys_id'))),
 ('of these: built-in elements (Viewport, Conditional renderer, Repeater)',len(builtin)),
 ('of these: layouts of the tab Layouts',len(layouts)),('of these: bundles',len(bundles)),
 ('Entries from the definition only (Part 2)',len(D)),('of these: `internal_component` = true',len(internal)),
 ('of these: not internal, hidden for another reason',len(nonint)),
 ('Properties in the definitions of Part 1',sum(len(o['properties']) for o in B)),
 ('Properties in the definitions of Part 2',sum(len(o['properties']) for o in D)),
 ('Property values in the builder-written nodes',sum(vt.values())),
 ('References in `sys_ux_macroponent.dispatched_events`, all entries',refs),
 ('of these: in Part 1',sum(len(o['events']['dispatched']) for o in B)),
 ('References that point to no `sys_ux_event` row',len(dang)),
 ('Components printed with the full node JSON',len(FULL))]:
    W(f'| {a} | {num(c)} |')
W(f'''
**The {len(dang)} dangling event references.** A definition can name an event sys_id in `sys_ux_macroponent.dispatched_events` that has no row in `sys_ux_event`. The editor does not list such an event. So a generator must not offer it as a trigger.
The {len(dang)} references are in {len({o['n'] for o,_ in dang})} components.

| n | Component | Part | Event sys_id with no `sys_ux_event` row |
|---|---|---|---|''')
for o,e in dang: W(f"| {o['n']} | {esc(o['label'])} | {'1' if o in B else '2'} | {code(e['sys_id'])} |")

txt='\n'.join(out)+'\n'
open(R+'monograph/appE-components.md','w').write(txt)

# ---------- self check: every table row has the column count of its header ----------
bad=0; cols=None; fence=False
for i,l in enumerate(txt.split('\n'),1):
    if l.startswith('```'): fence=not fence; cols=None; continue
    if fence or not l.startswith('|'): cols=None; continue
    n=len(re.findall(r'(?<!\\)\|',l))
    if cols is None: cols=n
    elif n!=cols: bad+=1; print('column mismatch, line',i,':',l[:100])
print(txt.count('\n'),'lines;',len(B),'builder-written;',len(D),'from definition;',bad,'bad table rows')
