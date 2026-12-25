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
pass=0; fail=0; skip=0
export PYTHONDONTWRITEBYTECODE=1
# The published copy has no raw test files (tests/uibt/*/out and the like). There a check that stops on a missing
# file is skipped, not failed. With the raw files present nothing is skipped this way.
RAW=1; [ -e "$U/UIBT-23-XML/out/uibm-t23x.xml" ] || RAW=0

# expect <exit code> <pattern or -> <label> -- <command...>
expect() {
    local want="$1" pat="$2" label="$3"; shift 4
    local out code
    out="$("$@" 2>&1)"; code=$?
    if [ "$code" = "$want" ] && { [ "$pat" = "-" ] || grep -qE -- "$pat" <<<"$out"; }; then
        pass=$((pass + 1)); echo "PASS  $label (exit $code)"
    elif [ "$RAW" = 0 ] && grep -qE "No such file|FileNotFoundError|cannot read|no such file|not found|is not a file" <<<"$out"; then
        skip=$((skip + 1)); echo "SKIP  $label (needs a raw test file that is not published)"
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
    expect 0 "^0$" "T4/A: handler with destructured parameters is not flagged (no CP43; since v1.9 its form state gets CP44)" -- bash -c \
        "$CP '$P2/T4/A/records.json' | grep -c 'CP43' || true"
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
        "cd $WORK/v13 && $PY $TOOLS/verify_readback.py $P3/T6/C/records.json rel/ --commands-only --alias pdi"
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

# v1.5: checks from the full rerun with v1.4 (tests/prompt-v1.4) and the v1.5 tool fixes
echo "== v1.5"
P5="$(cd "$TOOLS/../.." && pwd)/tests/prompt-v1.4"
mkdir -p "$WORK/v15"
# v1.6 changed this case: without --alias the commands use the default alias (note V10, exit 0); see "== v1.6"
expect 0 "NOTE V10 \(CHK-017\)" "verify_readback without --alias: note V10 (default alias) and exit 0 (v1.5 fix 6b, changed in v1.6 fix 1)" -- \
    $PY "$TOOLS/verify_readback.py" "$FX/good/t23x_records.json" "$WORK/v15/none"
expect 0 "^0$" "verify_readback with --alias: no <alias> left in the commands (v1.5 fix 6b)" -- bash -c \
    "$PY $TOOLS/verify_readback.py $FX/good/t23x_records.json $WORK/v15/none --alias pdi | grep -c '<alias>' || true"
expect 0 "manifest: .*/t23x-v15\.manifest\.json" "to_update_set prints the manifest path (v1.5 fix 6c)" -- \
    $PY "$TOOLS/to_update_set.py" "$FX/good/t23x_records.json" -o "$WORK/v15/t23x-v15.xml" --name "UIBM selftest v15" --stamp "2026-11-30 12:00:00" --old-nodes
if [ -d "$P5" ]; then
    expect 0 "sent .itil. \(by name\)" "V02 names the role of the record list, not an empty value (v1.5 fix 5, rerun T1/C)" -- \
        $PY "$TOOLS/verify_readback.py" "$P5/T1/C/records.json" "$P5/T1/C/readback/"
    cp -R "$P5/T1/C/readback" "$WORK/v15/rb" && : > "$WORK/v15/rb/sys_ux_macroponent.json"
    expect 1 "WARN  V09 \(CHK-001!\).*EMPTY" "an empty read-back file is V09 EMPTY (v1.5 fix 5, rerun T6/A)" -- \
        $PY "$TOOLS/verify_readback.py" "$P5/T1/C/records.json" "$WORK/v15/rb"
    expect 0 "^0$" "an empty read-back file gives no V01 MISSING (v1.5 fix 5, rerun T6/A)" -- bash -c \
        "$PY $TOOLS/verify_readback.py $P5/T1/C/records.json $WORK/v15/rb | grep -c 'V01' || true"
else
    echo "SKIP  tests/prompt-v1.4 not here: v1.5 checks on the v1.4 rerun skipped"
fi
if [ -d "$P1" ]; then
    expect 0 "wrote .*t7_v15\.json: [0-9]+ rows" "splice_record_page prints the row count it wrote (v1.5 fix 6a, rerun T7/A)" -- \
        $PY "$TOOLS/splice_record_page.py" "$WORK/v11/t7_standin.json" --export "$P1/T7/A/record-page-export.xml" -o "$WORK/v15/t7_v15.json"
fi

# v1.6: checks from the full rerun with v1.5 (tests/prompt-v1.5) and the v1.6 tool fixes (fix 1: the now-sdk alias)
echo "== v1.6"
P6="$(cd "$TOOLS/../.." && pwd)/tests/prompt-v1.5"
mkdir -p "$WORK/v16"
VR6="$PY $TOOLS/verify_readback.py"
$VR6 "$FX/good/t23x_records.json" "$WORK/v16/none" > "$WORK/v16/default_cmds.txt" 2>&1
$VR6 "$FX/good/t23x_records.json" "$WORK/v16/none" --alias pdi > "$WORK/v16/pdi_cmds.txt" 2>&1
expect 0 "^0$" "no --alias: no command has -a and none holds <alias> (default alias, v1.6 fix 1)" -- bash -c \
    "grep -E -c ' -a |<alias>' '$WORK/v16/default_cmds.txt' || true"
expect 0 "^11$" "--alias pdi: every query command has -a pdi (v1.6 fix 1)" -- bash -c \
    "grep -c '^npx now-sdk query .* -a pdi ' '$WORK/v16/pdi_cmds.txt'"
expect 2 "ERROR V11 \(CHK-017\)" "--alias '<alias>' is refused: error V11, exit 2 (v1.6 fix 1, rerun T1/C-nametaken)" -- \
    $VR6 "$FX/good/t23x_records.json" "$WORK/v16/none" --alias "<alias>"
expect 2 "ERROR V11 \(CHK-017\)" "--alias YOUR_ALIAS is refused: error V11, exit 2 (v1.6 fix 1, rerun T6/C)" -- \
    $VR6 "$FX/good/t23x_records.json" "$WORK/v16/none" --alias YOUR_ALIAS
expect 0 "^0$" "a refused placeholder alias prints no command (v1.6 fix 1)" -- bash -c \
    "$VR6 $FX/good/t23x_records.json $WORK/v16/none --alias '<your alias>' | grep -c 'now-sdk query' || true"
expect 0 "RESULT: clean" "--check-commands: a saved file with -a pdi and one with no -a (default alias) are clean (v1.6 fix 1)" -- \
    $VR6 --check-commands "$WORK/v16/pdi_cmds.txt" "$WORK/v16/default_cmds.txt"
printf '%s\n' 'npx now-sdk install -a <alias> 2>&1 | tee install.log' \
    'npx now-sdk query syslog -a <your alias> -q "x" -f "message"' 'npx now-sdk transform --auth YOUR_ALIAS' > "$WORK/v16/bad_cmds.txt"
expect 2 "3 error\(s\)" "--check-commands: <alias>, <your alias> and YOUR_ALIAS in a saved file are 3 V11 errors (v1.6 fix 1)" -- \
    $VR6 --check-commands "$WORK/v16/bad_cmds.txt"
if [ -d "$P6" ]; then
    expect 2 "ERROR V11 \(CHK-017\).*YOUR_ALIAS" "--check-commands on the saved file of rerun T6/C (YOUR_ALIAS): V11, exit 2 (v1.6 fix 1)" -- \
        $VR6 --check-commands "$P6/T6/C/verify_commands.txt"
    expect 0 "RESULT: clean" "--check-commands on the saved file of rerun T1/C (-a pdi): clean (v1.6 fix 1)" -- \
        $VR6 --check-commands "$P6/T1/C/verify_commands.txt"
    expect 0 "RESULT: clean" "fluent_template/README.md commands hold no placeholder alias (v1.6 fix 1)" -- \
        $VR6 --check-commands "$TOOLS/fluent_template/README.md"
else
    echo "SKIP  tests/prompt-v1.5 not here: v1.6 checks on the v1.5 rerun skipped"
fi

# v1.7: checks from the full rerun with v1.6 (tests/prompt-v1.6): path A read-back forms, the template order, tool texts
echo "== v1.7"
mkdir -p "$WORK/v17"
VR7="$PY $TOOLS/verify_readback.py"
$VR7 "$FX/good/t23x_records.json" "$WORK/v17/none" --global --alias pdi > "$WORK/v17/global_cmds.txt" 2>&1
$VR7 "$FX/good/t23x_records.json" "$WORK/v17/none" --urls https://dev12345.service-now.com > "$WORK/v17/urls.txt" 2>&1
expect 0 "^11$" "--global: 11 query commands start with now-sdk (no npx) and have -a pdi (v1.7 fix 3)" -- bash -c \
    "grep -c '^now-sdk query .* -a pdi ' '$WORK/v17/global_cmds.txt'"
expect 0 "^0$" "--global: no command starts with npx (v1.7 fix 3)" -- bash -c "grep -c '^npx ' '$WORK/v17/global_cmds.txt' || true"
expect 0 "^11$" "--urls: 11 browser JSONv2 URLs, the path A default (v1.7 fix 3)" -- bash -c \
    "grep -c '^https://dev12345.service-now.com/.*JSONv2&sysparm_query=' '$WORK/v17/urls.txt'"
expect 0 "^0$" "--urls: no now-sdk command and no V10 note (v1.7 fix 3)" -- bash -c \
    "grep -E -c 'now-sdk query|V10' '$WORK/v17/urls.txt' || true"
expect 0 "--check-commands" "--global with a saved file: --check-commands is clean (v1.7 fix 3)" -- bash -c \
    "$VR7 --check-commands '$WORK/v17/global_cmds.txt' | grep -q 'RESULT: clean' && echo --check-commands"
expect 0 "^order ok$" "fluent_template/README.md: npm install, then the pre-flight query, then new-scope-id (v1.7 fix 2)" -- bash -c \
    "awk '/^npm install/{i=NR} /^npx now-sdk query sys_app/{q=NR} /^npm run new-scope-id/{s=NR} END{if(i&&q&&s&&i<q&&q<s)print \"order ok\"; else print \"bad\", i, q, s}' '$TOOLS/fluent_template/README.md'"
expect 0 "_2" "fluent_template/README.md: a taken scope gets _2 on the app part, at most 18 characters (v1.7 fix 1)" -- bash -c \
    "grep -q '18 characters' '$TOOLS/fluent_template/README.md' && grep -o 'x_<vendor>_<app>_2' '$TOOLS/fluent_template/README.md' | head -1 | sed 's/.*_2/_2/'"
expect 0 "V01 to V13" "verify_readback.py docstring names V01 to V13 (v1.7 fix 5, v1.8 fix 1, v1.10)" -- $PY "$TOOLS/verify_readback.py" --help
expect 0 "version 1\.10" "tools README names prompt version 1.10 (v1.7 fix 5, v1.8 to v1.10)" -- head -3 "$TOOLS/README.md"

# v1.8: checks from the full rerun with v1.7 (tests/prompt-v1.7): the instance host, __status, the template
echo "== v1.8"
P7="$ROOT/tests/prompt-v1.7"
mkdir -p "$WORK/v18"
VR8="$PY $TOOLS/verify_readback.py"
expect 2 "ERROR V12 \(CHK-017\)" "--urls --instance '<instance>' is refused: error V12, exit 2 (v1.8 fix 1)" -- \
    $VR8 "$FX/good/t23x_records.json" "$WORK/v18/none" --urls --instance "<instance>"
expect 2 "ERROR V12 \(CHK-017\)" "--urls https://<instance>.service-now.com (the v1.7 form) is refused: V12 (v1.8 fix 1, rerun T9/A)" -- \
    $VR8 "$FX/good/t23x_records.json" "$WORK/v18/none" --urls "https://<instance>.service-now.com"
expect 2 "ERROR V12 \(CHK-017\)" "--urls with no host is refused: V12 (v1.8 fix 1)" -- \
    $VR8 "$FX/good/t23x_records.json" "$WORK/v18/none" --urls
expect 2 "ERROR V12 \(CHK-017\)" "--instance your-instance is refused: V12 (v1.8 fix 1)" -- \
    $VR8 "$FX/good/t23x_records.json" "$WORK/v18/none" --urls --instance your-instance
expect 0 "^0$" "a refused placeholder host prints no URL (v1.8 fix 1)" -- bash -c \
    "$VR8 $FX/good/t23x_records.json $WORK/v18/none --urls --instance '<instance>' | grep -c 'JSONv2' || true"
$VR8 "$FX/good/t23x_records.json" "$WORK/v18/none" --urls --instance dev12345.service-now.com > "$WORK/v18/urls.txt" 2>&1
$VR8 "$FX/good/t23x_records.json" "$WORK/v18/none" --instance dev12345 > "$WORK/v18/urls_short.txt" 2>&1
expect 0 "^11$" "--urls --instance dev12345.service-now.com: 11 URLs on that host (v1.8 fix 1)" -- bash -c \
    "grep -c '^https://dev12345.service-now.com/.*JSONv2&sysparm_query=' '$WORK/v18/urls.txt'"
expect 0 "^11$" "--instance dev12345 alone: 11 URLs on dev12345.service-now.com (v1.8 fix 1)" -- bash -c \
    "grep -c '^https://dev12345.service-now.com/.*JSONv2&sysparm_query=' '$WORK/v18/urls_short.txt'"
expect 0 "RESULT: clean" "--check-commands on a URL file with a real host: clean (v1.8 fix 1)" -- \
    $VR8 --check-commands "$WORK/v18/urls.txt"
printf '%s\n' 'https://<instance>/sys_ux_page_registry_list.do?sysparm_query=path=abc' \
    'https://<instance>.service-now.com/sys_ux_screen.do?JSONv2&sysparm_query=sys_idIN0' \
    'python3 -I verify_readback.py records.json rb --urls --instance <your instance>' > "$WORK/v18/bad_urls.txt"
expect 2 "3 error\(s\)" "--check-commands: <instance> in 3 saved lines is 3 V12 errors (v1.8 fix 1)" -- \
    $VR8 --check-commands "$WORK/v18/bad_urls.txt"
if [ -f "$P7/T9/A/readback_urls.txt" ]; then
    expect 2 "ERROR V12 \(CHK-017\)" "--check-commands on the URL file of rerun T9/A (<instance> in 11 URLs): V12, exit 2 (v1.8 fix 1)" -- \
        $VR8 --check-commands "$P7/T9/A/readback_urls.txt"
else
    echo "SKIP  tests/prompt-v1.7 not here: the T9/A URL file check skipped"
fi
mkdir -p "$WORK/v18/rb"
$PY -c "
import json, glob, os, sys
for f in glob.glob(os.path.join(sys.argv[1], '*.json')):
    d = json.load(open(f))
    rows = (d.get('records') or d.get('result') or []) if isinstance(d, dict) else d
    for r in rows:
        r['__status'] = 'success'
    json.dump({'records': rows}, open(os.path.join(sys.argv[2], os.path.basename(f)), 'w'))
" "$FX/readback_good" "$WORK/v18/rb"
expect 0 "RESULT: clean" "a JSONv2 read-back with __status on every row: clean (v1.8 fix 5, rerun T1/A)" -- \
    $VR8 "$FX/good/t23x_records.json" "$WORK/v18/rb"
expect 0 "^0$" "a JSONv2 read-back with __status on every row: no V06 note names __status (v1.8 fix 5, rerun T1/A)" -- bash -c \
    "$VR8 '$FX/good/t23x_records.json' '$WORK/v18/rb' | grep -c '__status' || true"
expect 0 "^no deploy$" "fluent_template/package.json has no deploy script (no install runs silently on the default alias; v1.8 fix 5)" -- \
    $PY -c "import json,sys; s=json.load(open(sys.argv[1]))['scripts']; print('no deploy' if 'deploy' not in s and not any('install' in v for v in s.values()) else 'deploy: '+str(s))" "$TOOLS/fluent_template/package.json"
expect 0 "^rule ok$" "fluent_template/README.md: one new-name rule (<app name> 2 in both branches) and the exact shortening (v1.8 fix 3; v1.9 fix 5: the first word)" -- bash -c \
    "grep -q 'shorten the FIRST word of the app part' '$TOOLS/fluent_template/README.md' && grep -q 'x_<vendor>_abc_j1n_2' '$TOOLS/fluent_template/README.md' && [ \$(grep -c '\"<app name> 2\"' '$TOOLS/fluent_template/README.md') -ge 2 ] && ! grep -q 'prefix and the purpose' '$TOOLS/fluent_template/README.md' && echo 'rule ok'"
expect 0 "^placeholder ok$" "fluent_template/README.md: a generator's own build puts the scopeId placeholder back (v1.8 fix 2)" -- bash -c \
    "grep -q 'RUN_npm_run_new-scope-id' '$TOOLS/fluent_template/README.md' && echo 'placeholder ok'"

# v1.9: checks from the full rerun with v1.8 (tests/prompt-v1.8): the form state (T4), tool texts, ACL defaults
echo "== v1.9"
P8="$ROOT/tests/prompt-v1.8"
P7B="$ROOT/tests/prompt-v1.7"
mkdir -p "$WORK/v19"
CP9="$PY $TOOLS/check_page.py"
if [ -f "$P8/T4/A/records.json" ]; then
    expect 1 "WARN  CP44 \(STATE-006!\).*not bound" "rerun T4/A of v1.8 (Input fills a state, no value binding): CP44 (v1.9 fix 1)" -- $CP9 "$P8/T4/A/records.json"
    expect 1 "WARN  CP44 \(STATE-006!\).*nothing clears" "rerun T4/A of v1.8 (no clear of the state after the create): CP44 (v1.9 fix 1)" -- $CP9 "$P8/T4/A/records.json"
    expect 1 "WARN  CP44 \(STATE-006!\).*nothing clears" "rerun T4/C of v1.8: CP44 on path C too (v1.9 fix 1)" -- $CP9 "$P8/T4/C/records.json"
    # the tester's fix of T4/A: the clear in the success script, and the value bound to the state
    $PY -c "
import json, sys
recs = json.load(open(sys.argv[1]))
for r in recs:
    f = r['fields']
    if r['table'] == 'sys_ux_client_script' and 'if (out.ok) {' in str(f.get('script', '')):
        f['script'] = f['script'].replace('if (out.ok) {', \"if (out.ok) {\n        api.setState('shortDescription', '');\", 1)
    if r['table'] == 'sys_ux_macroponent':
        c = f['composition']; s = isinstance(c, str); c = json.loads(c) if s else c
        def fix(ns):
            for n in ns or []:
                if n.get('elementId') == 'input_1':
                    n['propertyValues']['value'] = {'type': 'STATE_BINDING', 'binding': {'address': ['shortDescription']}}
                fix((n.get('overrides') or {}).get('composition'))
        fix(c); f['composition'] = json.dumps(c) if s else c
json.dump(recs, open(sys.argv[2], 'w'))
" "$P8/T4/A/records.json" "$WORK/v19/t4a_fixed.json"
    expect 0 "^0$" "rerun T4/A with the clear and the value binding (the tested form): no CP44 (v1.9 fix 1)" -- bash -c \
        "$CP9 '$WORK/v19/t4a_fixed.json' | grep -c 'CP44' || true"
else
    echo "SKIP  tests/prompt-v1.8 not here: the T4 CP44 checks skipped"
fi
if [ -f "$P7B/T4/A/records.json" ]; then
    expect 1 "WARN  CP58 .STATE-006!" "rerun T4/A of v1.7 (value bound to the state and cleared after the create, but required with no manageInvalid): CP58 (v1.10)" -- $CP9 "$P7B/T4/A/records.json"
    expect 0 "^1$" "  and nothing else: no CP44 (v1.9 fix 1)" -- bash -c "$CP9 --quiet '$P7B/T4/A/records.json' | grep -cE '^(ERROR|WARN )'"
else
    echo "SKIP  tests/prompt-v1.7 not here: the T4/A clean check skipped"
fi
expect 0 "--urls --instance <host>" "verify_readback.py: the npx header names --urls --instance <host>, not --urls <instance URL> (v1.9 fix 4)" -- bash -c \
    "$PY '$TOOLS/verify_readback.py' '$FX/good/t23x_records.json' '$WORK/v19/rb' --alias pdi | head -3"
expect 0 "^0$" "no '--urls <instance URL>' left in the tools (v1.9 fix 4)" -- bash -c \
    "grep -h -- '--urls <instance URL>' '$TOOLS/verify_readback.py' '$TOOLS/README.md' | grep -v -c 'still said' || true"
expect 0 "^0$" "tools/README.md: npm run deploy only in history notes (v1.9 fix 4)" -- bash -c \
    "grep -n 'npm run deploy' '$TOOLS/README.md' | grep -v -c 'removed' || true"
expect 0 "^cleanup ok$" "fluent_template/README.md: the full clean-up list after a generator's own build (v1.9 fix 2)" -- bash -c \
    "r='$TOOLS/fluent_template/README.md'; grep -q '\.now/' \$r && grep -q 'keys.ts' \$r && grep -q 'node_modules/' \$r && grep -q 'package-lock.json' \$r && echo 'cleanup ok'"
expect 0 "^no lock$" "fluent_template ships no package-lock.json and no keys.ts (the clean-up deletes both; v1.9 fix 2)" -- bash -c \
    "[ ! -e '$TOOLS/fluent_template/package-lock.json' ] && [ ! -e '$TOOLS/fluent_template/src/fluent/generated/keys.ts' ] && echo 'no lock'"
printf '%s\n' '[{"table":"sys_security_acl","sys_id":"aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa","fields":{"name":"x.123456.abc.*","type":"ux_route","operation":"read","active":"true","admin_overrides":"true","advanced":"false","decision_type":"allow"}},{"table":"sys_security_acl_role","sys_id":"bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb","fields":{"sys_security_acl":"aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa","sys_user_role":{"value":"","name":"itil"}}}]' > "$WORK/v19/acl_ok.json"
expect 0 "^defaults ok$" "to_fluent.py: Acl() without the four ACL fields, no WARN for the defaults (v1.9 fix 6, ACC-004!, ACC-033)" -- bash -c \
    "$PY '$TOOLS/to_fluent.py' '$WORK/v19/acl_ok.json' -o '$WORK/v19/acl_ok.now.ts' --no-check | grep -q WARN && exit 1; grep -q 'Acl({' '$WORK/v19/acl_ok.now.ts' && ! grep -qE 'active|admin_overrides|adminOverrides|advanced|decisionType' '$WORK/v19/acl_ok.now.ts' && echo 'defaults ok'"
sed 's/"admin_overrides":"true"/"admin_overrides":"false"/' "$WORK/v19/acl_ok.json" > "$WORK/v19/acl_bad.json"
expect 1 "WARN .*admin_overrides.*does not reach Acl\(\)" "to_fluent.py: admin_overrides false in the record list: a WARN (v1.9 fix 6)" -- \
    $PY "$TOOLS/to_fluent.py" "$WORK/v19/acl_bad.json" -o "$WORK/v19/acl_bad.now.ts" --no-check

# v1.10: checks from the native game (test OPS-1). One app with the right forms, and one broken copy per fault
echo "== v1.10"
CP10="$PY $TOOLS/check_page.py"
VR10="$PY $TOOLS/verify_readback.py"
mkdir -p "$WORK/v110/rb"
printf '%s\n' 'npx now-sdk query x_123456_app_score -a pdi -f "score"' 'npx now-sdk query syslog -a pdi -q "level=2" -f "message"' > "$WORK/v110/no_q.txt"
expect 2 "ERROR V13 \(CHK-019\).*line 1" "--check-commands: a query with no -q is V13 (v1.10, PV110-T13)" -- $VR10 --check-commands "$WORK/v110/no_q.txt"
expect 2 "   1 error\(s\)" "  and the query with -q is not reported" -- $VR10 --check-commands "$WORK/v110/no_q.txt"
printf '%s\n' '[{"table":"sys_db_object","sys_id":"aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa","fields":{"name":"x_123456_app_score","ws_access":"true"}},{"table":"sys_dictionary","sys_id":"bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb","fields":{"name":"x_123456_app_score","element":"score","mandatory":"true","max_length":""}}]' > "$WORK/v110/table.json"
expect 0 "query sys_dictionary -a pdi -q .nameINx_123456_app_score." "verify_readback.py reads the rows of a Table() by name (v1.10, PV110-T13)" -- $VR10 "$WORK/v110/table.json" "$WORK/v110/rb" --alias pdi --commands-only
printf '%s\n' '[{"sys_id":"11111111111111111111111111111111","name":"x_123456_app_score","ws_access":"true"}]' > "$WORK/v110/rb/sys_db_object.json"
printf '%s\n' '[{"sys_id":"22222222222222222222222222222222","name":"x_123456_app_score","element":"score","mandatory":"true","max_length":"40"}]' > "$WORK/v110/rb/sys_dictionary.json"
expect 0 "RESULT: clean" "  and finds them under the sys_ids that the platform gave them" -- $VR10 "$WORK/v110/table.json" "$WORK/v110/rb"
sed 's/"score"/"points"/' "$WORK/v110/rb/sys_dictionary.json" > "$WORK/v110/rb/x" && mv "$WORK/v110/rb/x" "$WORK/v110/rb/sys_dictionary.json"
expect 2 "V01 .*sys_dictionary.*MISSING" "  and a column that is not there is MISSING" -- $VR10 "$WORK/v110/table.json" "$WORK/v110/rb"
expect 0 "RESULT: clean" "good app: the right form for each check CP45 to CP58 (v1.10)" -- $CP10 "$FX/good/v110_records.json"
expect 0 "NOTE  CP04 \(PJ-001!\).*controller" "a controller row in the record list is not judged as a page (v1.10)" -- $CP10 "$FX/good/v110_records.json"
expect 0 "NOTE  CP17 \(CMP-005\).*dock_1" "a dock (hoistedContent) outside the layout is right (v1.10)" -- $CP10 "$FX/good/v110_records.json"
expect 2 "ERROR CP17 \(LAY-002!\).*dock_1" "the same root without hoistedContent is still an error" -- $CP10 "$FX/bad/v110_dock_no_hoist.json"
# <expected exit code> <pattern> <fixture> <what is wrong>
while IFS='|' read -r code pat file text; do
    expect "$code" "$pat" "$text" -- $CP10 "$FX/bad/v110_$file.json"
    expect 0 "^1$" "  and nothing else is reported in v110_$file.json" -- bash -c "$CP10 --quiet '$FX/bad/v110_$file.json' | grep -cE '^(ERROR|WARN )'"
done <<'CASES'
2|ERROR CP45 .LAY-013!.|responsive_no_value|CLIENT_RESPONSIVE_QUERY without value: CP45
2|ERROR CP46 .OVL-018.|two_parents|one page under two parents in one collection: CP46
1|WARN  CP47 .SCR-003!.*setTimeout.*document|bare_timer|bare setTimeout and document in a client script: CP47
1|WARN  CP48 .SCR-026!.|old_state|api.state read in a function that a timer starts again (an include): CP48
1|WARN  CP48 .SCR-026!.|old_state_inline|api.state read in the timer callback itself: CP48
1|WARN  CP49 .LAY-017.*gap.*flex-wrap|container_gap|gap and flex-wrap in styles.default of a Container: CP49
1|WARN  CP50 .EVT-031.|shortcut_only|a script named only in keyboard_shortcuts: CP50
1|WARN  CP51 .EVT-028!.*no .MACROPONENT_PROPERTY_CHANGED|timer_no_handler|a timer and no MACROPONENT_PROPERTY_CHANGED handler: CP51
1|WARN  CP51 .EVT-028!.*no .screen|timer_no_screen_prop|a timer and no screen property: CP51
2|ERROR CP52 .CMP-015.|preset_of_other|a preset of the record list that belongs to another component: CP52
2|ERROR CP52 .CMP-015.*9c14401e25035251d5ea66326d73bdfb|preset_list_menu|the preset List menu on the other List menu component: CP52
1|WARN  CP53 .PJ-038.*results|concat_field|a whole look-up field in a CONCAT: CP53
1|WARN  CP53 .PJ-038.*place|concat_state|an object of the client state in a CONCAT: CP53
2|ERROR CP54 .ID-043!.*composition|root_child|a child node with the elementId root: CP54
2|ERROR CP54 .ID-043!.*data|root_data|a data entry with the elementId root: CP54
2|ERROR CP54 .ID-043!.*conditionals|root_conditional|a node with the elementId root in a conditional: CP54
2|ERROR CP55 .SCR-032.|strict_include|'use strict' in an include with { imports } in its brackets: CP55
2|ERROR CP55 .SCR-032.|strict_handler|"use strict" in a handler, after a comment and with no semicolon: CP55
1|WARN  CP56 .CMP-027.*2 addresses|audio_two_sources|two addresses in the sources of an Audio player: CP56
1|WARN  CP56 .CMP-027.*ENDED|audio_two_players|ENDED mapped on a page with two Audio players: CP56
1|WARN  CP57 .CMP-023.*:host|css_host|css of a Stylized text that begins with :host: CP57
1|WARN  CP57 .CMP-023.*@keyframes|css_keyframes|css that begins with a comment and @keyframes: CP57
1|WARN  CP57 .CMP-023.*@media|css_media|css that begins with @media: CP57
1|WARN  CP58 .STATE-006!.*subject|required_input|a required Input with no manageInvalid that fills a state: CP58
1|WARN  CP58 .STATE-006!.*details|required_textarea|a required Textarea with manageInvalid false: CP58
CASES
K30="$ROOT/tests/prompt-v1.10/PROBE-K30/project/records.json"
if [ -f "$K30" ]; then
    expect 0 "^field_a field_b field_ta $" "the probe page: CP58 for the forms without a cure (a, b, ta), none for the forms that worked (c to h, td to tf)" -- bash -c \
        "$CP10 '$K30' | grep CP58 | sed -E 's/.* .(field_[a-z]+). is .required.*/\\1/' | sort -u | tr '\n' ' '"
else
    echo "SKIP  tests/prompt-v1.10/PROBE-K30 not here: the CP58 check on the probe page skipped"
fi
# a property computed by a client script of type transform (P19, SCR-008): the right form, then two faults
python3 -I -c "
import copy, json, sys
good, out = sys.argv[1:]
recs = json.load(open(good)); sid = 'c' * 32
home = next(r for r in recs if r['fields'].get('name') == 'home')
row = copy.deepcopy(next(r for r in recs if r['table'] == 'sys_ux_client_script'))
row['sys_id'] = sid
row['fields'].update(name='dock_title/now_default/label', type='transform', macroponent=home['sys_id'], includes='',
                     script='function evaluateProperty({ api, helpers }) { return api.state.count === 0 ? \\'None\\' : \\'\\'; }')
title = home['fields']['composition'][2]['overrides']['composition'][0]
title['propertyValues']['label'] = {'type': 'CLIENT_TRANSFORM_SCRIPT', 'script': {'apiVersion': '2.0.0', 'inlineScript': None, 'scriptSysId': sid}}
recs.append(row); json.dump(recs, open(out + '_good.json', 'w'))
row['fields']['type'] = 'default'; row['fields']['script'] = 'function handler({api, event, helpers, imports}) {}'
json.dump(recs, open(out + '_default.json', 'w'))
row['fields']['type'] = 'transform'; json.dump(recs, open(out + '_handler.json', 'w'))
" "$FX/good/v110_records.json" "$WORK/transform"
expect 0 "RESULT: clean" "a transform script with evaluateProperty is right: no CP37" -- $CP10 "$WORK/transform_good.json"
expect 1 "WARN  CP37 .SCR-008.*not .transform" "a property names a script of type default: CP37" -- $CP10 "$WORK/transform_default.json"
expect 1 "WARN  CP37 .SCR-008.*evaluateProperty" "a transform script that defines handler: CP37" -- $CP10 "$WORK/transform_handler.json"

echo
echo "SELFTEST: $pass passed, $fail failed, $skip skipped (raw test files not published)   (work files: $WORK)"
[ "$fail" = 0 ]
