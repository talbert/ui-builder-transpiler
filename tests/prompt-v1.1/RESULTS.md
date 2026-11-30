# Prompt v1.1: reruns of the failed construct tests (2026-11-29)

Blind generation from `prompt/ui_builder_prompt_v1.1.md` only, then apply and check on dev435256 (UI Builder 30.1.12). Names `UIBM Q<n>`, paths `uibm-q<n>`. A run passes only with no hand fix. Details: `T<n>/<path>/result.md` and `results-T*.md`.

| Test | v1.0 | v1.1 path A | v1.1 path C | Cause of a failure |
|---|---|---|---|---|
| T3 Incident list and detail | FAIL / FAIL | PASS | PASS | |
| T4 Create form in a modal | FAIL / FAIL | PASS | FAIL (R) | client scripts declare a helper function before `handler`: the script does nothing, with no error |
| T5 Responsive cards | FAIL / FAIL | PASS | PASS | |
| T6 Tabs and a sub-page | FAIL / FAIL | PASS | PASS | |
| T7 Workspace | FAIL / PASS | PASS | (not rerun) | |
| T8 Form button | FAIL / FAIL | PASS | PASS | |
| T9 Theme for one experience | FAIL / FAIL | PASS | PASS | |

Totals: 13 reruns. 12 pass, 1 fail. With the 12 v1.0 passes and T10 (A pass, C partial from the test-plan role clash), 24 of 25 runs now pass with prompt v1.0 or v1.1.

New facts proved in these runs (they go into the prompt and the monograph):
1. The editor URL `/now/builder/ui/edit/experience/<registry>/<route>/<screen>` needs the `sys_ux_app_route` sys_id in the middle part. The route name opens the experience overview.
2. A client script with a function declared before `handler` does nothing and shows no error. The next target of the same event mapping still runs.
3. Tabs (30.1.12): the content of a tab that is not selected is not in the DOM until that tab is selected. After that it stays in the DOM at 0x0 when hidden. A viewport load on `MACROPONENT_READY` still works.
4. `upload.do` needs `&sysparm_target=sys_remote_update_set`, or it reports "uploaded" but makes no retrieved set.
5. Cards in a flex row are as wide as their content (not equal width); stacked at 375 px each is 375 x 88 px (R2 settled for the tested form).
6. `sys_ux_event` holds its name in `event_name`.
7. `sys_db_object.access` on `incident` was empty, and a cross-scope write from an `x_` broker still worked.
