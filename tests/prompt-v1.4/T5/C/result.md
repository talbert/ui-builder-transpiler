# T5 path C (Fluent), result

**Status: PASS** (I, Q, R, B pass; S not run; N not asked for T5). No hand fix.

Tester run 2026-11-30, about 01:33 to 01:53 Denver. dev435256, UI Builder 30.1.12. `now-sdk` 4.14.3 with `-a pdi` (host checked: `https://dev435256.service-now.com`).

| Letter | Status | Note |
|---|---|---|
| I | PASS | `npm install` OK. `npx now-sdk build`: "Build completed successfully", `grep ERROR build.log` empty, no `author_elective_update` folder. `xml_to_records.py` + `check_page.py` on the build: 0 errors, 0 warnings, 0 notes. `npx now-sdk install -a pdi` (01:37:05 to 01:37:16): "Installation completed"; rollback context `318e2cf683bc1b10d6401665eeaad3f8`. `syslog` "Duplicate entry" in the last 20 min: 0 rows. `sys_metadata` of scope `6062f87ff9673a34fa14528035eb6daf`: 12 rows, as the answer said. |
| Q | PASS | `verify_readback.py ../records.json ../readback --alias pdi`: 0 errors, 0 warnings, 1 note (V02: the ACL role row is `e47876ab173c43b7a6267dd1914e5f7c`, bound to `itil` `282bf1fac6112285017366cb5f867469`; the answer says this is normal). ACL `x.906694.uibm-x5.*`: active, admin_overrides true, allow, read, `ux_route`. |
| R | PASS | `/x/906694/uibm-x5/home`. Wide (1512 px): 3 cards in one row, gap 16px, padding 16px, titles visible. 375 px iframe: one per row, full width, titles visible. No console error. |
| B | PASS | Editor URL from the answer opened. No repair prompt. Tree: Body > Container 1 > Heading 1, Container 2 > Heading 2, Container 3 > Heading 3, no extra group node. **Banner: "Different application scope. The page is in UIBM X5 Fluent."** with the button "Edit in original scope". Save disabled. Not saved. |
| S | not run | Path C: the answer says do not Save. |
| N | not asked | Access by impersonation is for the final step of the plan. |

## Pre-flight (read-only, from `project/`)
1. `sys_app` scope `x_906694_uibm_x5` or name "UIBM X5 Fluent": 0 rows. `sys_scope` `x_906694_uibm_x5`: 0 rows. Free.
2. `glide.appcreator.company.code` = 906694.
3. `sys_ux_page_registry` path `uibm-x5`: 0 rows (checked before the path A import). Free.
4. `itil` = `282bf1fac6112285017366cb5f867469`, global.
5. `sn_ui_builder` 30.1.12.

## Card sizes (getBoundingClientRect, through shadow DOM)

| Width | One | Two | Three | Parent |
|---|---|---|---|---|
| 1512 px window (y 52) | 77.8 x 88 | 76.1 x 88 | 92.4 x 88 | row, gap 16px |
| 375 px iframe (y 52 / 156 / 260) | 375 x 88 | 375 x 88 | 375 x 88 | column, gap 16px |

Same numbers as path A. **Equal widths in the wide row: no** (LAY-016 stays open). The answer said so before the test. Each stacked card is 88 px high (heading 54 + padding + border), not 32 px, as the answer's check asks.

## The answer's untested guesses and how they came out
| Guess | Result |
|---|---|
| Cards not equal width in the row | True, as said. |
| `sys_domain_path` `/` on page properties and screen (path C form) | Read back as written, no CHANGED. |
| `Acl()` binds `itil` by name; build id never on the target | True (V02 note). |
| Editor shows "Different application scope" and Save disabled | True. |

## Hand fixes
None.

## Prompt problems found
| # | Problem | Section |
|---|---|---|
| 1 | Same as v1.3 T5-2: the answer ships `project/build.log`, and APPLY_STEPS overwrite it with `tee build.log`. I kept the shipped one as `build.gen.log`. Harmless. | 14.3 |

The v1.2 note (read-back paths from `project/`) is gone: the tool now prints absolute paths.

## Session state
Not changed. The install does not touch the session's current application or update set.

## Records made
App `6062f87ff9673a34fa14528035eb6daf` "UIBM X5 Fluent" (12 rows: 10 records + 2 `sys_module`), rollback context `318e2cf683bc1b10d6401665eeaad3f8`. No incident read or changed.

## Files added
`readback/` (9 files), `project/install.log`, `project/build.gen.log` (the shipped build log), new `project/build.log`, `project/dist/built-records.json` (rebuilt), `project/node_modules/`.
