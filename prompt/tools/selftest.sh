#!/bin/bash
# Self-test of the transpiler tools. Offline; Python 3 standard library (node only for the optional Fluent text check).
#   bash prompt/tools/selftest.sh            (from any folder)
# Expects: clean results on the files that worked on the instance, the right error id on each broken fixture,
# exact round trips of the tested update set files, and Fluent text equal to the record list.
set -u
TOOLS="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(cd "$TOOLS/../.." && pwd)"
U="$ROOT/tests/uibt"
FX="$TOOLS/fixtures"
WORK="$(mktemp -d "${TMPDIR:-/tmp}/uibtools.XXXXXX")"
PY="python3 -I"
pass=0; fail=0

# expect <exit code> <pattern or -> <label> -- <command...>
expect() {
    local want="$1" pat="$2" label="$3"; shift 4
    local out code
    out="$("$@" 2>&1)"; code=$?
    if [ "$code" = "$want" ] && { [ "$pat" = "-" ] || grep -qE -- "$pat" <<<"$out"; }; then
        pass=$((pass + 1)); echo "PASS  $label (exit $code)"
    else
        fail=$((fail + 1)); echo "FAIL  $label (exit $code, wanted $want${pat:+, pattern $pat})"
        sed 's/^/      | /' <<<"$out" | grep -E "ERROR|WARN|RESULT|DIFF|Traceback|Error" | head -8
    fi
}

echo "== 0. compile"
expect 0 - "py_compile all tools" -- $PY -m py_compile "$TOOLS"/uiblib.py "$TOOLS"/check_page.py "$TOOLS"/check_update_set.py \
    "$TOOLS"/to_update_set.py "$TOOLS"/to_fluent.py "$TOOLS"/verify_readback.py "$TOOLS"/xml_to_records.py \
    "$TOOLS"/selftest_roundtrip.py "$TOOLS"/selftest_fluent_compare.py "$TOOLS"/fixtures/make_fixtures.py \
    "$TOOLS"/splice_record_page.py "$TOOLS"/selftest_v11.py

echo "== 1. check_update_set on files that were imported on dev435256"
CU="$PY $TOOLS/check_update_set.py"
expect 0 "RESULT: clean" "UIBT-23-XML uibm-t23x (set C + route ACL pair)" -- $CU "$U/UIBT-23-XML/out/uibm-t23x.xml" --old-nodes
expect 0 "RESULT: clean" "UIBT-09 uibm-t09 (custom role ACL)" -- $CU "$U/UIBT-09/out/uibm-t09.xml" --old-nodes
expect 0 "RESULT: clean" "UIBT-107 t107a (dashboard)" -- $CU "$U/UIBT-107/out/uibm-t107a.xml"
expect 2 "CP11 \(LAY-001!\)" "UIBT-107 t107b: real finding, flat styles on list_1 (copied page)" -- $CU "$U/UIBT-107/out/uibm-t107b.xml"
expect 0 "RESULT: clean" "UIBT-107 t107c (EVAM page)" -- $CU "$U/UIBT-107/out/uibm-t107c.xml" --old-nodes
expect 0 "U12 \(EXP-011!\).*right for this theme" "UIBT-107 t107d: G1 portal with empty parent_app (intended; a note since v1.3)" -- $CU "$U/UIBT-107/out/uibm-t107d.xml"
expect 2 "U07 \(ACT-002!\)" "UIBT-114 t114o: the empty-specificity file that broke the action bar" -- $CU "$U/UIBT-114/out/uibm-t114o.xml"
expect 0 "RESULT: clean" "UIBT-114 t114p" -- $CU "$U/UIBT-114/out/uibm-t114p.xml"
expect 0 "RESULT: clean" "UIBT-114 t114w (action chain with helper rows)" -- $CU "$U/UIBT-114/out/uibm-t114w.xml"
expect 0 "RESULT: clean" "UIBT-100 t100x (worked page of ch04 4.19)" -- $CU "$U/UIBT-100/out/uibm-t100x.xml"
expect 0 "RESULT: clean" "UIBT-111 t111" -- $CU "$U/UIBT-111/out/uibm-t111.xml" --old-nodes
expect 2 "U11 \(EXP-003!\)" "UIBT-104 t104c: D fields left out on purpose (active read false)" -- $CU "$U/UIBT-104/out/uibm-t104c.xml"
expect 1 "U16 \(DATA-003!\)" "UIBT-108 t108: brokers with empty api_name on purpose" -- $CU "$U/UIBT-108/out/uibm-t108.xml"
expect 0 "RESULT: clean" "UIBT-00e file 3 with --previous (history names the first import)" -- \
    $CU "$U/UIBT-00e/out/uibm-t00e-3-layout2-history.xml" --previous "$U/UIBT-23-XML/out/uibm-t23x.xml" --old-nodes
expect 2 "U15 \(ENV-002!\).*7c381e4468390c5214ad48a8c5d47c70" "UIBT-00e file 2 with --previous: the page row collides" -- \
    $CU "$U/UIBT-00e/out/uibm-t00e-1-layout2.xml" --previous "$U/UIBT-23-XML/out/uibm-t23x.xml"

echo "== 2. check_page on tested pages"
CP="$PY $TOOLS/check_page.py"
expect 0 "RESULT: clean" "set C page (page-object form)" -- $CP "$FX/good/page_setc.json" --old-nodes
expect 0 "RESULT: clean" "set C record list" -- $CP "$FX/good/t23x_records.json" --old-nodes

echo "== 3. broken pages (one fault each)"
for spec in "no_eventmappings:CP06 \(PJ-004!\)" "dup_elementid:CP09 \(ID-005!\)" "flat_styles:CP11 \(LAY-001!\)" \
            "root_not_in_layout:CP17 \(LAY-002!\)" "client_script_missing:CP24 \(SCR-001!\)" \
            "query_not_in_form_factors:CP18 \(LAY-004!\)" "relay_not_dispatched:CP27 \(EVT-002!\)" \
            "named_slot_layout:CP12 \(CMP-002!\)" "bad_json:CP01 \(PJ-002!\)" "eager_write:CP22 \(DATA-009!\)" \
            "translation_placeholder:CP14 \(PJ-003!\)"; do
    f="${spec%%:*}"; pat="${spec#*:}"
    expect 2 "ERROR $pat" "bad page $f" -- $CP "$FX/bad/page_$f.json"
done

echo "== 4. broken update sets (one fault each)"
for spec in "empty_specificity:U07 \(ACT-002!\)" "route_acl_now_in_x_scope:U10 \(ACC-001!\)" \
            "landing_full_path:U11 \(EXP-004!\)" "route_acl_no_role:U09 \(ACC-003!\)" \
            "acl_no_decision_type:U08 \(ACC-004!\)" "name_not_table_sysid:U02 \(ENV-001!\)" \
            "not_well_formed:U01 \(ENV-004!\)" "sys_policy_read:U13 \(UPG-003!\)"; do
    f="${spec%%:*}"; pat="${spec#*:}"
    expect 2 "ERROR $pat" "bad update set $f" -- $CU "$FX/bad/us_$f.xml"
done

echo "== 5. round trip: tested XML -> record list -> to_update_set.py (equal but for the new ids)"
for f in "$U/UIBT-23-XML/out/uibm-t23x.xml" "$U"/UIBT-09/out/*.xml "$U"/UIBT-107/out/*.xml "$U"/UIBT-114/out/*.xml "$U"/UIBT-00e/out/*.xml; do
    expect 0 "ROUNDTRIP OK" "round trip $(basename "$f")" -- $PY "$TOOLS/selftest_roundtrip.py" "$f" "$WORK/rt"
done
expect 0 "RESULT: clean" "to_update_set.py on the set C record list, then check" -- \
    $PY "$TOOLS/to_update_set.py" "$FX/good/t23x_records.json" -o "$WORK/t23x-new.xml" --name "UIBM selftest" --stamp "2026-11-29 12:00:00" --old-nodes
expect 0 "RESULT: clean" "to_update_set.py --previous (second import), then check with --previous" -- \
    $PY "$TOOLS/to_update_set.py" "$FX/good/t23x_records.json" -o "$WORK/t23x-again.xml" --name "UIBM selftest 2" \
    --previous "$U/UIBT-23-XML/out/uibm-t23x.xml" --old-nodes
expect 0 "RESULT: clean" "to_update_set.py in an x_ scope with x.906694 ACL name" -- bash -c "
    $PY -c \"import json,sys; r=json.load(open('$FX/good/t23x_records.json'))
for x in r:
    if x['table']=='sys_security_acl': x['fields']['name']='x.906694.uibm-t23x.*'; x.pop('sys_name',None); x.pop('target_name',None); x.pop('table_field',None)
json.dump(r,open('$WORK/t23x_x.json','w'))\" &&
    $PY $TOOLS/to_update_set.py $WORK/t23x_x.json -o $WORK/t23x-x.xml --name 'UIBM selftest x' --old-nodes \
      --scope-id 6388e0404f5e45199962da3ba184869c --scope-name 'UIBM Scope Test A' --scope-string x_906694_uibm_a --scope-version 0.0.1"

echo "== 6. to_fluent.py"
expect 0 "RESULT: clean" "to_fluent.py on the set C record list" -- \
    $PY "$TOOLS/to_fluent.py" "$FX/good/t23x_records.json" -o "$WORK/fluent/t23x.now.ts" --old-nodes
expect 0 "name: 'now.uibm-t23x.\*'" "route ACL written as Acl() with its name" -- cat "$WORK/fluent/t23x.now.ts"
expect 0 "Now.ID\['7c381e4468390c5214ad48a8c5d47c70'\]" "page row keyed by its 32-hex sys_id" -- cat "$WORK/fluent/t23x.now.ts"
expect 1 "^0$" "sys_policy never written in Fluent" -- grep -c "sys_policy" "$WORK/fluent/t23x.now.ts"
expect 0 - "to_fluent.py on the escape probe" -- $PY "$TOOLS/to_fluent.py" "$FX/good/escapes_records.json" -o "$WORK/fluent/esc.now.ts" --no-check
if command -v node >/dev/null 2>&1; then
    for n in t23x esc; do
        rec="$FX/good/t23x_records.json"; [ $n = esc ] && rec="$FX/good/escapes_records.json"
        expect 0 "FLUENT TEXT OK" "node evaluates $n.now.ts to the same field text" -- bash -c \
            "node '$TOOLS/selftest_fluent_eval.js' '$WORK/fluent/$n.now.ts' > '$WORK/fluent/$n.eval.json' && $PY '$TOOLS/selftest_fluent_compare.py' '$rec' '$WORK/fluent/$n.eval.json'"
    done
else
    echo "SKIP  node not found: Fluent text check by evaluation skipped"
fi

echo "== 7. verify_readback.py"
VR="$PY $TOOLS/verify_readback.py"
expect 0 "sys_idIN" "read commands printed when no read-back exists" -- $VR "$FX/good/t23x_records.json" "$WORK/none" --alias pdi
expect 0 "RESULT: clean" "read-back of uibm-t23x after the commit equals the record list" -- $VR "$FX/good/t23x_records.json" "$FX/readback_good"
expect 2 "V01 \(CHK-001!\).*sys_ux_client_script" "missing row reported" -- $VR "$FX/good/t23x_records.json" "$FX/readback_bad"
expect 2 "V07 \(CHK-003!\).*CHANGED .layout" "changed JSON field reported" -- $VR "$FX/good/t23x_records.json" "$FX/readback_bad"

echo "== 8. fluent_template"
T="$TOOLS/fluent_template"
expect 0 - "no keys.ts, node_modules, dist or target in the template" -- bash -c \
    "test -z \"\$(find '$T' -name keys.ts -o -name node_modules -o -name dist -o -name target)\""
expect 0 "RUN_npm_run_new-scope-id" "scopeId is a placeholder, not global" -- cat "$T/now.config.json"
expect 0 - "package.json and now.config.json parse" -- $PY -c "import json; json.load(open('$T/package.json')); json.load(open('$T/now.config.json'))"

echo "== 9. v1.1 checks, from the blind tests T1 to T12 (tests/prompt-v1)"
P1="$ROOT/tests/prompt-v1"
if [ -d "$P1" ]; then
    $PY "$TOOLS/selftest_v11.py" "$WORK/v11" >/dev/null
    expect 2 "ERROR CP39 \(LAY-003!\)" "T4/A modal: overrides.layout without version (R1)" -- $CP "$P1/T4/A/records.json"
    expect 2 "ERROR CP39 \(LAY-003!\)" "T6/C containers in tabs: overrides.layout without version (R1)" -- $CP "$P1/T6/C/records.json"
    expect 0 "RESULT: clean" "T6/A after the version fix that worked" -- $CP "$WORK/v11/t6_fixed.json"
    expect 2 "ERROR CP40 \(CMP-017!\)" "T3/A repeater: repeatWith inside propertyValues (R7)" -- $CP "$P1/T3/A/records.json"
    expect 0 "RESULT: clean" "T3/A after the repeater fix that worked" -- $CP "$WORK/v11/t3_fixed.json"
    expect 1 "WARN  CP41 \(LAY-016\)" "T5/A cards: zero flex basis in a column query (R2)" -- bash -c \
        "$PY $TOOLS/selftest_v11.py $WORK/v11b >/dev/null; $PY -c \"
import json; r=json.load(open('$P1/T5/A/records.json'))
for x in r:
    if x['table']=='sys_ux_macroponent':
        c=json.loads(x['fields']['composition']) if isinstance(x['fields']['composition'],str) else x['fields']['composition']
        for n in c:
            ov=n.get('overrides') or {}
            if isinstance(ov.get('layout'),dict): ov['layout']['version']='3.1.0'
        x['fields']['composition']=c
json.dump(r,open('$WORK/v11b/t5.json','w'))\" && $CP $WORK/v11b/t5.json"
    expect 0 "7 records read from plain records|1 records read from plain records" "xml_to_records reads a plain Export > XML file (R21)" -- \
        $PY "$TOOLS/xml_to_records.py" "$P1/T7/A/record-page-export.xml" -o "$WORK/v11/export.json"
    # dist/ is git-ignored: in a fresh clone the T11/C build folder is missing, so use a kept build output (UIBT-226)
    G38="$P1/T11/C/project/dist/app/update"; [ -d "$G38" ] || G38="$U/UIBT-226/build-1/app/update"
    expect 0 "records read from plain records" "xml_to_records reads a Fluent build folder (G38)" -- \
        $PY "$TOOLS/xml_to_records.py" "$G38" -o "$WORK/v11/dist.json"
    expect 0 "copied page c84841a22f6048ad81f8aa96e50ea084.*t7_standin.spliced.json" "splice_record_page copies the exported record page into a new file (G28; v1.4: no -o gives <records>.spliced.json)" -- \
        $PY "$TOOLS/splice_record_page.py" "$WORK/v11/t7_standin.json" --export "$P1/T7/A/record-page-export.xml"
    expect 2 "STOP: -o names the input file" "splice_record_page refuses to write over its input (v1.4, v1.3 rerun T7/A)" -- \
        $PY "$TOOLS/splice_record_page.py" "$WORK/v11/t7_standin.json" --export "$P1/T7/A/record-page-export.xml" -o "$WORK/v11/t7_standin.json"
    expect 0 "copied page c84841a22f6048ad81f8aa96e50ea084" "splice_record_page runs a second time on the same input (v1.4)" -- \
        $PY "$TOOLS/splice_record_page.py" "$WORK/v11/t7_standin.json" --export "$P1/T7/A/record-page-export.xml" -o "$WORK/v11/t7_standin.spliced.json"
    expect 0 "RESULT: clean" "to_update_set + check on the spliced workspace (copied page notes only, R22)" -- \
        $PY "$TOOLS/to_update_set.py" "$WORK/v11/t7_standin.spliced.json" -o "$WORK/v11/t7.xml" --name "UIBM selftest P7" --stamp "2026-11-29 12:00:00"
    expect 2 "ERROR CP11 \(LAY-001!\)" "the same page not marked as copied still gets the errors" -- \
        $CU "$P1/T7/A/uibm-p7.xml"
    expect 0 "client_action: ''," "to_fluent writes client_action '' on an assignment (R23)" -- bash -c \
        "$PY $TOOLS/to_fluent.py $WORK/v11/t8_assign.json -o $WORK/v11/t8.now.ts --no-check >/dev/null && cat $WORK/v11/t8.now.ts"
    expect 0 "required_user_role_names: \['snc_internal'\]" "to_fluent writes required_user_role_names as an array (G32)" -- cat "$WORK/v11/t8.now.ts"
    expect 0 "sys_mod_count&gt;1&lt;" "to_update_set --previous keeps the creation fields of a changed row (R20)" -- bash -c \
        "$PY $TOOLS/to_update_set.py $FX/good/t23x_records.json -o $WORK/v11/again.xml --name 'UIBM selftest 3' --previous $U/UIBT-23-XML/out/uibm-t23x.xml --no-check >/dev/null; cat $WORK/v11/again.xml"
    expect 1 "WARN  CP42 \(THM-015\)" "T9/A theme: Unified Navigation header variable on a portal theme (R25)" -- $CP "$P1/T9/A/records.json"
    expect 2 "ERROR CP24 \(SCR-001!\)" "T11/A change file alone: scripts on the target look missing (G36)" -- $CP "$P1/T11/A/records.json"
    expect 0 "RESULT: clean" "T11/A change file with --target-rows of the T2 rows (G36)" -- \
        $CU "$P1/T11/A/uibm-p2-reset.xml" --target-rows "$P1/T2/A/records.json"
else
    echo "SKIP  tests/prompt-v1 not here: v1.1 checks from the blind tests skipped"
fi

# v1.2: checks from the blind reruns with v1.1 (tests/prompt-v1.1)
P2="$(cd "$TOOLS/../.." && pwd)/tests/prompt-v1.1"
if [ -d "$P2" ]; then
    mkdir -p "$WORK/v12"
    expect 2 "ERROR CP43 \(SCR-025!\)" "T4/C: helper function before handler makes the script do nothing (SCR-025!)" -- $CP "$P2/T4/C/records.json"
    expect 0 "RESULT: clean" "T4/A: handler with destructured parameters is not flagged" -- $CP "$P2/T4/A/records.json"
    expect 0 "RESULT: clean" "T6/A: tab ids from the node-level items (no false slot warning)" -- $CP "$P2/T6/A/records.json"
    expect 0 "RESULT: clean" "T8/C: Workspace() record page with --copied (schema_version and stock forms are notes)" -- \
        $CP "$P2/T8/C/built.json" --copied aebcb65f89e044a3a93d0763d1f87e85
    expect 0 "role reference is bound by name" "T8/C: Acl() role row by name is a note, not CHANGED (FLU-042)" -- \
        $PY "$TOOLS/verify_readback.py" "$P2/T8/C/built.json" "$P2/T8/C/readback/"
    expect 1 "not written: the record list is not finished" "to_update_set stops on a stand-in row that is not spliced" -- bash -c \
        "$PY -c \"import json;d=json.load(open('$P2/T3/A/records.json'));d.append({'table':'sys_ux_macroponent','sys_id':'{{page}}','copy_from_export':True,'fields':{'name':'X'}});json.dump(d,open('$WORK/v12/standin.json','w'))\" && $PY $TOOLS/to_update_set.py $WORK/v12/standin.json -o $WORK/v12/standin.xml --name x"
else
    echo "SKIP  tests/prompt-v1.1 not here: v1.2 checks skipped"
fi

# v1.3: checks from the full rerun with v1.2 (tests/prompt-v1.2)
P3="$(cd "$TOOLS/../.." && pwd)/tests/prompt-v1.2"
if [ -d "$P3" ]; then
    mkdir -p "$WORK/v13"
    expect 0 "U12 .*right for this theme of one experience" "T9/A: empty parent_app of a G1 experience is a note, not a warning (EXP-002!)" -- \
        $CU "$P3/T9/A/uibm_v9_themed.xml"
    expect 1 "WARN  U12 .*parent_app is empty" "the same registry without its G1 theme rows still warns (U12)" -- bash -c \
        "$PY -c \"import json;d=json.load(open('$P3/T9/A/records.json'));json.dump([r for r in d if r['table'] not in ('m2m_app_config_theme','sys_ux_theme')],open('$WORK/v13/nog1.json','w'))\" && $PY $TOOLS/to_update_set.py $WORK/v13/nog1.json -o $WORK/v13/nog1.xml --name x"
    expect 0 "U13 .*the tested shape" "U13: the empty <sys_policy/> is the tested shape (UPG-003!)" -- $CU "$P3/T1/A/"*.xml
    expect 0 "V02" "T6/C: Acl() role row read by its ACL is note V02 (ACC-037)" -- \
        $PY "$TOOLS/verify_readback.py" "$P3/T6/C/records.json" "$P3/T6/C/readback/"
    expect 0 "^0$" "T6/C: no sys_idIN query for the Acl() role row of the record list (ACC-037)" -- bash -c \
        "$PY $TOOLS/verify_readback.py $P3/T6/C/records.json $WORK/v13/none/ --commands-only | grep -c 'query sys_security_acl_role .*sys_idIN' || true"
    expect 0 "> /.*/v13/rel/sys_ux_page_registry.json" "verify_readback prints absolute read-back paths (T3-1, T5-1)" -- bash -c \
        "cd $WORK/v13 && $PY $TOOLS/verify_readback.py $P3/T6/C/records.json rel/ --commands-only"
    expect 0 "parent_app: ''" "to_fluent keeps an empty parent_app (G1, FLU-028)" -- bash -c \
        "$PY $TOOLS/to_fluent.py $P3/T9/C/records.json -o $WORK/v13/g1.now.ts --no-check && cat $WORK/v13/g1.now.ts"
    expect 0 "import \{ Acl \} from" "to_fluent imports only Acl for an ACL-only list (TS6133, T7/C)" -- bash -c \
        "$PY -c \"import json;d=json.load(open('$P3/T6/C/records.json'));json.dump([r for r in d if r['table'].startswith('sys_security_acl')],open('$WORK/v13/acl.json','w'))\" && $PY $TOOLS/to_fluent.py $WORK/v13/acl.json -o $WORK/v13/acl.now.ts --no-check && cat $WORK/v13/acl.now.ts"
else
    echo "SKIP  tests/prompt-v1.2 not here: v1.3 checks skipped"
fi

# v1.4: checks from the full rerun with v1.3 (tests/prompt-v1.3) and the v1.4 fixes
echo "== v1.4"
expect 1 "WARN  CP07 \(PJ-020\).*older 13-key" "the older 13-key node form (A.2 of v1.3) is a warning without --old-nodes (v1.4 fix 4)" -- $CP "$FX/good/t23x_records.json"
expect 1 "WARN  CP11 \(LAY-001!\).*is .\{\}." "node styles {} is a warning without --old-nodes (v1.4 fix 4)" -- $CP "$FX/good/t23x_records.json"
expect 0 "CP03 \(EDT-004\).*bundles" "bundles as empty text is a note: write [] (v1.4 fix 2)" -- $CP "$FX/good/t23x_records.json" --old-nodes
expect 0 "^0$" "check_page names every finding CP.., never a bare P.. (v1.4 fix 1)" -- bash -c "$CP $FX/good/t23x_records.json | grep -cE '^(ERROR|WARN|NOTE) +P[0-9]' || true"
P4="$(cd "$TOOLS/../.." && pwd)/tests/prompt-v1.3"
if [ -d "$P4" ]; then
    expect 0 "RESULT: clean" "v1.3 T1/A: 9-key nodes, [] fields, set properties only: clean" -- $CP "$P4/T1/A/records.json"
    expect 0 "RESULT: clean" "v1.3 T1/C: 9-key nodes and [] fields on path C: clean" -- $CP "$P4/T1/C/records.json"
else
    echo "SKIP  tests/prompt-v1.3 not here: v1.4 checks on the v1.3 rerun skipped"
fi

echo
echo "SELFTEST: $pass passed, $fail failed   (work files: $WORK)"
[ "$fail" = 0 ]
