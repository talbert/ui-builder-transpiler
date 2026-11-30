# T6 path C (Fluent), result

**Status: PASS** (I, Q, R, B pass; S not run, banner recorded; N not asked for T6.)

Tester run 2026-11-30, about 10:04 to 10:14 Denver. dev435256, UI Builder 30.1.12, admin. Alias used: `pdi` (points to dev435256) in place of the answer's `YOUR_ALIAS`. The answer was followed exactly. No hand fix.

| Letter | Status | Note |
|---|---|---|
| I | PASS | `npm install` (SDK 4.14.3), `npx now-sdk build`: "Build completed successfully", no `ERROR` in `build.log`; no `author_elective_update` folder; 16 files in `dist/app/update`; `xml_to_records.py` + `check_page.py` on the build: clean. `npx now-sdk install -a pdi`: "Installation completed" in about 8 s (10:05:14 to 10:05:22). Rollback context `e9d22af6837c5b10d6401665eeaad398`. |
| Q | PASS | `syslog` "Duplicate entry" in last 15 min: empty. `sys_metadata` in scope `ea0376fe51a9c0ee7ab3f019c5d5e029`: 16 rows (= files in `dist/app/update`). `verify_readback.py --alias pdi`: 0 errors, 0 warnings, 1 note (V02, the expected `Acl()` role row under its own sys_id `4c1dc46b6d4d45c7ba3cbd4b96d71fc7`, bound to `itil`), RESULT clean. ACL `x.906694.uibm-y6.*` `3c5150b1ed5f48708994e475ea702b4e`: active, read, `admin_overrides` true, allow; one role row = `itil`. |
| R | PASS | First open after install worked. Both tabs switch; Overview shows "Overview text" (small body text); Details shows "Active incidents: 206"; live count 206. No batch call before the click, one after it, none on a second click. No console error. |
| B | PASS | Both editor URLs open with no repair prompt; trees as the answer says. Save is greyed out. |
| S | not run | Path C page is in another application. Editor banner: "Different application scope. The page is in UIBM Y6 Fluent." with a button "Edit in original scope". |
| N | n/a | T6 has no negative case. Access by impersonation is the final N step of the plan. |

## Pre-flight (all checks of step 0, with `-a pdi`)
- `sn_ui_builder` version `30.1.12`; company code `906694`.
- `sys_app` scope `x_906694_uibm_y6` or name "UIBM Y6 Fluent": empty. `sys_scope` `x_906694_uibm_y6`: empty.
- `sys_ux_page_registry` path `uibm-y6` or `uibm-y6/...`: empty.
- `itil` = `282bf1fac6112285017366cb5f867469` (global).
- Components: Tabs, Container, Stylized text, Heading, Page Template, Workspace App Shell: all six found. Event `f49aa75023071010b1e3c50947bf65de` = `MACROPONENT_VIEWPORT_LOAD_REQUESTED`: found.

All clear. Step 2 (make the alias) skipped: the alias exists.

## R (run time) in detail
- `/x/906694/uibm-y6/home` at 10:11 Denver (first open after the install): tabs "Overview" and "Details"; Overview is selected; "Overview text" shows as body text.
- Before the click (9 s after load): 0 `/api/now/v1/batch` calls (only `uxf/databroker/exec`, about 670 bytes, and the shell calls).
- Click on "Details": one `/api/now/v1/batch` call (about 5.1 KB, about 170 ms); heading "Active incidents: 206". Live count at 10:12 by `/api/now/stats/incident?sysparm_query=active=true&sysparm_count=true`: **206**. Equal.
- Back to Overview: "Overview text". Details again: no new batch call. No console error.

**True count?** Yes, up to 1000. `results.length` of "Look up multiple records", `limit` "1000", `returnFields` "number". 206 is above 10 and above the default page size (100) and equals the live count. Above 1000 it would show 1000 (the answer says so and asks).

**Load only when Details is clicked?** Yes. No batch call before the click, one after the first click, none after a second click.

## B (editor, read-only, no Save)
- Page `/now/builder/ui/edit/experience/e4950862bb6f4079b319fc83e3ff7f3e/7a7810450ab24d28878d6686d6951629/4229dc12c0394027812e23e3743182e2`: opens in about 20 s, no repair prompt. Tree: Body > Tabs 1 > Container 1 > Stylized text 1, Container 2 > Viewport 1. No extra group node. Canvas: Overview / Details and "Overview text".
- Sub-page (URL with the `/params/is-headless-viewport/...` suffix): opens in about 4 s as "Sub-page", "Back to UIBM Y6 Tabs". Tree: Body > Heading 1; data resource Look Up Records 1. No repair prompt.
- Banner on both: "Different application scope. The page is in UIBM Y6 Fluent." Save greyed out.

## The answer's untested guesses, and how they came out
| Guess | Result |
|---|---|
| Count = rows the look-up returns, `limit` "1000", `returnFields` "number" | Works: 206 = 206. |
| Sub-page screen has the same `macroponent_config` and `disable_auto_reflow` as a top-level screen | Works: builds, installs, renders, opens in the editor. |
| Details content mounts only on the first click; about 0.25 s delay | Confirmed: call about at the click, number shown within 3 s. |
| "Overview text" as Stylized text, `tag` `p` | Shows as body text. |
| Access for `itil` / denial for `canvas_user` | Not run here (final N step). |

## Saved command files
`T6/C/verify_commands.txt` holds the literal placeholder `YOUR_ALIAS` in all 9 `now-sdk query` lines (not `<alias>`, but still not a real alias). The answer says to replace it. I ran a copy with `pdi` from my scratchpad and did not change the file. The template `project/README.md` also has `<alias>` in its text, but it is the template's how-to, not a saved command file.

## Hand fixes
None.

## Prompt problems found
| # | Problem | Section |
|---|---|---|
| 1 | Saved command file holds a placeholder alias (`YOUR_ALIAS`) because the facts give no alias. The prompt should tell the model to ask for the alias, or not to save a command file with a placeholder (print the commands only). | 14.2 / 14.4, tools (`verify_readback.py` output) |
| 2 | Still open: "after about 0.25 s" in the run-time check (see T6/A). | 14.1 / 14.2, CMP-018 |
| 3 | Still open: P30 true count vs Section 0.3 (see T6/A). | 13.2 (P30), 0.3 |

## Session and tabs
The session's current application (`global`) and update set (Default [Global]) did not change. No impersonation, no sign-out. My Chrome tab was closed at the end.

## Records left on the instance
App `ea0376fe51a9c0ee7ab3f019c5d5e029` "UIBM Y6 Fluent" (16 rows), rollback context `e9d22af6837c5b10d6401665eeaad398`. No incident was written. Added `readback/` in this folder and `install.log`, `target/` in `project/`.
