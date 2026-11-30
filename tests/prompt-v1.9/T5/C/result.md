# T5 path C (Fluent), result

**Status: PASS** (I, Q, R, B pass; S not run, the answer says skip; N not asked). No hand fix.

Tester run 2026-11-30, about 15:33 to 15:39 Denver. dev435256, UI Builder 30.1.12, admin. now-sdk 4.14.3 in the project (global 4.14.2 used only for reads).

## Pre-flight (answer step 0 and the other reads)

All commands had `-a pdi`, as the answer wrote them.

| Read | Result | Expected |
|---|---|---|
| `sys_app` scope `x_906694_uibm_h5` or name "UIBM H5 Fluent" | empty | empty |
| `sys_scope` `x_906694_uibm_h5` | empty | empty |
| `sys_ux_page_registry` path `uibm-h5` and child paths | empty (the Global H5 row did not exist yet when I read) | no `x_` row |
| `sys_security_acl` `x.906694.uibm-h5.*` | empty | empty |
| `sys_user_role` `itil` | one row, `282bf1fac6112285017366cb5f867469` | one row |
| UI Builder version | `30.1.12` | `30.1.12` |

Order as the answer says: `npm install`, step 0, `npm run new-scope-id` (new scopeId `fa41a41128162b871a28f8b3b69af975`), build, install. The project came with the placeholder scopeId and no `dist/`, `target/`, `.now/` or `node_modules/`.

## Checks

| Letter | Status | Note |
|---|---|---|
| I | PASS | `npx now-sdk build`: "Build completed successfully", `grep ERROR build.log` empty. `dist/app/update` = 12 files. No `author_elective_update` folder. `xml_to_records.py` + `check_page.py` on the build: 0/0/0, RESULT clean. `npx now-sdk install -a pdi`: "Installation completed", rollback context `fb4eabb2837c9b10d6401665eeaad349`. syslog "Duplicate entry" in the last 15 minutes: empty. `sys_metadata` in the scope: 12 rows (2 `sys_module`, ACL, ACL role, app config, route, page, 2 page properties, registry, screen, screen type). Same as the answer says. |
| Q | PASS | `verify_readback.py records.json readback --alias pdi` printed 9 `npx now-sdk query ... -a pdi` commands; I ran them from `project/`, then the tool again: 0 errors, 0 warnings, 1 note V02 (ACL role row is `a2dd2da93f37495caf252c35208659c4`, role `itil` by name), RESULT clean. The answer said V02 would show. ACL: active, read, admin_overrides true, advanced false, allow; one role row, `itil`. |
| R | PASS | `/x/906694/uibm-h5/home`, window 1512 px: three cards in one row, gap 16 px, padding 16px, titles visible. 375 px iframe in my own tab: one per row, full width, order One, Two, Three. Widening the iframe again: 900 px and 660 px give the row back; 640 px gives the column. No console error. |
| B | PASS | Editor URL from check 8 opened with no repair prompt. Banner: "Different application scope. The page is in UIBM H5 Fluent." with the button "Edit in original scope" (not clicked). Tree: Container 1/2/3, each with its Heading, no extra group node. Save disabled. Not saved. The "Did you know?" form factor popover showed; not clicked. |
| S | not run | The answer says skip on path C (Section 14.3). Banner text recorded above. |
| N | not asked | Check 9 (impersonation) is for the final N step that runs alone. |

## Card sizes (getBoundingClientRect through shadow DOM, `now-uxf-page-simple-container`, ids `item-container_1..3`)

| Width | One | Two | Three |
|---|---|---|---|
| 1512 px (wide, one row, y 52; x 0 / 94 / 186) | 77.8 x 88 | 76.1 x 88 | 92.4 x 88 |
| 900 px and 660 px iframe | same as 1512 px | same | same |
| 640 px iframe (stacked) | 640 x 88 | 640 x 88 | 640 x 88 |
| 375 px iframe (stacked, x 0, y 52 / 156 / 260) | 375 x 88 | 375 x 88 | 375 x 88 |

**Equal widths in the wide row: no** (content width). LAY-016 stays open. The answer said so before the test.

## The answer's untested guesses and how they came out

- "Three narrow cards of slightly different widths at the left of the row": **true** (77.8 / 76.1 / 92.4).
- The stack starts when the page area is 640 px or less (`reference` `macroponent`): **true** in an iframe with no side frame: 660 px row, 640 px column.
- Row count 12 from the same source: **true**.
- `Acl()` binds `itil` by name and makes its own role row id: **true** (V02).
- Banner "Different application scope" or "Private application scope": it said **"Different application scope. The page is in UIBM H5 Fluent."**

## Hand fixes
None.

## Prompt problems found

| # | Problem | Section |
|---|---|---|
| C-1 | Still open (v1.8 T5-7): the project `README.md` (copied from `prompt/tools/fluent_template/README.md`) shows `now-sdk` commands with no `-a` and the placeholder `<x_scope>`. It is a help file, not the answer's command list, and it says to add `-a`; note only. | tools, CHK-017 |
| C-2 | `verify_readback.py` writes its read-back commands with absolute paths of the folder where you run it. The answer says to run it from "this folder" (the project folder); run from `T5/C/` the commands write to `T5/C/readback`, but `npx` must run in `project/`. I ran it in `project/`; it worked. Small wording point. | 14.4, CHK-002! |

Fixed since v1.8: FLU-043 reset now names `.now/` too (v1.8 T5-3); `prompt/tools/README.md` no longer says `npm run deploy` is `now-sdk install` with no `-a` (v1.8 T5-2).

## Alias and file rules
Every `now-sdk` command in the answer has `-a pdi`, except `npx now-sdk build` (offline, no alias needed). No placeholder, no invented alias. No browser download.

## Records left on the instance
App `fa41a41128162b871a28f8b3b69af975` "UIBM H5 Fluent" (scope `x_906694_uibm_h5`, 12 rows), rollback context `fb4eabb2837c9b10d6401665eeaad349`. No incident read or changed. Current application and update set not changed. Added in `project/`: `build.log`, `install.log`, `readback/`, `dist/`, `now.config.json` scopeId set by `new-scope-id`. `node_modules/` deleted after the run.
