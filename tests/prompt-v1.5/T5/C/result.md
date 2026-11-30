# T5 path C (Fluent), result

**Status: PASS** (I, Q, R, B pass; S not run; N not asked). No hand fix.

Tester run 2026-11-30, about 10:03 to 10:08 Denver. dev435256, UI Builder 30.1.12, SDK 4.14.3. `node_modules` was already there from generation, so `npm install` was not needed; `npx now-sdk build`, then `npx now-sdk install -a pdi` from `project/`.

| Letter | Status | Note |
|---|---|---|
| I | PASS | Build "Build completed successfully"; `grep ERROR build.log` empty; no `dist/app/author_elective_update/`; `dist/app/update/` 12 files; `xml_to_records.py` + `check_page.py` on the built output: 12 records, clean. Install 10:03:36 to 10:03:44: "Installation completed", rollback context `2d72e2b6837c5b10d6401665eeaad3fa`, app `4f5a214f93e58b8aaa337bc99d9b27e9`. `syslog` "Duplicate entry" in the last 15 min: 0 rows. `sys_metadata` in the scope: 12 rows (= the 12 the answer said). |
| Q | PASS | `verify_readback.py records.json readback --alias pdi`: 0 errors, 0 warnings, 1 note (V02: the role row is `4f1d2ed04ad649de90d2b135ec114c2c`, made by `Acl()`, bound to `itil` `282bf1fac6112285017366cb5f867469`), RESULT clean. ACL `d911e1f4c295424280765428765d2672` `x.906694.uibm-y5.*`: active true, read, ux_route, admin_overrides true, allow; one role row with `itil`. |
| R | PASS | `/x/906694/uibm-y5/home`: three cards in one row on wide; one per row at 375 px (iframe of the page in my tab); padding 16px; titles visible. No console error. Sizes below. |
| B | PASS | Editor URL from the answer opened with no repair prompt. Banner: "Different application scope. The page is in UIBM Y5 Fluent." with the button "Edit in original scope". Save disabled. Tree: Body > Container 1 > Heading 1, Container 2 > Heading 2, Container 3 > Heading 3, no extra group node. "Add content" and "Add data resource" are greyed out. |
| S | not run | No natural change; the editor is read-only in Global (banner above). |
| N | not asked | Access by impersonation is for the final N step. |

## Pre-flight (as the answer says, with `-a pdi`)
1. `sys_app` `scope=x_906694_uibm_y5^ORname=UIBM Y5 Fluent`: 0 rows. `sys_scope` `scope=x_906694_uibm_y5`: 0 rows. Scope and name are free.
2. `sys_ux_page_registry` path `uibm-y5`: 0 rows.
3. `itil` = `282bf1fac6112285017366cb5f867469`, Global.
4. `glide.appcreator.company.code` = 906694.
5. `sn_ui_builder` 30.1.12.
Easy; the commands work as written once the alias is put in.

## Card sizes (getBoundingClientRect of `NOW-UXF-PAGE-SIMPLE-CONTAINER`, found through shadow DOM)

| Width | One | Two | Three |
|---|---|---|---|
| 1512 px (wide, all at y 52) | 77.8 x 88 (x 0) | 76.1 x 88 (x 93.8) | 92.4 x 88 (x 185.9) |
| 375 px iframe (y 52 / 156 / 260) | 375 x 88 | 375 x 88 | 375 x 88 |

The same numbers as path A, to 0.1 px. Gap 16 px; computed padding 16px; heading box 30 px high. **Equal widths in the wide row: no** (each card as wide as its title). LAY-016 stays open; the answer said this before the test.

## The answer's untested guesses, and how they came out
- LAY-016 widths (content width in the row, full width and same height on the phone): confirmed.
- `Acl()` makes the role row under its own sys_id (`4f1d2ed0...`, as the build said) and binds `itil` by name: confirmed (V02 note).
- 12 rows = 10 + 2 `sys_module`: confirmed.
- Editor: "Save stays disabled or shows an application-scope banner": both seen.
- `sys_domain_path` "/" (the generator changed it by hand from A.1's `global`): read back clean.

## Hand fixes
None.

## Prompt problems found
| # | Problem | Section |
|---|---|---|
| C-1 | The answer ships `project/build.log` from generation; APPLY_STEPS overwrite it with `tee build.log` (still open from v1.3/v1.4 T5-1). I kept the generator's copy as `build.generator.log`. Harmless. | 14.3 |
| C-2 | The answer writes every command with `<alias>` (no alias in the facts, no ask-first question for it). No saved command file holds a literal `<alias>`; but `project/README.md` (the `fluent_template` README copied as is) has 6 lines with `-a <alias>` next to other placeholders (`<x_scope>`, `<repo>`). It is a template help file, not a command file of this run. Suggest an alias question in 15.1 (both generator notes ask for it). | 14 (CHK-017), 15.1, tools `fluent_template/README.md` |
| C-3 | The read-back commands must run from `project/` (where `npx` finds the SDK) while the tool runs from the run folder; the answer says this clearly. Note only. | 14.4 |

## Session state
Current application `global` and current update set `0f069bb055b703102ca070799200e85d` were the same before and after. Not changed. The install does not change them.

## Records left on the instance
App `4f5a214f93e58b8aaa337bc99d9b27e9` "UIBM Y5 Fluent" (12 rows), rollback context `2d72e2b6837c5b10d6401665eeaad3fa`. No incident read or changed.

## Files added in this folder
`readback/` (9 files), `tester/readback-commands.sh` (with the real alias), `project/install.log`, new `project/build.log`, `project/build.generator.log`. `project/node_modules` deleted at the end (rebuild with `npm install`).
