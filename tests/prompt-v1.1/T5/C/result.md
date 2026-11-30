# T5 path C result (UIBM Q5 Responsive, Fluent, prompt v1.1)

**Status: PASS.** I PASS, Q PASS, R PASS, B PASS (note on the editor URL), S not run (path C: skip, as the answer says), N not asked for T5.
dev435256, UI Builder 30.1.12, admin, 2026-11-29 about 15:03 to 15:10 Denver. Tester for T5 (A and C).

## Pre-flight (read-only, `now-sdk query -a pdi`)
| # | Check | Result |
|---|---|---|
| 1 | `sys_scope` `scope=sn_ui_builder` `version` | 30.1.12 (readable; v1.0's 403 problem T-4 is fixed) |
| 2 | `sys_ux_page_registry` `path=uibm-q5^ORpathSTARTSWITHuibm-q5/` | 0 rows |
| 3 | `sys_user_role` `name=itil` | one row `282bf1fac6112285017366cb5f867469` |
| 4 | `sys_properties` `glide.appcreator.company.code` | `906694` |
| 5 | `sys_app` `scope=x_906694_uibm_q5` | 0 rows (new app) |
| 6 | Container `d356d14b...` and Heading `1f6e0643...` in `sys_ux_macroponent` | 2 rows |

## I
In `project/`: `npm install` (ok), `npx now-sdk build -a pdi` (exit 0, "Build completed successfully", no `ERROR` in `build.log`, no `dist/app/author_elective_update/` folder, 12 files in `dist/app/update`). `xml_to_records.py` + `check_page.py` on the built files: 0/0/0, RESULT clean. `npx now-sdk install -a pdi` (exit 0, about 15:04 Denver): "Installation completed"; app `7223addd35ccaf245fa7414eb8027537` (= `scopeId` in `now.config.json`), rollback context `34bd9aa68338d710d6401665eeaad399`. Logs in `project/build.log`, `project/install.log`.

## Q
- `syslog` "Duplicate entry" in the last 15 minutes: 0 rows.
- `sys_metadata` in scope `x_906694_uibm_q5`: **12 rows** (8 `Record()` rows + ACL + ACL role row + 2 `sys_module`), as the answer said.
- Role row: one `sys_security_acl_role` `0a93841c83f64417bf512f0e6b5f83f1` -> `itil` `282bf1fa...`, `sys_scope` global (the base role, not a new one). The build id matches the one the answer printed.
- ACL `618f61bc2b6a4b0db52a2282a959915c`: `x.906694.uibm-q5.*`, active true, admin_overrides true, allow, type ux_route (sys_id `b9eb8a1b873303002941b53046cb1234`), read.
- `verify_readback.py records.json readback --alias pdi`: **0 errors, 0 warnings, 1 note** (V02: the role row is on the instance under `0a93841c...`, not the record-list id `2c68232c...`; the answer said this would happen). RESULT clean.

## R (the open issue R2)
How: my own tab, `/x/906694/uibm-q5/home` at 1512 px, then iframes 1200 px and 375 px wide inside that tab (window not resized); `getBoundingClientRect` over the shadow DOM.

| Width | Card | x | y | width | height | Title box |
|---|---|---|---|---|---|---|
| 1512 (page) | One / Two / Three | 0 / 94 / 186 | 52 | 77.8 / 76.1 / 92.4 | 88 each | 43.8 / 42.1 / 58.4 x 54 |
| 1200 (iframe) | One / Two / Three | 0 / 94 / 186 | 52 | 77.8 / 76.1 / 92.4 | 88 each | same |
| 375 (iframe) | One | 0 | 52 | 375 | 88 | 341 x 54 at y 69 |
| 375 | Two | 0 | 156 | 375 | 88 | 341 x 54 at y 173 |
| 375 | Three | 0 | 260 | 375 | 88 | 341 x 54 at y 277 |

The numbers are the same as T5/A (same JSON). Wide: one row, gap 16, padding 16px, titles visible. 375 px: one per row, full width, 88 px high each, titles inside the card. Equal widths in the row: **no** (content width; not asked by the request, and the answer said so). No console error. **R = PASS.**

## B
The answer's URL `/now/builder/ui/edit/experience/85ea888ceb4e45208c9535c1719390e2/home/7ba58e3af45f42a7a914154be94416ed` uses the route name; on T5/A the same form sent me to the experience page, so I used the route sys_id: `.../85ea888ceb4e45208c9535c1719390e2/2f7d07130ae34f6490d3cd8363e8612f/7ba58e3af45f42a7a914154be94416ed`. The editor opened with the banner "Different application scope. The page is in UIBM Q5 Fluent" + "Edit in original scope" (expected, FLU-032). No repair prompt. Tree: Container 1 > Heading 1, Container 2 > Heading 2, Container 3 > Heading 3, **no extra group node**. Save disabled; nothing saved. **B = PASS** (URL note as in T5/A, P-1).

## S
Not run (the answer says skip on path C; no natural change).

## N
Not asked for T5. Access as a non-admin `itil` user or a `canvas_user`-only user: not run (no impersonation in this round).

## The answer's untested guesses and how they came out
| Guess | Result |
|---|---|
| Same page JSON as T5/A (version in every `overrides.layout`, LAY-016 query, no `flex: 1 1 0px`) | Worked; same sizes as T5/A. |
| `Acl()` with `roles: ['itil']` binds the base role | Confirmed (global `itil`). |
| Role row id from the build = `0a93841c83f64417bf512f0e6b5f83f1` | Confirmed. |
| 12 `sys_metadata` rows in the scope | Confirmed. |
| Break measured on the page element (`reference` `macroponent`) | Consistent: in a 375 px iframe the page element is 375 px and the column form applies. |
| Editor URL with route name `home` | Did not work on T5/A (same form); needs the route sys_id. |
| UI Builder may show "No roles found" or `itil` (ACC-014!) | Not looked at on the C experience page. |

## Hand fixes
None.

## Prompt problems found
Same as T5/A: P-1 (editor URL needs the `sys_ux_app_route` sys_id, CHECKS_AFTER_APPLY template / 14.4), P-2 (no tested equal-width row-to-column form, LAY-016 / G26).
Also: the path C answer's apply step says `npx now-sdk auth --add ...` "once"; the alias `pdi` already existed, so I skipped it. Fine.

## sys_ids created
The rows of the plan table in `answer.md` (role row under `0a93841c83f64417bf512f0e6b5f83f1`); app `7223addd35ccaf245fa7414eb8027537`; rollback context `34bd9aa68338d710d6401665eeaad399`. No incident read or changed. Added in this folder: `readback/`, `project/node_modules/`, `project/install.log`, `result.md`; `project/build.log` and `project/built.json` were rewritten by the build steps.
