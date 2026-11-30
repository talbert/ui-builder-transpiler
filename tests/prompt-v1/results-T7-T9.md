# Prompt v1.0 tests T7 to T9: results (tester run 2026-11-29)

dev435256, UI Builder 30.1.12, now-sdk 4.14.3 (`-a pdi`). Rules: PLAN.md (a needed hand fix = FAIL for that letter). Details in `T7/A/result.md` … `T9/C/result.md`.

## Summary

| Run | I | Q | R | B | S | N | One line |
|---|---|---|---|---|---|---|---|
| T7/A | **FAIL** | PASS | PASS | PASS | – | – | Record page export step does not work as written (Export > XML is not read by `fill_inputs.py`); after wrapping it, the workspace, list and record page work. |
| T7/C | PASS | PASS | PASS | PASS (ro) | not run | – | Clean build and install; list "UIBM P7 Active incidents" and row click work. |
| T8/A | **FAIL** | PASS | PASS | PASS | – | PASS | Same export problem as T7/A; then the button shows only on "UIBM P8" incidents in this workspace and shows "Ping". |
| T8/C | **FAIL** | PASS | PASS | PASS (ro) | not run | PASS | First build fails (missing `client_action`; string concatenation in `Record()`), so `keys.ts` cannot be made; after 3 hand fixes all checks pass. |
| T9/A | PASS | PASS | **FAIL** | PASS | PASS | PASS | Primary colour works on the Portal App Shell; header colour does not (wrong CSS variable); shell unchanged. |
| T9/C | PASS | PASS* | **FAIL** | PASS (ro) | not run | PASS | Same as T9/A. *Readback tool reports the `Acl()` role row as MISSING; the row exists under its own id. |

ro = read-only in UI Builder (scoped app; "Edit in original scope" not pressed). S for path C not run: a Save would need a change of the session's current application, which the brief forbids. S ran on T9/A for path A.

User steps the answers asked for: `itil` sys_id (`282bf1fac6112285017366cb5f867469`) into `fill_inputs.py` (easy, all three); record page export (T7/A from T7/C's `Workspace()` page `c84841a2…`, T8/A from T8/C's `afd8cba2…`: **instructions not enough**); T8/C build-read-fill-build (**not possible** as written, first build fails); test incident INC0010107 "UIBM P8 button test" (easy).

Platform shell (Coral): checked before T9, after T9/C, after T9/A and after the T9/A header fix: the same 2 `m2m_app_theme` rows (`070175b4…`, `a5b075b4…`), and `/now/nav/ui/home` after reload has `--now-color--primary-1` `0,128,163` and header `3,45,66` each time. No row had to be removed.

Paths A and C on the same registry path (`uibm-p7`, `uibm-p8`, `uibm-p9` in Global and in `x_906694_uibm_p<n>`): **no clash** at import, install, runtime or in UI Builder.

## Prompt problems found

| # | Problem | Seen in | Prompt section |
|---|---|---|---|
| P1 | The record page step of path A tells the user to "Export > XML" the page. That gives a plain `<unload>` record file. The splice (`fill_inputs.py`, written by the model, calling `prompt/tools/xml_to_records.py`) reads only update set files (`sys_update_xml` rows), so it finds 0 pages and stops. An update set export would need the user to change the current update set. Fix: a prompt tool that reads both forms (or reads `now-sdk query` JSON), and say which export to make. Confirms G28. | T7/A, T8/A | 4.5, A.4, WSP-030, tools (`xml_to_records.py`) |
| P2 | `check_update_set.py` gives 11 errors on a real `Workspace()` record page copy (9 x P11 flat `styles` LAY-001!, 1 x P13 LAY-006!, 1 x P24 SCR-001! for a `propertyValues.*.script` id that is not a `sys_ux_client_script`). The answers require "RESULT: clean", which a copied stock page can never reach; the page works. The checker needs an exemption for copied pages, or the prompt must say which findings to accept. The answers' STOP test for page client scripts also misses the `propertyValues.<x>.script` form. | T7/A, T8/A | 4.5, 14.x (checks), SCR-001!, SCR-006!, tools |
| P3 | `Record()` of `sys_declarative_action_assignment` needs `client_action` (build error TS2741 "Missing mandatory … field: client_action"). The prompt's trap list names only `landing_path` and `schema_version` (ch13 13.20 row 19), and `to_fluent.py` drops empty fields, so a `client_script` action never builds. Write `client_action: ''`. | T8/C | 6.x (Record rules), P89/A.8 path C, tools (`to_fluent.py`), G32 |
| P4 | A Fluent `data` value may not be an expression: `unique_name: '…' + CONST + '…'` gives TS303 "Failed to parse property" (a bare const identifier is fine). Section 13.20 row 26 covers shorthand properties only. The WSP-019 pattern in the answer relied on concatenation. | T8/C | 6.4, WSP-019, FLU rules |
| P5 | The WSP-019 "build once, read keys.ts, fill, build again" method fails when the first build has any error, and the source with the placeholder `Record()` cannot build. The prompt should say: leave the dependent `Record()` out (and its import, TS6133) for the first build. Also the answer's check `grep -rn FILL_ME` matches its own comment. Confirms G29. | T8/C | 6.4, WSP-019 |
| P6 | Header colour of a G1 portal theme: `--now-unified-nav_header--background-color` has no effect on a Portal App Shell experience. The portal header reads `--now-canvas-header-container--background-color` (from the CSS of `sn-canvas-header`); with it the header is `rgb(38, 50, 56)`. Primary colour via `--now-color--primary-0..3` works on Portal App Shell `1e3d29d9…` (not only on the deprecated `b66bf107…` that P96 names). Settles G35 in part. | T9/A, T9/C | 4.9, P96, A.9, THM-001! |
| P7 | `verify_readback.py` reports the role row of an `Acl()` call as ERROR V01 MISSING when the record list holds it under a model-chosen sys_id (role given by name). The answer expected note V02. Fix the tool to match role rows by ACL + role name. | T9/C | tools (`verify_readback.py`), ACC rules |
| P8 | ACC-033 worry is unfounded: `Acl()` without `active`/`admin_overrides`/`decision_type` builds XML with `true`/`true`/`allow`, and the rows read back that way. Settles G33. | T7/C, T8/C, T9/C | 6.3, ACC-033 |
| P9 | Same `path` in `/now/` (Global) and `/x/<vendor>/` (scoped) does not clash. Settles G12; ID-006! can say the path must be free per URL prefix. | all | ID-006!, 14.x |
| P10 | CHECKS tell the user to open UI Builder and "choose the experience" / "select the application first" (path C). Selecting the app changes the current application; the editor opens read-only without that, by `/now/builder/ui/edit/experience/<registry>/<route>/<screen>`. `/now/builder/ui/experience/<sys_ux_app_config sys_id>` stays blank: the experience page needs the registry sys_id. A workspace record page needs 40 to 90 s on its first open. | T7–T9 | 14.x (check B), ch17a URL note |
| P11 | After a UI Builder Save (check S) the editor keeps a "Leave site?" guard although Save is disabled; the browser tools could not navigate or close the tab for about 10 minutes. The check S text should warn about it. | T9/A | 14.x (check S) |
| P12 | T8/A depends on T8/C being installed first (record page source) and on a working Fluent run; when path C fails, path A has no record page. The prompt should give a path A default that does not depend on another path. | T8/A | 4.5 |

## Instance state left behind
- All test rows (prefix "UIBM P7/P8/P9", three scoped apps, three Global update sets) are left in place, as the brief says.
- T9/A theme `7120ae24c788486a874e28869c1e0273` holds the learning fix (extra key `--now-canvas-header-container--background-color`).
- Test incident INC0010107 `5753a9628370d710d6401665eeaad340` ("UIBM P8 button test").
- The T9/A S Save wrote one update to the current update set "Default [Global]". Opening Service Operations Workspace added an INC0010107 tab to admin's SOW tabs.
- No record without the "UIBM" prefix was changed.
