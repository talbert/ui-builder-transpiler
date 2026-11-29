# Builds monograph/appD-sources.md (Appendix D, source register) from the notes, the clones and the Share files.
# It reads the sources as text only and runs nothing from them. Run: python3 -I scripts/gen_appendix_sources.py
# The one-line descriptions are written by hand in the lists below. build.sh does not call this script.
import os as _os
__ROOT__ = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))) + '/'
import re, os, glob, json, subprocess, collections
R = __ROOT__
chfiles = sorted(glob.glob(R + 'monograph/ch*.md'))
def chkey(f):
    return os.path.basename(f)[2:5].rstrip('-')
lines = {chkey(f): open(f).read().split('\n') for f in chfiles}
text = {k: '\n'.join(v) for k, v in lines.items()}
ORDER = list(lines.keys())
def chname(k):
    return k.lstrip('0') or '0'
def tagcount(tag):
    return sum(len(re.findall(r'\[' + tag + r'[^\]]*\]', t)) for t in text.values())
def named(pats, flags=re.I, need=None):
    out = {}
    for k in ORDER:
        n = 0
        for l in lines[k]:
            if need and not any(w in l for w in need):
                continue
            n += sum(len(re.findall(p, l, flags)) for p in pats)
        if n:
            out[k] = n
    return out
def usecell(c, zero):
    if not c:
        return zero
    return 'Named in chapter' + ('s ' if len(c) > 1 else ' ') + ', '.join(chname(k) for k in c) + (f' ({sum(c.values())} mentions)' if sum(c.values()) > 1 else ' (1 mention)')
def esc(s):
    return s.replace('|', '-').replace('\n', ' ').strip()

# ---------- GitHub and GitLab clones ----------
def clone(d):
    cfg = open(d + '/.git/config').read()
    url = re.search(r'url = (\S+)', cfg).group(1)
    url = re.sub(r'\.git$', '', url)
    dt = subprocess.run(['git', '-C', d, 'log', '-1', '--format=%cs'], capture_output=True, text=True).stdout.strip()
    return url, dt
NOTE_A = 'notes/github/uib-app-anatomy.md'
NOTE_C = 'notes/github/custom-components-and-theming.md'
NOTE_S = 'notes/sdk/uipage-and-examples.md'
OFFICIAL = [
 # dir, what, aliases, flags, note, zero-status
 ('ServiceNowDevProgram__UI-Builder-Conference-Notes-App', 'Exported scoped app. One configurable workspace, 15 routes, 14 pages.', [r'Conference[- ]Notes'], re.I, NOTE_A, None),
 ('ServiceNowDevProgram__911-Dispatcher-Workspace', 'Exported scoped app. Two workspaces, 15 pages, mobile and playbook records.', [r'911[- ]Dispatch'], re.I, NOTE_A, None),
 ('ServiceNowDevProgram__Menu-Generating-Operations-Program-Widget-Experience-Page', 'Exported scoped app. One portal experience, 28 pages, GraphQL data brokers, a theme.', [r'Menu[- ]Generating(?![\w -]*Custom[- ]Component)', r'MGOPW'], re.I, NOTE_A, None),
 ('ServiceNowDevProgram__Menu-Generating-Operations-Program-Widget-Custom-Component', 'Source of one custom component, "Menu Builder". The README shows a deploy with `snc ui-component`.', [r'Menu[- ]Generating[\w -]*Custom[- ]Component', r'menu-builder-uic'], re.I, NOTE_C, None),
 ('ServiceNowDevProgram__now-experience-component-examples', 'Six sample custom components from 2020.', [r'now-experience-component-examples', r'component[- ]examples repo'], re.I, NOTE_C, None),
 ('ServiceNowDevProgram__uib-component-events-blog', 'One small component that sends one event to UI Builder.', [r'uib-component-events-blog', r'events[- ]blog'], re.I, NOTE_C, None),
 ('ServiceNowDevProgram__theme-tools', 'A web site with the theme hook catalogue, release differences and a theme JSON validator.', [r'theme-tools'], re.I, NOTE_C, None),
 ('ServiceNow__sdk', 'The public home of the Fluent SDK: a README and an agent skill. It holds no SDK source code.', [r'ServiceNow/sdk\b(?!-)', r'ServiceNow__sdk\b(?!-)'], 0, NOTE_S, None),
 ('ServiceNow__sdk-examples', 'Example Fluent applications. They are pinned to SDK 4.12.0.', [r'sdk-examples', r'SDK examples repo'], re.I, NOTE_S, None),
 ('ServiceNowDevProgram__ServiceNow-SDK-CC-Starter', 'A template of Claude Code skills for SDK work. It holds no application code.', [r'CC[- ]Starter'], re.I, NOTE_S, None),
 ('ServiceNow__ExperienceHub', 'A web site of design guides. It holds no ServiceNow records. Two guides are relevant: canvas choice and theming.', [r'Experience ?Hub'], re.I, NOTE_A, None),
 ('ServiceNow__a-day-in-the-life-of-a-ux-engineer', 'A React sample application for job candidates. It holds no ServiceNow records.', [r'day[- ]in[- ]the[- ]life'], re.I, NOTE_A, 'Dismissed: the notes found no UX content in it.'),
]
NOTE_M = 'notes/github/community-repos.md'
COMMUNITY = [
 ('MarcMouries__UIB-Examples', 'One experience with dozens of small example pages. The best source of worked page JSON.', [r'UIB-Examples', r'Creator Innovation Gallery', r'x_snc_uib_examples'], None),
 ('dylanlindgren__declarative-actions-demo', 'One declarative action for each surface: form, field, list, related list, card and more.', [r'declarative-actions-demo', r'podcast'], None),
 ('dylanlindgren__nextform', '"NextForm": wizard forms that a custom controller drives. The only controller and preset that an author built.', [r'nextform', r'x_snc_nf'], None),
 ('ServiceNowNextExperience__QuizNow-Component', 'A quiz custom component, with its source and its deployed records in one place.', [r'QuizNow[- ]Component'], None),
 ('ServiceNowNextExperience__QuizNow-Application', 'The application around the quiz: a workspace, a player experience and GraphQL data brokers.', [r'QuizNow(?![- ]Component)'], None),
 ('ServiceNowNextExperience__flt-mgmt', 'A fleet management workspace from the Next Experience team.', [r'flt-mgmt', r'fleet management'], None),
 ('ServiceNowNextExperience__hacktoberfest22-recipes', 'A recipe portal on the Portal App Shell, built by many people.', [r'hacktoberfest22-recipes', r'recipes? (repo|portal|app)'], None),
 ('JoaPul__freelance-platform', 'A marketplace with a portal, a workspace and four themes. It has the most data brokers.', [r'freelance'], None),
 ('ServiceNow__Grant-Award-Program-Management', 'A public sector application from ServiceNow: a workspace and a portal.', [r'Grant[- ]Award', r'Grants? (app|repo)'], None),
 ('UKHomeOffice__CDIO_Dashboard', 'Dashboard pages for managers, fed by REST data brokers.', [r'CDIO', r'sn_ciodashboard'], None),
 ('dalestubblefield__next-cool-themes', 'A Next Experience theme with more than ten colour variants.', [r'next-cool-themes', r'DaleNow'], None),
 ('kunalkhatri__loop91-ui-components', 'Six custom components in the newer deploy format.', [r'loop91'], None),
 ('ServiceNowNextExperience__photobooth', 'A kiosk application built in UI Builder, with many pages.', [r'photobooth(?!-)'], None),
 ('ServiceNowNextExperience__photobooth-core', 'The tables, flows and admin workspace for photobooth.', [r'photobooth-core'], None),
 ('ServiceNowNextExperience__photobooth-uic-camera', 'A camera custom component, with source and records.', [r'photobooth-uic-camera'], None),
 ('DanielMadsenDK__servicenow-helper', 'A helper application with a small workspace, exported in 2025.', [r'servicenow-helper'], None),
 ('IvanBBaev__syncrona', 'A sync tool. Its test files pair Fluent source with built XML.', [r'syncrona'], None),
 ('bdamage__workspace-test', 'A very small Fluent workspace of five source files.', [r'bdamage', r'workspace-test'], None),
 ('sacha4hcas__SN_UIB_Helper', 'UI Builder components written as Fluent `Record()` calls.', [r'SN_UIB_Helper'], None),
 ('Pedr0Leite__sn-hr-erp', 'A Fluent application with a UI page. It has no workspace and no UI Builder record.', [r'sn-hr-erp'], 'Read; low value. No chapter names it.'),
 ('janmoser87__ui-framework-react-wrapper', 'A template for React inside a custom component.', [r'ui-framework-react-wrapper(?!-tool)', r'react[- ]wrapper(?!-tool)'], None),
 ('dylanlindgren__next-ui-mcp', 'A tool server with written guidance on the UI Framework.', [r'next-ui-mcp'], None),
 ('ServiceNowNextExperience__record-watcher-demo', 'One page that reacts when a record changes.', [r'record-watcher'], None),
 ('ServiceNowNextExperience__uic-event-fixer', 'A README only. It records an old bug of `now-cli` that removed event mappings on a new deploy.', [r'uic-event-fixer', r'event[- ]fixer'], None),
 ('bradtiltonnow__simple-todo', 'A legacy Agent Workspace application from 2020, for contrast.', [r'simple-todo'], None),
 ('ServiceNowTechnologyNikhil__Cafeteria-Management-Servicenow', 'A small workspace application. Videos show almost every step that made its records. Notes: `notes/github/cafeteria-app.md`.', [r'Cafeteria'], None),
]
NOTE_G = 'notes/github/community-repos-other-hosts.md'
GITLAB = [
 ('gitlab__michael-haddad1__incatech-help-desk-portal', 'A help desk application from 2022 with two experiences. It is the largest set on GitLab. It holds the table `sys_ux_route_permission`.', [r'incatech'], None),
 ('gitlab__anxelD__stock-servicenow-app', 'A standard template workspace from 2022 over a stocks table.', [r'stock-servicenow-app', r'Stocks App'], 'Read; low value. No chapter names it.'),
 ('gitlab__jon.lind__servicenow-graphql-tutorial', 'A template workspace with one GraphQL data broker.', [r'graphql[- ]tutorial', r'x_530453_gqlt'], None),
 ('gitlab__savithamanigandan10__servicenow-custome-workspace', 'A workspace built by hand in a recent UI Builder (December 2025). The most useful of the seven.', [r'servicenow-custome-workspace', r'ui-builder-custome-app'], None),
 ('gitlab__lukasz.bojara__configuration-verification', 'A legacy Agent Workspace application from 2019, for contrast.', [r'configuration-verification'], 'Read; for contrast only. No chapter names it.'),
 ('gitlab__dinu08642__servicenow_accenture', 'An application with three UI pages. It has no UI Builder page.', [r'servicenow_accenture', r'EcoPulse'], 'Read; not a UI Builder source. No chapter names it.'),
 ('gitlab__vlodis44__servicenow-test-task', 'Five custom components from a 2020 exercise.', [r'servicenow-test-task'], None),
]
ZERO = 'Read; in the notes. No chapter names it.'
def clone_rows(items, base, with_note=True):
    rows = []; n_named = 0
    for it in items:
        if len(it) == 6:
            d, what, pats, flags, note, zero = it
        else:
            d, what, pats, zero = it; flags = re.I; note = None
        url, dt = clone(R + base + d)
        owner, repo = url.rstrip('/').split('/')[-2:]
        c = named(pats, flags)
        if c: n_named += 1
        cell = usecell(c, zero or ZERO)
        r = f'| [{repo}]({url}) | {owner} | {what} | {dt} | {cell} |'
        if with_note and note: r += f' `{note}` |'
        rows.append(r)
    return rows, n_named
off_rows, off_named = clone_rows(OFFICIAL, 'sources/github/')
com_rows, com_named = clone_rows(COMMUNITY, 'sources/github/community/', False)
gl_rows, gl_named = clone_rows(GITLAB, 'sources/github/community/', False)
n_dirs = len([d for d in glob.glob(R + 'sources/github/*') + glob.glob(R + 'sources/github/community/*') if os.path.isdir(d + '/.git')])
assert n_dirs == len(OFFICIAL) + len(COMMUNITY) + len(GITLAB), n_dirs

# ---------- GitHub candidates not cloned ----------
L = open(R + NOTE_M).read().split('\n')
i0 = next(i for i, l in enumerate(L) if l.startswith('## 2. Candidate table'))
i1 = next(i for i, l in enumerate(L) if l.startswith('## 3. '))
cand = []
for l in L[i0:i1]:
    m = re.match(r'\| \[([^\]]+)\]\((https://github\.com/[^)]+)\)', l)
    if not m: continue
    c = [x.strip() for x in l.strip().strip('|').split('|')]
    cand.append(dict(name=m.group(1), url=m.group(2), push=c[2], holds=c[5], cloned=c[6]))
assert len(cand) == 109, len(cand)
def kind(h):
    k = h.split(';')[0]
    return {'exported app XML': 'Exported application XML', 'custom component (now-ui.json)': 'Custom component source',
            'Fluent SDK app': 'Fluent SDK application', 'tooling/other': 'Tool or other'}.get(k, k)
REASON = {
 'empty/blocked tree': 'The file list came back empty.',
 'template-heavy workspace+portal; 25-repo cap': 'Mostly template pages of a workspace and a portal. The cap of 25 clones.',
 'student project, template workspaces; cap': 'A student project with template workspaces. The cap of 25 clones.',
 'small demo of nextform (cloned)': 'A small demo of `nextform`, which we cloned.',
 'portal app, same author/pattern as recipes; cap': 'A portal application with the same author and pattern as `hacktoberfest22-recipes`. The cap of 25 clones.',
 'older fork of flt-mgmt (cloned)': 'An older fork of `flt-mgmt`, which we cloned.',
 'near-duplicate of MarcMouries/UIB-Examples (older copy)': 'An older, nearly equal copy of `MarcMouries/UIB-Examples`, which we cloned.',
 'App Engine Studio template output; cap': 'Template output of App Engine Studio. The cap of 25 clones.',
 'App Engine Studio template output (5 portal templates); cap': 'Template output of App Engine Studio (5 portal templates). The cap of 25 clones.',
 '452 MB; tooling not records': 'Too large (452 MB). It holds a tool, not records.',
 '138 MB, only 3 UIB pages': 'Too large (138 MB) for only 3 UI Builder pages.',
}
notcl = []
for c in cand:
    if '**yes**' in c['cloned']: continue
    if c['name'].startswith('ServiceNowTechnologyNikhil/'): continue  # cloned later from a branch (addendum)
    reason = c['cloned'][3:].strip(' :') if c['cloned'].startswith('no') else c['cloned']
    reason = REASON.get(reason, reason)
    mention = named([r'(?<![\w/-])' + re.escape(c['name'].split('/')[1]) + r'(?![\w-])'], 0)
    if mention: reason = (reason + '. ' if reason else '') + 'Chapter ' + ', '.join(chname(k) for k in mention) + ' names it.'
    notcl.append(f"| [{c['name']}]({c['url']}) | {kind(c['holds'])} | {c['push']} | {esc(reason) if reason else 'No reason in the notes'} |")
n_cl_first = sum(1 for c in cand if '**yes**' in c['cloned'])
assert n_cl_first == 25 and len(notcl) == 83, (n_cl_first, len(notcl))
kinds = collections.Counter(kind(c['holds']) for c in cand if '**yes**' not in c['cloned'] and not c['name'].startswith('ServiceNowTechnologyNikhil/'))

# ---------- GitLab candidates not cloned ----------
G = open(R + NOTE_G).read().split('\n')
g0 = next(i for i, l in enumerate(G) if l.startswith('## 2. Candidate table'))
g1 = next(i for i, l in enumerate(G) if l.startswith('## 3. '))
gl_not = []
for l in G[g0:g1]:
    m = re.match(r'\| \[([^\]]+)\]\((https://gitlab\.com/[^)]+)\)', l)
    if not m: continue
    c = [x.strip() for x in l.strip().strip('|').split('|')]
    if c[5].startswith('**yes**'): continue
    gl_not.append((m.group(1), m.group(2), c[1], c[5]))
assert len(gl_not) == 4, gl_not
GL_NOT_WHY = {'Raj040404/stock-servicenow-app': 'A copy of `anxelD/stock-servicenow-app`, which we cloned.',
              'eSchreurs/servicenow-gitlab-oauth': 'A Fluent application with a UI page. It has no UI Builder content.',
              'chriss94/servicenow-platform-debugger': 'A Fluent application. No file name points to a workspace. We did not read the file contents.',
              'chriss94/blast-radius-analyzer': 'A Fluent application. No file name points to a workspace.'}

# ---------- Share ----------
SH = {
 '7295176-dashboards-reports-manager-a-custom-workspace-built-via-ui-builder': ('A full workspace and a set of portal pages: 37 pages, 125 client scripts, themes, declarative actions.', [r'Dashboards (and|&) Reports Manager', r'\bDRM\b', r'x_104095_dashboa_0', r'dsrm'], None),
 '9885360-codenow': ('A code playground. It is a named application in the Global scope.', [r'CodeNow', r'codenow'], None),
 '1208055-forge-ide': ('An editor for scoped applications. One very large page with 53 client scripts.', [r'Forge IDE', r'x_1738992_forge'], None),
 '1208055-dev-base': ('A workspace with two pages.', [r'Dev Base', r'x_961977_dev_base'], None),
 '8972467-ui-builder-rest-api-integration': ('The smallest complete experience in the set. One page calls a REST message.', [r'REST API Integration'], None),
 '9074784-agent-scratchpad': ('Its own experience, and the same page as a sidebar tab in another workspace.', [r'Agent Scratchpad', r'x_snc_agentpad'], None),
 '9074784-mindful-workspace1': ('One page added to an existing workspace, with a change to its toolbar.', [r'Mindful'], None),
 '2135156-copy-uib-page': ('One UI action that copies a page and its variants.', [r'Copy UIB Page', r'Duplicate Page'], None),
 '4047086-configure-kanban-ui-component-with-dynamic-cards-and-lanes': ('One page with the Kanban Board component and two transform data brokers.', [r'Kanban'], None),
 '1577509-domain-hierarchy-view-in-workspace': ('One page added to Service Operations Workspace. The newest page in the set.', [r'Domain List Viewer', r'Domain hierarchy', r'DomainListViewer'], None),
 '2421893-esignature-approvals-for-workspaces': ('Approve and Reject buttons for the approval form in a workspace. Action records only.', [r'Esign', r'E-?signature'], None),
 '3451236-next-experience-drawer-component': ('A custom component. A tool wrote the file; it is not an export.', [r'\bDRAWER\b', r'Drawer [Cc]omponent', r'x_363288_uib_drawr', r'Next Experience Drawer'], None),
 '5976514-clickable-wrapper-component-for-ui-builder': ('A custom component that makes any component respond to a click.', [r'Clickable Wrapper', r'\bCLICK\b'], None),
 '1906731-tui-image-editor-custom-component': ('A custom component that wraps an image editor.', [r'\bTUI\b'], None),
 '9845223-servicenow-next-experience-ui-themes': ('One theme with colour styles: 8 styles and 15 theme links.', [r'Green, Rose', r'T-UI16', r'theme "Rose"'], None),
 '2483566-polarisnext-experience-theme-generator1': ('A script that builds a theme variant from system properties.', [r'Theme Generator', r'T-GEN'], None),
 '4142867-next-experience-ui-polaris-theme-pack': ('One theme with 8 styles.', [r'Theme Pack', r'T-PACK'], None),
 '6592535-ui22-themes1': ('One theme with 16 styles that copy old UI16 colours.', [r'Retro Collection', r'UI16 Classics', r'T-RETRO'], None),
 '5121264-next-experience-polaris-red-dark-mode': ('One dark colour variant.', [r'Red Dark Mode', r'T-RED', r'Now Red Dark'], None),
 '6290615-nextexperience-theme-quick-switch': ('One UI action that changes the theme.', [r'Quick Switch', r'T-SWITCH'], None),
 '2262252-rollout-next-experience': ('A tool that turns Next Experience on for chosen users.', [r'Rollout Next Experience', r'\bROLLOUT\b'], None),
 '4543964-mention-notifications-in-next-experience': ('A notification for mentions, with a flow.', [r'Mention Notifications', r'\bMENTION\b'], None),
 '3044252-switch-to-service-operation-workspace-from-incident': ('One UI action that opens a record in Service Operations Workspace.', [r'Switch to Service Operation'], 'Read. It holds no UI Builder record. The notes use it for the form of a workspace URL.'),
 '5348398-turn-dashboard-into-platform-analytics-board': ('One UI action and one script include that convert a dashboard.', [r'paconverter', r'Turn Dashboard into', r'parBoardConvertUtils'], 'Read. It holds no UI Builder record. The notes use it for the form of a workspace URL.'),
 '5672333-momentjs-for-configruable-workspaces-wep': ('One UI script that holds a date library.', [r'[Mm]oment\.js\.4WEP', r'momentjs4wep', r'Moment\.js for'], 'Dismissed: it holds no UI Builder record.'),
 '1285939-record-produced-variable-editor': ('A variable editor for the classic UI.', [r'Variable Editor'], 'Dismissed: it holds classic UI records only.'),
 '9815116-projects-for-industrial-workspace': ('One related list row for a workspace view.', [r'Industrial Workspace'], 'Dismissed: it holds one related list row and no UI Builder record.'),
}
metas = {}
for m in glob.glob(R + 'sources/share/files/*/share_meta.json'):
    d = json.load(open(m)); metas[m.split('/')[-2]] = d
assert set(metas) == set(SH), set(metas) ^ set(SH)
SHARE_HOST = 'https://developer.servicenow.com'
share_rows = []; share_named = 0
for slug, (what, pats, zero) in SH.items():
    d = metas[slug]; l = d['list']
    c = named(pats, 0, need=('SHARE', 'Share'))
    if c: share_named += 1
    ver = re.search(r'[?&]v=([^&]+)', l['url']).group(1)
    upd = l['owner_last_updated_on'][:10]
    title = esc(d['title'])
    share_rows.append(f"| [{title}]({SHARE_HOST}{l['url']}) | {l['author']} | {ver} | {l['created_on']} | {upd} | {what} | {usecell(c, zero or 'Read; in the notes. No chapter names it.')} |")
allc = json.load(open(R + 'sources/share/candidates_all.json'))
raw = json.load(open(R + 'sources/share/search_raw.json'))
dl_titles = {d['title'] for d in metas.values()} | {d['list']['title'] for d in metas.values()}
def is_dl(t):
    return any(t == x or t.startswith(x) or x.startswith(t) for x in dl_titles)
rest = [x for x in allc if not is_dl(x['title'])]
assert len(allc) == 126 and len(rest) == 99, (len(allc), len(rest))
rest_rows = [f"| {esc(x['title'])} | {x['date']} | {x['category']} | {', '.join(x['kw'])} |" for x in sorted(rest, key=lambda x: x['title'].lower())]

# ---------- Docs and web ----------
N = open(R + 'notes/web/naming-and-history.md').read().split('\n')
src = {}
for l in N:
    m = re.match(r'- \[([SCG]\d+)\] (.*)', l)
    if m and m.group(1) not in src: src[m.group(1)] = m.group(2)
URLRE = re.compile(r'https?://[^\s)\]>"\'`|,;]+')
def links(s):
    return [u.rstrip('.:') for u in URLRE.findall(s)]
def label(s):
    s = re.split(r':\s*(?:https?://|repo )', s, maxsplit=1)[0]
    return esc(s.rstrip(':').strip())
AREAS = [
 ('UI Builder', ['S2', 'S3', 'S4', 'S5', 'S6']),
 ('UI Builder release notes and Store history', ['S7', 'S8', 'S9', 'S10', 'S11']),
 ('Next Experience, Core UI and theming', ['S12', 'S13', 'S14', 'S15', 'S16', 'S17', 'S18', 'S19', 'S29']),
 ('Configurable Workspace and Workspace Builder', ['S20', 'S21', 'S22', 'S23', 'S24']),
 ('App Engine Studio, ServiceNow Studio and Creator Studio', ['S25', 'S26', 'S27', 'S28']),
 ('Lux', ['S30']),
 ('Platform glossary', ['S31']),
]
doc_rows = []; doc_urls = set()
def mklinks(us):
    return ', '.join(f'[link {i+1}]({u})' if len(us) > 1 else f'[link]({u})' for i, u in enumerate(us))
for area, keys in AREAS:
    for k in keys:
        us = links(src[k]); doc_urls.update(us)
        doc_rows.append(f"| {area} | {label(src[k])} | {(mklinks(us) + (' (the notes say that this URL is inferred from other pages)' if k == 'S10' else '')) if us else 'No URL in the notes (read in the documentation repository)'} |")
O = open(R + 'notes/web/official-docs-uib.md').read()
DOCS = 'https://www.servicenow.com/docs/r/'
assert '`DOCS/` means `https://www.servicenow.com/docs/r/`' in O
refs = sorted({r.rstrip('.') for r in re.findall(r'DOCS/([A-Za-z0-9_./-]+\.html)', O)})
DOC_AREA = collections.OrderedDict()
def area_of(p):
    if p.startswith('application-development/ui-builder'): return 'UI Builder'
    if p.startswith('api-reference/ui-builder'): return 'UI Builder client script API'
    if p.startswith('application-development/workspace-builder'): return 'Configurable Workspace and Workspace Builder'
    if p.startswith('platform-user-interface/') and ('da-' in p or 'declarative' in p): return 'Declarative actions'
    if p.startswith('platform-user-interface/'): return 'Next Experience, Core UI and theming'
    if p.startswith('platform-security'): return 'Security and ACL types'
    if p.startswith('application-development/servicenow-sdk'): return 'Fluent SDK (official documentation)'
    if p.startswith('api-reference/server-api-reference'): return 'Next Experience, Core UI and theming'
    return 'Application development, general'
for p in refs:
    u = DOCS + p; doc_urls.add(u)
    doc_rows.append(f"| {area_of(p)} | `{p.split('/')[-1]}` | [link]({u}) |")
react = 'https://www.servicenow.com/docs/r/application-development/ui-development-react.html'
assert react in open(R + NOTE_S).read()
doc_rows.append(f"| Fluent SDK (official documentation) | UI development with React (named in `notes/sdk/uipage-and-examples.md`) | [link]({react}) |"); doc_urls.add(react)
Sn = open(R + 'notes/web/snc-vs-now-cli.md').read()
for u in links(Sn[Sn.index('## Sources'):]):
    if '/docs/r/' in u:
        doc_urls.add(u); doc_rows.append(f"| ServiceNow CLI and custom components | `{u.split('/')[-1]}` | [link]({u}) |")
doc_rows.sort(key=lambda r: r.split('|')[1].strip().lower())
com_rows_web = []; com_urls = set()
for k in sorted((k for k in src if k[0] == 'C'), key=lambda k: int(k[1:])):
    us = links(src[k]); com_urls.update(us)
    parts = [p.strip() for p in src[k].split(',')]
    kindw = parts[0]
    m = re.search(r'"([^"]+)"', src[k]); title = m.group(1) if m else ''
    com_rows_web.append(f"| {kindw} | [{esc(title)}]({us[0]}) | Names and history, the notes for chapter 1 |")
for u in links(Sn[Sn.index('## Sources'):]):
    if '/community/' in u and u not in com_urls:
        com_urls.add(u)
        slug = u.split('/')[-3]
        com_rows_web.append(f"| Community | [{slug}]({u}) | `snc ui-component` and `now-cli` (chapter 12) |")
for u in links(O):
    if '/community/' in u and u not in com_urls:
        com_urls.add(u)
        com_rows_web.append(f"| Community, not official | [{u.split('/')[-3]}]({u}) | The data broker ACL (chapters 5 and 15) |")

# ---------- Web sources of 2026-11-28 (Horizon, Store, developer site, documentation, Community, blogs, Stack Overflow) ----------
# The rows come from three notes files. The description of each page is the text of the notes.
# "Cited" is computed: a chapter cites a page when the chapter text holds its URL (for Community pages: its post number).
W_OFF = open(R + 'notes/web/unsearched-official-2026-11-28.md').read()
W_COM = open(R + 'notes/web/unsearched-community-2026-11-28.md').read()
W_NEW = open(R + 'notes/web/README-new-sources.md').read()
W_CHK = R + 'notes/web/recheck-official-2026-11-28.md'
# Pages of search 1 that were opened again in a browser tab (see the recheck file).
RECHECKED = set('C1 C3 C4 C5 C9 C10 C11 C12 C14 C15 C17 C18 C19 C20 C21 C23 C24 C27 C28 C29 C30 C31 C33 C34 C36 C37 C38 '
                'D1 D2 D3 D4 D5 D7 D8 D10 D11 D12 D13 D14 D15 S1 S2 S3 S4 V3 V4'.split())
def wkey(u):
    u = u.rstrip('.:')
    if '/community/' in u and re.search(r'/(?:m-p|ta-p|ba-p|td-p)/\d+', u):
        return 'community#' + '/'.join(u.split('/community/')[1].split('/')[:2])   # one key for one thread, whatever post number the link has
    return re.sub(r'^https?://(www\.)?', '', u)
# A page of the notes that a chapter links by another address (the address that the site resolved to, or the English page).
ALIASES = {
 'https://www.servicenow.com/docs/r/u1slaAtcFiiXFQcd9RcR_A/jx_RJDfExtODMj9NAs7alA': 'https://www.servicenow.com/docs/r/zurich/release-notes/rn-summary-deprecated-info.html',
 'https://www.servicenow.com/docs/r/8_SIK58xmFJIEc2bL5YTYg/YdCcOcW_CVaxjYsC633wbQ': 'https://www.servicenow.com/docs/r/australia/release-notes/rn-summary-deprecated-info.html',
 'https://www.servicenow.com/docs/r/MlbQAgTiiiMOLOw9T36wJg/NVBZu6hdeXQUAMXg3g6yhQ': 'https://www.servicenow.com/docs/r/zurich/it-service-management/workforce-optimization-for-it-service-management/customize-wfo-itsm-page.html',
}
ALIAS_KEYS = {wkey(v) for v in ALIASES.values()}
TITLE_FIX = {'store.servicenow.com/store/apps?q=App%20Shell': 'Store search for "App Shell"'}
def cited_in(u):
    ks = {wkey(u)} | ({wkey(ALIASES[u])} if u in ALIASES else set()); hit = []
    for c in ORDER:
        for cu in URLRE.findall(text[c]):
            if wkey(cu) in ks:
                hit.append(c); break
    return hit
def citecell(u):
    h = cited_in(u)
    return ('Yes: chapter' + ('s ' if len(h) > 1 else ' ') + ', '.join(chname(c) for c in h)) if h else 'No; in the notes only'
def wgroup(u):
    if 'horizon.servicenow.com' in u: return 'Horizon Design System site'
    if 'store.servicenow.com' in u or 'apprepo.service-now.com' in u: return 'ServiceNow Store'
    if 'developer.servicenow.com' in u: return 'ServiceNow developer site'
    if 'servicenow.com/docs/' in u: return 'Official documentation'
    if 'servicenow.com/community/' in u: return 'ServiceNow Community'
    if 'stackoverflow.com' in u: return 'Stack Overflow'
    if 'gist.github.com' in u: return 'GitHub gists'
    return 'Blogs and other sites'
WTAG = {'Horizon Design System site': '[DOC]', 'ServiceNow Store': '[DOC]', 'ServiceNow developer site': '[DOC]', 'Official documentation': '[DOC]',
        'ServiceNow Community': '[COMM]', 'Stack Overflow': '[COMM]', 'GitHub gists': '[COMM]', 'Blogs and other sites': '[COMM]'}
def who_role(s):
    s = s.lower()
    if 'employee' in s and ('user' in s or 'accepted answer' in s or 'repl' in s): return 'Users, with a reply of a ServiceNow employee'
    if 'employee' in s or s.strip() == 'official': return 'ServiceNow employee'
    if 'official (reply)' in s or 'official (poster)' in s: return 'Thread with a post of a ServiceNow employee'
    if 'practitioner' in s or 'consultant' in s: return 'Practitioner'
    return 'Forum users'
web2 = collections.OrderedDict()   # key -> dict(url, group, title, what, date, who, search, code)
def addweb(u, title, what, date, who, search, code=''):
    u = u.rstrip('.:'); k = wkey(u)
    if k in web2: return
    web2[k] = dict(url=u, group=wgroup(u), title=esc(title), what=esc(what), date=esc(date), who=who, search=search, code=code)
# search 1: four tables with a code in the first cell
for l in W_OFF.split('\n'):
    m = re.match(r'\| ([CDSV]\d+) \| (https?://\S+) \| (.*)\|\s*$', l)
    if not m: continue
    code, u = m.group(1), m.group(2)
    cells = [c.strip() for c in m.group(3).split(' | ')]
    if code[0] == 'C':   title, date, who, what = cells[0], cells[1], who_role(cells[2]), cells[3]
    elif code[0] == 'D': title, date, who, what = cells[0], cells[1], 'ServiceNow', cells[2]
    elif code[0] == 'S': title, date, who, what = 'Store listing "' + cells[0] + '"', cells[1], 'ServiceNow', cells[2]
    else:                title, date, who, what = cells[0], cells[1], 'ServiceNow', cells[2]
    addweb(u, title, what, date, who, 1, code)
# search 2: one table; the first cell is a number
for l in W_COM.split('\n'):
    m = re.match(r'\| (\d+) \| (.*)\|\s*$', l)
    if not m: continue
    cells = [c.strip() for c in m.group(2).split(' | ')]
    if len(cells) < 6: continue
    us = links(cells[0])
    t = re.search(r'\("([^"]+)"\)', cells[0])
    for u in us:
        title = t.group(1) if t else (u.rstrip('/').split('/')[-3] if '/community/' in u else u.rstrip('/').split('/')[-1].split('?')[0])
        addweb(u, title, cells[4], cells[3], 'ServiceNow' if cells[5].strip() == 'official' and '/community/' not in u else who_role(cells[5]), 2)
# the hand list of the fold of search 2 (URLs only)
for u in links(W_NEW):
    addweb(u, u.rstrip('/').split('/')[-3] if '/community/' in u else u.rstrip('/').split('/')[-1].split('?')[0], 'Named in `notes/web/README-new-sources.md`', '', 'ServiceNow' if WTAG[wgroup(u)] == '[DOC]' else 'Forum users', 2)
# pages that a chapter links and that no notes table lists (for example a page address that the site resolved to)
WEB_HOSTS = ('horizon.servicenow.com', 'store.servicenow.com', 'developer.servicenow.com/dev.do#!/reference', 'developer.servicenow.com/dev.do#!/guides',
             'servicenow.com/docs/', 'servicenow.com/community/', 'stackoverflow.com', 'myuibcorner.com', 'hashnode.dev', 'jessems.com', 'dev.to/')
known_old = {wkey(u) for u in doc_urls | com_urls}
for c in ORDER:
    for cu in URLRE.findall(text[c]):
        cu = cu.rstrip('.:')
        if any(h in cu for h in WEB_HOSTS) and wkey(cu) not in web2 and wkey(cu) not in known_old and wkey(cu) not in ALIAS_KEYS:
            addweb(cu, TITLE_FIX.get(wkey(cu)) or (cu.rstrip('/').split('/')[-3] if '/community/' in cu else cu.rstrip('/').split('/')[-1].split('?')[0]),
                   'Linked from a chapter. The page was read in a browser on 2026-11-28; it has no row in a notes table.', '', 'ServiceNow' if WTAG[wgroup(cu)] == '[DOC]' else 'Forum users', 0)
WGROUPS = ['Horizon Design System site', 'Official documentation', 'ServiceNow Store', 'ServiceNow developer site', 'ServiceNow Community', 'Stack Overflow', 'Blogs and other sites', 'GitHub gists']
web2_rows = {g: [] for g in WGROUPS}
web2_cited = {g: 0 for g in WGROUPS}
for k, d in web2.items():
    cc = citecell(d['url'])
    if cc.startswith('Yes'): web2_cited[d['group']] += 1
    if d['code'] in RECHECKED or d['search'] == 0: chk = 'yes'
    elif d['search'] == 2 and d['group'] == 'Horizon Design System site': chk = 'no; search 2 read it in a browser'
    elif d['search'] == 2 and d['group'] == 'Stack Overflow': chk = 'no; search 2 read it through the public site API'
    else: chk = 'no'
    alias = f" (also at [this address]({ALIASES[d['url']]}), which the chapters use)" if d['url'] in ALIASES else ''
    web2_rows[d['group']].append(f"| [{d['title']}]({d['url']}){alias} | {d['date'] or 'no date in the notes'} | {d['who']} | {d['what']} | {chk} | {cc} |")
web2_total = len(web2); web2_cited_total = sum(web2_cited.values())
KBS = re.findall(r'KB\d{7}', W_COM + W_OFF)
KBS = sorted(set(KBS))

# ---------- counts ----------
def nch(tag):
    return sum(1 for t in text.values() if re.search(r'\[' + tag + r'[^\]]*\]', t))
T = {t: tagcount(t) for t in ['GH', 'SHARE', 'DOC', 'NPM', 'SDK', 'COMM', 'TEST', 'PDI', 'UNSURE']}
vid_rows = sum(1 for _ in open(R + 'sources/youtube/lists/relevant.txt'))
vid_cited = len({i for t in text.values() for i in re.findall(r'\[VID ([\w-]{11})', t)})
gh_named = off_named + com_named
out = []
w = out.append
w('# Appendix D. Source register\n')
w('This appendix lists every outside source that the research found, apart from the videos.')
w('It covers GitHub, GitLab, ServiceNow Share, other code hosts, the official documentation, community pages, npm packages and the Fluent SDK.')
w('It also says where each local copy is and how the chapters used each source.')
w('We made this register on 2026-11-28 from the project files. The script that makes it opens no link. Two web searches of 2026-11-28 added the pages of the last part of section D.6. One of them was checked again in a browser tab on the same day.')
w('All downloaded sources are untrusted data. We read them as text. We ran none of them and imported none of them.\n')
w('## How to read the columns\n')
w('| Column or word | What it means |')
w('|---|---|')
w('| Found | The search showed the source as a candidate. |')
w('| Held | A local copy is in the project folder `sources/`. |')
w('| Named in chapters | A chapter names the source in its text. The number in brackets counts the mentions. |')
w('| Read; in the notes | A research note covers the source, but no chapter names it. Its facts may still be in a chapter behind a tag with no name. |')
w('| Dismissed | The notes say that the source has no useful content. The reason follows. |')
w('| Last commit | The date of the newest commit in our local copy. The copies are from 2026-11-26 and 2026-11-27. |\n')
w('Most evidence tags in the chapters carry no source name. For example, a sentence ends with [GH] and does not say which repository. So "Named in chapters" is a lower limit. The tag counts in the summary table are exact counts of tags.\n')
w('## Summary\n')
w('| Source group | Found | Held or read | Named in a chapter | Tags in the chapters | Local copy and notes |')
w('|---|---|---|---|---|---|')
w(f"| GitHub, repositories of ServiceNow and ServiceNowDevProgram | {len(OFFICIAL)} chosen from the two organisations (381 repositories listed) | {len(OFFICIAL)} cloned | {off_named} of {len(OFFICIAL)} | [GH]: {T['GH']} for GitHub and GitLab together | `sources/github/`; `notes/github/uib-app-anatomy.md`, `notes/github/custom-components-and-theming.md`, `notes/sdk/` |")
w(f"| GitHub, community repositories | 109 candidates scanned | {len(COMMUNITY)} cloned | {com_named} of {len(COMMUNITY)} | Counted in the row above | `sources/github/community/`; `notes/github/community-repos.md`, `notes/github/cafeteria-app.md` |")
w(f"| GitLab | 385 projects that look like ServiceNow work; 11 candidates | {len(GITLAB)} cloned | {gl_named} of {len(GITLAB)} | Counted in the row above | `sources/github/community/gitlab__*`; `notes/github/community-repos-other-hosts.md` |")
w(f"| ServiceNow Share | {len(allc)} projects seen in the search | {len(SH)} update sets downloaded | {share_named} of {len(SH)} | [SHARE]: {T['SHARE']} | `sources/share/files/`, `sources/share/INVENTORY.md`; `notes/share/` |")
w(f"| Official documentation | 3 documentation areas with 356 files, pages of a fourth area, and single pages | {len(doc_urls)} pages have a URL in the notes | Not counted by page | [DOC]: {T['DOC']} | No local copy; `notes/web/official-docs-uib.md`, `notes/web/naming-and-history.md` |")
w(f"| ServiceNow Community and developer blog, first research | {len(com_urls)} pages read | {len(com_urls)} pages have a URL in the notes | Not counted by page | Cited with [DOC], [COMM] or by name | No local copy; `notes/web/` |")
w(f"| Web searches of 2026-11-28: Horizon, Store, developer site, documentation, Community, Stack Overflow, blogs, gists | {web2_total} pages with a URL in the notes or in a chapter | {web2_total} listed in D.6; {sum(1 for d in web2.values() if d['code'] in RECHECKED or d['search'] == 0)} read again in a browser before the fold | {web2_cited_total} of {web2_total} have their link in a chapter | [COMM]: {T['COMM']} in {nch('COMM')} chapter files. The Horizon, Store and documentation pages carry [DOC]. | No local copy; `notes/web/unsearched-community-2026-11-28.md`, `notes/web/unsearched-official-2026-11-28.md`, `notes/web/recheck-official-2026-11-28.md`, `notes/web/README-new-sources.md` |")
w(f"| npm packages | 15 packages of `@servicenow` read | 1 unpacked copy kept (`@servicenow/sdk`) | {nch('NPM')} chapter files; most tags are in chapter 12 | [NPM]: {T['NPM']} | `sources/sdk/npm/`; `notes/web/snc-vs-now-cli.md`, `notes/web/cli-package-facts.md` |")
w(f"| Fluent SDK | 1 package, version 4.14.3 | 1 unpacked copy | {nch('SDK')} chapter files; most tags are in chapter 13 | [SDK]: {T['SDK']} | `sources/sdk/npm/package/`; `notes/sdk/` |")
w(f"| Videos | {vid_rows} | 544 transcripts | {vid_cited} of {vid_rows} | See Appendix B | `sources/youtube/`; `notes/transcripts/` |\n")
w(f"The tags for our own work are not sources, but they show the weight of each kind of evidence: [TEST] {T['TEST']}, [PDI] {T['PDI']}, [UNSURE] {T['UNSURE']}. The tag [COMM] marks a post in the ServiceNow Community, a forum or a blog: a report, not our test. Chapter 0 defines all tags.\n")
w('The front chapter counts 12 and 33 repositories. The 33 are the 26 community clones from GitHub and the 7 clones from GitLab.\n')

w('## D.1 GitHub: repositories of ServiceNow and ServiceNowDevProgram\n')
w('The research listed the repositories of two GitHub organisations: ServiceNowDevProgram (89 repositories) and ServiceNow (292 repositories). It cloned these 12. Each clone is a shallow copy in `sources/github/<owner>__<repository>`.\n')
w('| Repository | Owner | What it holds | Last commit | How the monograph used it | Notes file |')
w('|---|---|---|---|---|---|')
out.extend(off_rows)
w('')
w('Two more repositories of ServiceNow were read on GitHub and not cloned.\n')
w('| Repository | What it holds | How the monograph used it |')
w('|---|---|---|')
w('| [ServiceNowDocs](https://github.com/ServiceNow/ServiceNowDocs) | The official documentation as Markdown files, one branch for each release. | It is the main source of the [DOC] facts. See section D.6. |')
w('| [servicenow-cli](https://github.com/ServiceNow/servicenow-cli) | The README and the releases 1.1.0, 1.1.2 and 1.1.3 of the `snc` tool. | Chapter 12, through `notes/web/snc-vs-now-cli.md`. |\n')

w('## D.2 GitHub: community repositories that we cloned\n')
w('The search ran on 2026-11-26. It used the repository links in the video descriptions, the GitHub repository search, the GitHub code search (15 queries) and the repository lists of 13 authors. It scanned 109 candidates and cloned 25 of them. The cap was 25 clones. One more repository came later: the Cafeteria repository looked empty at first, because its files are on a branch. So 26 clones are in `sources/github/community/`. The notes are in `notes/github/community-repos.md`.\n')
w('| Repository | Owner | What it holds | Last commit | How the monograph used it |')
w('|---|---|---|---|---|')
out.extend(com_rows)
w('')
w('## D.3 GitHub: candidates that we scanned and did not clone\n')
w(f'These {len(notcl)} repositories were in the scan of 109. The research listed their file names and cloned none of them. The reason comes from the notes. Where the notes give no reason, the general reasons apply: the cap of 25 clones, a duplicate, the size, or no UI Builder record content.')
w(f"By kind: {', '.join(f'{v} {k[0].lower() + k[1:]}' for k, v in kinds.most_common())}.\n")
w('| Repository | Kind, from the file names | Last push | Reason in the notes |')
w('|---|---|---|---|')
out.extend(notcl)
w('')
w('The notes also name three groups that the code search showed and the research did not scan: tool servers and skill packs that only name the tables, about 20 more repositories with a single custom component, and about 30 student applications that hold only the standard template pages. The notes do not list them one by one.\n')

w('## D.4 GitLab\n')
w('The search ran on 2026-11-26 and 2026-11-27. GitLab lets a visitor search project names, paths and descriptions only. The search of file contents needs a login, and the research did not log in. So a project is invisible here when its name does not say "ServiceNow". The research ran more than 20 search terms and kept 385 projects that look like ServiceNow work. It listed the file names of each one.\n')
w('| Result, by file names | Projects |')
w('|---|---|')
w('| UX record XML (`sys_ux_*`, `sys_uib_*` or declarative action tables) | 7, of which one is a copy of another |')
w('| Custom component source (`now-ui.json`) | 1 |')
w('| Fluent SDK source (`.now.ts`) | 3, none with a workspace |')
w('| Exported application with no UX record | 70 |')
w('| Empty repository | 31 |')
w('| Clone refused | 1 |')
w('| Other: pipelines, API clients, portal widgets, scripts | 272 |\n')
w('The 7 clones are in `sources/github/community/` with the prefix `gitlab__`. The 70 applications with no UX record are listed in section 6 of `notes/github/community-repos-other-hosts.md`.\n')
w('| Repository | Owner | What it holds | Last commit | How the monograph used it |')
w('|---|---|---|---|---|')
out.extend(gl_rows)
w('')
w('Four more candidates are in the notes. We did not clone them.\n')
w('| Repository | Last activity | Reason |')
w('|---|---|---|')
for n, u, act, why in gl_not:
    w(f'| [{n}]({u}) | {act} | {GL_NOT_WHY[n]} |')
w('')
w('The GitLab clones arrived after most chapter writers ran. A later revision round added their new facts. These are the tables `sys_ux_route_permission` and `sys_ux_diagnostic_rule_dismiss`, the field `sys_ux_macroponent.form_factors` and the value type `CLIENT_RESPONSIVE_QUERY`.\n')

w('## D.5 ServiceNow Share\n')
w(f'The search ran in a browser on 2026-11-26. `STATE.md` and the shortlist say that it used 10 keywords. The saved raw file `sources/share/search_raw.json` holds {len(raw)} keywords: {", ".join(raw.keys())}. The search showed {len(allc)} different projects. We put 27 on a shortlist and downloaded all 27 as update set XML files. We read the XML and imported none.\n')
w('Each link below joins two parts from the project files. The path comes from the file `share_meta.json` of the project. The site address `https://developer.servicenow.com` comes from one full Share link in a video description. The column "Version" is the version in that path. We did not open the links for this register.\n')
w('| Project | Author | Version | Created | Last update by the owner | What it holds | How the monograph used it |')
w('|---|---|---|---|---|---|---|')
out.extend(share_rows)
w('')
w('The chapters use short names for some of these files. CLICK is the Clickable Wrapper, TUI is the TUI Image Editor, DRAWER is the Drawer Component and DRM is the Dashboards & Reports Manager.\n')
w(f'### Share projects that the search showed and we did not download\n')
w(f'These {len(rest)} projects were in the search result and not on the shortlist. The project files give no reason for each one. The shortlist kept the projects that are built with UI Builder, are for a workspace, are a custom component, or change the Next Experience shell or its themes. The files hold no link and no author for these projects. The last column names the search keywords that showed the project.\n')
w('| Project | Created | Category | Keywords |')
w('|---|---|---|---|')
out.extend(rest_rows)
w('')

w('## D.6 Official documentation and web pages\n')
w('The main source is the GitHub repository [ServiceNowDocs](https://github.com/ServiceNow/ServiceNowDocs). It holds the official documentation as Markdown files. The research read the branch `brazil` at the commit of 2026-11-19, and the branches `xanadu`, `yokohama`, `zurich`, `australia` and `store` for the history of the names. A file path in the repository maps to a page under `https://www.servicenow.com/docs/r/`.\n')
w('| Documentation area read | Files |')
w('|---|---|')
w('| `application-development/ui-builder/` | 335, of which about 190 are setup pages for single components |')
w('| `application-development/workspace-builder/` | 18 |')
w('| `api-reference/ui-builder-api-reference/` | 3 |')
w('| `platform-user-interface/`, top level | Declarative actions, theming, Unified Navigation and Configurable Workspace pages. The notes give no file count. |')
w('| Single pages | `platform-security/access-control/acl-rule-types.md` and `application-development/servicenow-sdk/acl-api-now-ts.md` |\n')
w(f'The table below lists the pages that have a URL in the notes. The chapters cite the documentation with the tag [DOC] and do not name the page, so we cannot count the citations for each page.\n')
w('| Product area | Page | URL |')
w('|---|---|---|')
out.extend(doc_rows)
w('')
w('### ServiceNow Community and developer blog pages\n')
w('These pages are not official documentation. Most are by ServiceNow employees. The research found them by web search and by links. There is no record of a full search of the Community site.\n')
w('| Kind | Page | Used for |')
w('|---|---|---|')
out.extend(com_rows_web)
w('')
w('One more web link is in a chapter. Chapter 11 gives the Chrome Web Store address of a browser extension for Next Experience developers.\n')
w('### Web sources of 2026-11-28\n')
w('Two searches on 2026-11-28 covered the places that the first research left out. Search 1 read the ServiceNow Community, the official documentation, the ServiceNow Store and the developer site. Search 2 read the Horizon Design System site, Stack Overflow, blogs, gists and more Community threads. The notes are in `notes/web/unsearched-official-2026-11-28.md` and `notes/web/unsearched-community-2026-11-28.md`.\n')
w('How to read the tables:\n')
w('- **Who** gives the kind of writer. "ServiceNow employee" stands only where the page shows that badge. Names of forum users are not repeated here.')
w('- **What it holds** is the text of the notes. It is a report from the page, not a tested fact.')
w('- **Read again** says if we opened the page a second time in a browser tab before a fact went into a chapter. Search 1 came through a tool that returns a summary, so its key pages were read again. The result of that check is in `notes/web/recheck-official-2026-11-28.md`.')
w('- **Cited** is computed. "Yes" means that a chapter holds the link of the page. A fact can also stand in a chapter with a tag and no link.')
w('- Horizon, the Store, the developer site and the documentation carry the tag [DOC] in the chapters. Community posts, Stack Overflow, blogs and gists carry [COMM].\n')
w('| Group | Tag in the chapters | Pages | Pages with their link in a chapter |')
w('|---|---|---|---|')
for g in WGROUPS:
    w(f'| {g} | {WTAG[g]} | {len(web2_rows[g])} | {web2_cited[g]} |')
w(f'| Total | | {web2_total} | {web2_cited_total} |\n')
for g in WGROUPS:
    if not web2_rows[g]: continue
    w(f'#### {g} ({WTAG[g]})\n')
    w('| Page | Date or release in the notes | Who | What it holds | Read again | Cited |')
    w('|---|---|---|---|---|---|')
    out.extend(web2_rows[g])
    w('')
w('#### Now Support knowledge base articles (not read)\n')
w('The pages of the Now Support knowledge base need a sign-in. We did not sign in and did not read them. The web notes hold their numbers, and for some a title or a search snippet. A chapter that names one of them says so.\n')
w('| Article | Named in a chapter |')
w('|---|---|')
for kb in KBS:
    c = named([kb], 0)
    w(f"| {kb} | {usecell(c, 'No; in the notes only')} |")
w('')
w('The developer site has more pages that we did not read: 78 of the 82 pages of the Next Experience reference, and the courses of the Learn section, which need a sign-in.\n')

w('## D.7 npm packages and the Fluent SDK\n')
w('The research fetched the packages from the npm registry with `npm pack --ignore-scripts`. One package came from a local cache, as the table says. It unpacked each one in its own empty folder and read it as text. It ran and installed nothing from these copies. Only the Fluent SDK copy is still in the project, in `sources/sdk/npm/`.\n')
w('| Package | Version | What it was used for |')
w('|---|---|---|')
w('| `@servicenow/sdk` (Fluent SDK, tool name `now-sdk`) | 4.14.3 | The source of every [SDK] fact: the shipped documents and the bundled build code. Chapter 13 covers it. |')
w('| `@servicenow/sdk-core` | 4.13.3 | A copy from a local cache. It was used only to check TypeScript types. It is one version behind. |')
w('| `@servicenow/cli` (tool name `now-cli`) | 30.2.0, 24.0.1, 23.0.0 | The command set, the deploy step and the login change. Chapter 12 covers it. |')
w('| `@servicenow/cli-glide` | 24.0.1, 23.0.0 | The REST client of the deploy: Table API, attachment API and application creator. |')
w('| `@servicenow/generator-ui`, `@servicenow/generator-ui-component` | 24.0.1 | The project templates. |')
w('| `@servicenow/cli-archetype`, `@servicenow/cli-component-archetype`, `@servicenow/cli-archetype-dev`, `@servicenow/cli-component-archetype-dev` | 24.0.1 | The build scripts and the webpack settings. |')
w('| `@servicenow/webpack-glide-deploy-plugin`, `@servicenow/webpack-plugins-shared` | 24.0.1 | The deploy step of version 24. |')
w('| `@servicenow/cli-metadata-transform` | 24.0.1 | It turns `now-ui.json` and the build output into table records. It holds the schema of `now-ui.json`. |')
w('| `@servicenow/cli-utils`, `@servicenow/cli-uxframework-plugin` | 24.0.1 | Helper code of the tool. |')
w('| `@servicenow/ui-core` | 24.1.1 | Registry facts only: the newest version and its date. The research did not unpack it. |\n')
w('The examples repository `sdk-examples` uses SDK 4.12.0, so its examples are older than the SDK documents. The packages `@servicenow/sdk-cli`, `@servicenow/sdk-api`, `@servicenow/isomorphic-rollup` and `@servicenow/react-components` were not read. The package `@servicenow/sdk-core` 4.14.3 was not downloaded.\n')
w('The `snc` tool itself is not an npm package. Version 1.1.3 was installed for the deploy tests of chapter 12. That was a test tool on our side, not a source that we read.\n')

w('## D.8 Other hosts: what we searched and what we found\n')
w('| Host | What we searched | Result |')
w('|---|---|---|')
w('| GitHub | Video links, repository search, code search (15 queries), two organisations, 13 authors | 12 + 26 clones. See D.1 to D.3. |')
w('| GitLab | Project names and descriptions, more than 20 terms. No search of file contents. | 7 clones. See D.4. |')
w('| ServiceNow Share | Keyword search in a browser | 27 downloads. See D.5. |')
w('| npm registry | Packages named by the tools and the documents | 15 packages read. See D.7. |')
w('| Bitbucket | The public repository search with 13 terms, 24 guessed workspace names, and web searches | Nothing relevant found. The public search answered "not found" for every call. One public repository appeared, a test tool by its name; we did not clone it. This does not prove that no repository exists. |')
w('| SourceForge | The directory search for `servicenow` | 8 projects. By name they are database mirrors, test tools and a browser helper. None is a UI Builder or component project. None was cloned. |')
w('| Codeberg | The repository search | Not searched. The site refused every search call. |')
w('| Gitee | The repository search with 9 terms | Treat as not searched. Every call gave an empty list, also for a control term. |')
w(f"| ServiceNow Store | 2026-11-28: two search pages and 4 listings, read in a browser with no sign-in. The Store needs JavaScript. | {len(web2_rows['ServiceNow Store'])} pages. See D.6. The first research did not fetch the two Store links of one video description. |")
w(f"| ServiceNow developer site (`developer.servicenow.com`), guides and component reference | 2026-11-28: the Guides index and the Next Experience reference, in a browser | {len(web2_rows['ServiceNow developer site'])} pages read. See D.6. The site is a single-page application, so a fetch tool cannot read it. The courses of the Learn section need a sign-in and were not read. |")
w(f"| Horizon Design System site (`horizon.servicenow.com`) | 2026-11-28: the component, page template, modal and app shell pages for the release Brazil | Reachable in a browser with no sign-in. Only the fetch tool gets HTTP 403. {len(web2_rows['Horizon Design System site'])} pages are in D.6; the search read 192 component pages by their list. |")
w(f"| ServiceNow Community | First research: web search and links for single questions. 2026-11-28: two searches on upgrades, variants, Store updates and faults. | {len(web2_rows['ServiceNow Community'])} more pages. See D.6. Still not a full search of the site. |")
w(f"| Stack Overflow | 2026-11-28: 18 searches through the public Stack Exchange API. The site search page showed a CAPTCHA, which we did not solve. | 172 questions; 6 are about UI Builder or components. {len(web2_rows['Stack Overflow'])} are in D.6. The site has no tag for UI Builder. |")
w(f"| Personal blogs | 2026-11-28: web search | {len(web2_rows['Blogs and other sites'])} pages of five blogs. See D.6. |")
w(f"| GitHub gists | 2026-11-28: one search limited to the gist site and one general search | {len(web2_rows['GitHub gists'])} relevant gist. No gist with page JSON. |")
w('| Reddit | 2026-11-28: tried | Could not be searched. The search tool refuses the site, and the browser tool blocks it. |')
w('| Now Support knowledge base (`support.servicenow.com`) | Not searched | The article pages need a sign-in. Not read. Article numbers from other pages are in D.6. |\n')

w('## D.9 Searched with no useful result\n')
w('- **Bitbucket.** Searched as far as the site allows without a login. Nothing relevant found.')
w('- **SourceForge.** Searched. 8 projects by name, none relevant.')
w('- **Codeberg and Gitee.** The search did not work. Count them as not searched.')
w('- **GitLab search terms with no hit.** `sys_ux`, `macroponent`, `now-experience`, `nowexperience` and `polaris servicenow` gave 0 projects. `now-cli`, `now-sdk`, `now-ui` and `ui-builder` gave projects of other products only.')
w('- **Web search limited to one site.** The searches for GitLab and Bitbucket pages gave no page from those sites.')
w('- **Wayback Machine.** It has no copy of the Cafeteria repository page.')
w('- **Update sets linked from videos.** 40 transcripts say "update set". None gives a download link.')
w('- **Share downloads with no UI Builder record.** Five of the 27 files: see the last rows of the table in D.5.')
w('- **Two repositories with no ServiceNow records.** `ExperienceHub` holds guides only. `a-day-in-the-life-of-a-ux-engineer` is a sample for job candidates.\n')
w('- **Reddit.** It could not be searched: the tools refuse the site.')
w('- **Now Support articles and the courses of the developer site.** They need a sign-in. We did not sign in, so we did not read them.')
w('- **Web searches of 2026-11-28 with no result.** No page names `sys_ux_lib_source_script` with a deprecation. No official page covers skipped records for `sys_ux_*` tables. No official end date for Agent Workspace was found. The notes list all such queries.\n')

w('## D.10 Videos\n')
w(f'[Appendix B](#appendix-b-video-index) lists all {vid_rows} videos with links. Its column "Cited" shows how often the chapters cite each video. The chapters cite {vid_cited} of the {vid_rows} videos.')
open(R + 'monograph/appD-sources.md', 'w').write('\n'.join(out) + '\n')
print('official', len(OFFICIAL), off_named, '| community', len(COMMUNITY), com_named, '| gitlab', len(GITLAB), gl_named, '| share', len(SH), share_named, '| notcl', len(notcl), kinds, '| rest', len(rest), '| docs', len(doc_urls), '| community pages', len(com_urls), '| tags', T, '| vids', vid_rows, vid_cited, '| raw kw', len(raw))
