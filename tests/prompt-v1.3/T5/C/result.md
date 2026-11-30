# T5 path C result (UIBM W5 Responsive, Fluent, prompt v1.3)

**Status: PASS.** I PASS, Q PASS, R PASS, B PASS, S not run, N not asked for T5.
dev435256, UI Builder 30.1.12, admin, 2026-11-30 about 00:30 to 00:36 Denver. No hand fix.

## Pre-flight (read-only, `now-sdk query -a pdi`, 00:30)
| Check | Result |
|---|---|
| `glide.appcreator.company.code` | 906694 |
| `sn_ui_builder` version | 30.1.12 |
| `sys_ux_page_registry` path `uibm-w5` | 0 rows |
| `sys_user_role` `itil` | one row `282bf1fac6112285017366cb5f867469` |
| `sys_ux_app_config` "UIBM W5 Responsive" | 0 rows (in any scope) |
| `sys_app` `x_906694_uibm_w5` | 0 rows |

## I
Run in `T5/C/project`, as the answer says:
- `npm install`: OK (only the usual `fsevents` install-script warning).
- `npx now-sdk build`: "Build completed successfully" (SDK 4.14.3). `grep ERROR build.log`: empty. No `dist/app/author_elective_update/` folder. `dist/app/update/`: 12 files.
- `xml_to_records.py dist/app/update` + `check_page.py dist/built-records.json`: 12 records, 0/0/0, RESULT clean.
- `npx now-sdk install -a pdi` (00:30:37 to 00:30:44): "Installation completed". Rollback context `4c5f987283b81b10d6401665eeaad304`, app `e4c2195ceb0d08929fe6115401628289`.
- `syslog` "Duplicate entry" in the last 15 minutes: 0 rows.
- `sys_metadata` `sys_scope=e4c2195ceb0d08929fe6115401628289`: **12 rows** (2 `sys_module`, 1 each of ACL, ACL role, app config, route, macroponent, registry, screen, screen type, 2 page properties). As the answer said.
- **I = PASS.**

Note: the project folder had a `build.log` from the generator; the answer's `tee build.log` overwrote it. I kept a copy as `project/build.gen.log`. Both have 3 lines and no error.

## Q
- ACL `bef664a3b75e4908b9617306645eca47`: `x.906694.uibm-w5.*`, active true, admin_overrides true, decision_type allow, operation read, type ux_route.
- ACL role row `9d640eb8921e45e79bf7ed67486ee965` (the built file's id), `sys_user_role` = `282bf1fac6112285017366cb5f867469` (itil).
- `verify_readback.py ../records.json ../readback --alias pdi` from `project/` (the answer's paths are right this time): ran the 9 queries, then the tool again: **0 errors, 0 warnings, 1 note (V02: role row bound by name, as the answer said), RESULT clean.**
- **Q = PASS.**

## R
Same method as path A: my own tab at `/x/906694/uibm-w5/home` (1512 px), then a 375 px iframe of the same page inside my tab.

| Width | Card | x | y | width | height | Title box |
|---|---|---|---|---|---|---|
| 1512 | One | 0 | 52 | 77.8 | 88 | 43.8 x 54 at x 17, y 69 |
| 1512 | Two | 93.8 | 52 | 76.1 | 88 | 42.1 x 54 at x 110.8 |
| 1512 | Three | 185.9 | 52 | 92.4 | 88 | 58.4 x 54 at x 202.9 |
| 375 | One | 0 | 52 | 375 | 88 | 341 x 54 at y 69 |
| 375 | Two | 0 | 156 | 375 | 88 | 341 x 54 at y 173 |
| 375 | Three | 0 | 260 | 375 | 88 | 341 x 54 at y 277 |

- Wide: one row, gap 16 px, padding 16px (computed), `flex` `0 1 auto`, titles visible.
- 375 px: one card per row, full width, 88 px high each, titles visible.
- **Equal widths in the wide row (LAY-016): no** (77.8 / 76.1 / 92.4 px), as the answer said before the test.
- No console error. Tab title "UIBM W5 Responsive Home | UIBM W5 Responsive | ServiceNow".
- **R = PASS.**

## B
- Editor URL from the answer: `/now/builder/ui/edit/experience/cef694293df546ee826c9efea04c59d6/6e76ea86986b4b768938d9eb3f37bc13/ac04a7e000f541f7943dc09694a56512`. Opened in about 20 s, no repair prompt.
- **Banner:** "Different application scope. The page is in **UIBM W5 Fluent**." with the button "Edit in original scope". Save disabled. "Add content" and "Add data resource" are greyed.
- Tree: Body > Container 1 > Heading 1, Container 2 > Heading 2, Container 3 > Heading 3; no extra group node. Canvas shows the three cards in a row.
- I did not press Save or "Edit in original scope". **B = PASS.**

## S
Not run (path C; the answer says do not Save).

## N
Not asked for T5 (impersonation is kept for the final step).

## The answer's untested guesses and how they came out
| Guess | Result |
|---|---|
| Equal widths not given by the tested form | Right: 77.8 / 76.1 / 92.4 px. |
| `bundles` / `event_mappings` as `[]` build and install clean | Right. |
| Role row bound by name, own sys_id differs from the record list (V02) | Right: row `9d640eb8...`, role = instance itil. |
| 12 `sys_metadata` rows (2 `sys_module`) | Right. |
| Editor banner "Different application scope" or "Private application scope" | "Different application scope. The page is in UIBM W5 Fluent." |

## Hand fixes
None.

## Prompt problems found
None new. The v1.2 note T5-1 (read-back output paths from `project/`) did not show: the answer's `../records.json ../readback` paths work from `project/`.
Small note: the answer lists `project/build.log` as a file it made, and APPLY_STEPS then overwrite it with `tee build.log`. Harmless. (Section 14.3.)

## Session state
The install did not change the session's current application (Global) or update set (Default [Global]); checked in the page header after the install.

## sys_ids created
App `e4c2195ceb0d08929fe6115401628289` (12 rows), rollback context `4c5f987283b81b10d6401665eeaad304`. No incident read or changed. Added files: `readback/`, `project/install.log`, `project/build.gen.log`, rebuilt `project/dist/`.
