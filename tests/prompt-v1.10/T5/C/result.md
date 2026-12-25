# T5 path C (Fluent), result

**Status: PASS** (pre-flight, I, Q, R, B pass; S not run; N: admin reads only). No hand fix.

Tester run 2026-12-24, 23:07 to 23:27 Denver. dev435256, UI Builder 30.1.12, admin. now-sdk 4.14.3 in the project.

## Pre-flight (answer steps 1 to 3)

`npm install` had no error. All reads with `-a pdi`, as printed.

| Read | Result | Expected |
|---|---|---|
| `sys_app` scope `x_906694_uibm_k5` or name "UIBM K5 Fluent" | empty | empty |
| `sys_scope` `x_906694_uibm_k5` | empty | empty |
| path `uibm-k5` and child paths | empty | no `x_906694_` row |
| ACL `x.906694.uibm-k5.*` | empty | empty |
| company code | 906694 | 906694 |
| role `itil` | one row | one row |
| components Heading and Container | 2 rows | 2 rows |
| UI Builder version | 30.1.12 | 30.1.12 |

## Checks

| Letter | Status | Note |
|---|---|---|
| I | PASS | `new-scope-id` gave `4c350fdf3a3ea3f93754b4950817e0a8`. Build: "Build completed successfully", no ERROR, "the install deletes nothing", 12 files, `check_page.py` 0/0/0 clean. `npx now-sdk install -a pdi`: "Installation completed" (23:11:04 to 23:11:15 Denver), rollback context `03dcf43a831ddb50d6401665eeaad390`. syslog "Duplicate entry": 0 rows. `sys_metadata` of the app: 12 rows, as the answer says. |
| Q | PASS | 9 commands, all `-a pdi`; `verify_readback.py`: 0 errors, 0 warnings, 1 note V02 (the role row is `c883b06d65e64b0ea141743e54ed02b6`, role `itil`), RESULT clean. The answer said V02 would show. |
| R | PASS | `/x/906694/uibm-k5/home`: first load was good within 10 s. Three cards in one row at 1456 and 768 px, one per row at 375 px. Padding 16px, gap 16 px. No console error. No control to press. |
| B | PASS | The editor URL opened with no repair prompt. Banner "Different application scope. The page is in UIBM K5 Fluent." Tree: Container 1/2/3, each with its Heading; canvas shows the cards. Save disabled, never pressed. |
| S | not run | Read only by the rules of this round. |
| N | admin reads only | ACL `x.906694.uibm-k5.*` `aff6559519e6476285f6ea88652cd469`: active, read, allow, admin_overrides true, advanced false; one role row, `itil`. Impersonation: not run. |

## Card sizes (getBoundingClientRect, ids `item-container_1..3`)

| Width | One | Two | Three |
|---|---|---|---|
| 1456 px window, 768 px frame, 641 px frame (row; x 0 / 93.8 / 185.9) | 77.8 x 88 | 76.1 x 88 | 92.4 x 88 |
| 640 px frame (column) | 640 x 88 | 640 x 88 | 640 x 88 |
| 375 px frame (column, y 52 / 156 / 260) | 375 x 88 | 375 x 88 | 375 x 88 |

Frames: same origin, in my own tab; I did not resize the shared window. The change is exactly between 641 and 640 px, as the answer says ("640px and below").
Equal widths in the row: no; the answer says so.

## Hand fixes
None. I ran the tools from `prompt/tools` in place of the generator's scratch copy; the two copies of the tool scripts are the same.

## Prompt problems found

| # | Problem | Section |
|---|---|---|
| C-1 | Small: the tool commands hold absolute paths of the generator's scratch folder, and this answer, unlike the path A one, does not say to change them when the project is moved. | 14.2, 14.4 |

Fixed since v1.9: the template `README.md` now has `-a` on its `query` and `install` commands; `package.json` no longer has a `now-sdk` script that calls an instance with no alias; the read-back commands are saved relative to the project folder and run there.

## Records left on the instance
App `4c350fdf3a3ea3f93754b4950817e0a8` "UIBM K5 Fluent" (12 rows), rollback context `03dcf43a831ddb50d6401665eeaad390`. No incident made or changed. Added in `project/`: `build.log`, `install.log`, `dist/`, `target/`, `readback/`, `readback_commands.sh`, `package-lock.json`, the real `scopeId`. `node_modules` deleted.
