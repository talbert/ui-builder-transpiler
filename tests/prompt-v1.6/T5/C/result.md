# T5 path C (Fluent), result

**Status: PASS** (I, Q, R, B pass; S not run, as the answer says; N not asked). No hand fix.

Tester run 2026-11-30, about 11:38 to 11:44 Denver. dev435256, UI Builder 30.1.12. Commands run in `T5/C/project`; every `now-sdk` command that talks to an instance ran with `-a pdi`. `now-sdk build` has no `-a` option (checked with `build --help`); it ran offline, as the answer says.

| Letter | Status | Note |
|---|---|---|
| I | PASS | `npm install` OK. `to_fluent.py` wrote the same `.now.ts` as shipped (10 records; its page check clean). `now-sdk build`: "Build completed successfully", `grep ERROR` empty. No `author_elective_update` folder. `xml_to_records.py` + `check_page.py` on the build: 12 records, clean. `now-sdk install -a pdi` (11:39:35 to 11:39:45): "Installation completed", rollback context `e36836f683709b10d6401665eeaad33c`. syslog "Duplicate entry" in the last 15 min: none. |
| Q | PASS | `sys_metadata` in scope `6f3638a3fcccca5cceb48dba37a391e6`: **12** rows, as the answer says (8 UX rows, ACL, ACL role, 2 `sys_module`). ACL role row `9f80611129f14cbeb785cb9d477f3c74` bound to `itil` `282bf1fac6112285017366cb5f867469`. `verify_commands.txt` (all `-a pdi`) then `verify_readback.py ../records.json ../readback --alias pdi`: 0 errors, 0 warnings, 1 note (V02, the role row id, expected), RESULT clean. ACL `x.906694.uibm-m5.*`: active, admin_overrides, read, allow, ux_route. |
| R | PASS | `/x/906694/uibm-m5/home` at 1512 px: three cards in one row; 375 px iframe: one per row, full width, titles visible. Same numbers as path A (table below). No console error. |
| B | PASS | Editor URL of the answer opened with no repair prompt. Banner: "Different application scope. The page is in UIBM M5 Fluent." with "Edit in original scope"; Save disabled; "Add content" greyed. Tree: Container 1 to 3, each with its Heading, no extra group node. |
| S | not run | The answer says skip S on path C (Section 14.3). Editor banner recorded above. |
| N | not asked | Access check by impersonation is left to the final N step (PLAN). |

## Pre-flight (all with `-a pdi`)
- Step 0: `sys_app` scope `x_906694_uibm_m5` or name "UIBM M5 Fluent": empty. `sys_scope` `x_906694_uibm_m5`: empty. So scope and name are free.
- Path query `uibm-m5`: empty. Role `itil`: one row, Global.
The branch table was clear.

## Card sizes (getBoundingClientRect through shadow DOM)

| Width | One | Two | Three |
|---|---|---|---|
| 1512 px (one row, y 52) | 77.8 x 88 (x 0) | 76.1 x 88 (x 93.8) | 92.4 x 88 (x 185.9) |
| 375 px iframe (stacked) | 375 x 88 (y 52) | 375 x 88 (y 156) | 375 x 88 (y 260) |

Padding 16px on each card; heading 30 px high (341 px wide at 375). **Equal width in the wide row: no** (LAY-016 stays open). The answer said so before the test.

## The answer's untested guesses and how they came out
- Row count 12 = files in `dist/app/update/`: true.
- "In the row each card is as wide as its title, not equal widths": true.
- Phone switch at page width 640 px or less: at 375 px it stacks.
- "UI Builder may show Roles: No roles found or itil": not looked at (the ACL rows were read instead, as the answer says).
- Editor: "Save stays disabled (other application)": true.

## Hand fixes
None.

## Command files and alias
`verify_commands.txt` holds `-a pdi` on every now-sdk line. All instance commands in `answer.md` have `-a pdi`; only `now-sdk build` has none (it has no `-a` option). No placeholder and no invented alias in the run command files. `project/README.md` (copied from `prompt/tools/fluent_template/`) has template commands with no `-a` and with `<x_scope>` / `<app name>` placeholders; it is a help file, not a run command file, and it says plainly that commands without `-a` use the default alias.

## Prompt problems found
| # | Problem | Section |
|---|---|---|
| C-1 | Still open from v1.3 to v1.5: the project ships `build.log`, and APPLY_STEPS overwrite it with `tee build.log`. Harmless. | 14.3 |
| C-2 | The template `README.md` in the project lists now-sdk commands with no `-a`. A user who copies them on a Mac whose default alias is another instance would go to the wrong instance. The README warns about this, so it is a note only. | tools (`fluent_template/README.md`), CHK-017 |

## Records left on the instance
App `6f3638a3fcccca5cceb48dba37a391e6` "UIBM M5 Fluent" (12 rows), rollback context `e36836f683709b10d6401665eeaad33c`. No incident read or changed. The session's current application and update set were not changed (global / `0f069bb055b703102ca070799200e85d`). Added: `readback/`, `project/install.log`, `project/target/` (build package). `project/node_modules` deleted at the end.

## After reading gen-notes.md (read after the results above were written)
- Note 1 (Container `d356d14b...` has three names in the prompt: "Container" in 5.1 and P05, other names such as "Flexbox", "Grid", "Four columns" in Appendix H): in the editor tree the nodes show as "Container 1" to "Container 3", and they work. The Appendix H names are presets of the same component. Worth one line in H.0.
- Note 2 (node `styles` with `default` only): works.
- Note 6 (row count with 2 `sys_module` rows): `sys_metadata` gave 12, with the 2 `sys_module` rows inside. The answer was right.
- Note 9 (`prompt/tools/README.md` says "version 1.4"): true, line 3 of that README. Stale text (tools section).
- Note 10 (prompt size): the file is 770,436 bytes, so "about 770 KB" is right.
