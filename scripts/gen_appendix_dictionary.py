# Builds monograph/appA-dictionary.md from the dev435256 dictionary dump.
import os as _os
__ROOT__ = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))) + '/'
import json
R=__ROOT__
tabs=json.load(open(R+'sources/instance/tables.json'))
rows=json.load(open(R+'sources/instance/dictionary_raw.json'))
by={}
for r in rows: by.setdefault(r['name'],[]).append(r)
pk={}
for t in tabs: pk.setdefault(t['sys_package.name'] or '(no package)',[]).append(t)
out=['# Appendix A. Every UX table and every field\n',
'This appendix lists the tables that the monograph covers. The data comes from the personal developer instance dev435256, read on 2026-11-26. Later tests named 27 more tables. Their fields were read on 2026-11-28 (list: `sources/instance/tables_extra_names.txt`).',
'Each table shows its own fields only. A table also has the fields of its parent table. Most tables here extend `sys_metadata`, which is the base table for application files.',
'The appendix groups the tables by the plugin or application that owns them.\n',
f'There are {len(tabs)} tables and {len(rows)} fields.\n']
def esc(s): return (s or '').replace('|','\\|').replace('\n',' ')
for p in sorted(pk, key=lambda k:(-len(pk[k]),k)):
    out.append(f'\n## {p} ({len(pk[p])} tables)\n')
    for t in sorted(pk[p], key=lambda t:t['name']):
        fs=sorted(by.get(t['name'],[]), key=lambda r:r['element'])
        out.append(f"\n### `{t['name']}` ({esc(t['label'])})\n")
        out.append(f"Parent table: `{t['super_class.name'] or 'none'}`. Scope: `{t['sys_scope.scope']}`. Fields: {len(fs)}.\n")
        if not fs: continue
        out.append('| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |\n|---|---|---|---|---|---|---|---|')
        for f in fs:
            out.append(f"| `{f['element']}` | {esc(f.get('column_label'))} | {f.get('internal_type','')} | {('`'+f.get('reference.name','')+'`') if f.get('reference.name','') else ''} | {f.get('max_length','')} | {'yes' if f.get('mandatory')=='true' else ''} | {'yes' if f.get('read_only')=='true' else ''} | {esc(f.get('default_value'))[:80]} |")
open(R+'monograph/appA-dictionary.md','w').write('\n'.join(out)+'\n')
print(len(out),'lines')
