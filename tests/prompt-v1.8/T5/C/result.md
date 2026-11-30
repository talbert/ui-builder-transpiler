# T5 path C (Fluent), result

**Status: PASS** (I, Q, R, B pass; S not run; N not asked). Tester run 2026-11-30, about 14:21 to 14:28 Denver. dev435256, UI Builder 30.1.12, admin.

## Pre-flight (answer step 0 and other reads, all with `-a pdi`, after `npm install`, before `npm run new-scope-id`)
| Read | Result |
|---|---|
| `sys_app` scope `x_906694_uibm_j5` or name "UIBM J5 Fluent" | empty |
| `sys_scope` `x_906694_uibm_j5` | empty: scope and name free, branch 1 "go on" |
| path `uibm-j5` and child paths | empty (the T5/A Global row was made a few minutes later; it is no clash) |
| route ACL `x.906694.uibm-j5.*` | empty |
| `itil` | `282bf1fac6112285017366cb5f867469` |
| `sn_ui_builder` version / company code | 30.1.12 / 906694 |

## Letters
| Letter | Status | Note |
|---|---|---|
| I | PASS | `npm run new-scope-id`: `299a986d920aebc21ed6a700ef3ef130`. `npx now-sdk build`: "Build completed successfully", `grep ERROR build.log` empty, no `author_elective_update/`, 12 files in `dist/app/update`; `xml_to_records.py` + `check_page.py`: clean. `npx now-sdk install -a pdi`: "Installation completed" (14:22), rollback context `26ad5f7683789b10d6401665eeaad3f7`. syslog "Duplicate entry" in the last 15 min: empty. `sys_metadata` in the scope: 12 rows (= files). |
| Q | PASS | `verify_readback.py ../records.json readback --alias pdi` printed 10 lines with `now-sdk`, all with `-a pdi` (saved as `readback_commands.sh`); ran them; the tool again: 0 errors, 0 warnings, 1 note (V02: `Acl()` role row under `b295c2d4f9d145ac82f93a5cb964282a`, role `itil`; expected). ACL `1a30fc436c1748449fc669a8484a7aa0`: active, read, admin_overrides true, decision_type allow. |
| R | PASS | `/x/906694/uibm-j5/home`: same layout and the same numbers as path A to 0.1 px (table below). No console error. |
| B | PASS | Answer's editor URL opens; banner "Different application scope. The page is in UIBM J5 Fluent." with "Edit in original scope"; tree Container 1..3 each with its Heading, no extra group node; no repair prompt; Save disabled. Not pressed Save. |
| S | not run | Answer says skip on path C; banner text recorded above. |
| N | not asked | Final N step does access. |

## Card sizes
| Width | One | Two | Three |
|---|---|---|---|
| 1512 px (one row, y 52) | 77.8 x 88 | 76.1 x 88 | 92.4 x 88 |
| 375 px iframe (stacked, y 52 / 156 / 260) | 375 x 88 | 375 x 88 | 375 x 88 |

Padding 16px, gap 16px, `flex: 0 1 auto`, headings 30 px high, 17 px in from the card edge, visible. **Equal widths in the wide row: no.** LAY-016 stays open.

## The answer's untested guesses and how they came out
- Content-width cards in the row, full width in the column: true.
- `admin_overrides` true lets admin open it: true (admin opened it).
- The project delivered with the `scopeId` placeholder (FLU-043): the order `npm install`, step 0, `new-scope-id`, build, install worked with no change.

## Hand fixes
None. ("-a pdi" was in every command of the answer already.)

## Prompt problems found
| # | Problem | Section |
|---|---|---|
| C-1 | `prompt/tools/README.md` line 39 still says "`npm run deploy` is `now-sdk install` with no `-a`", while the v1.8 note (line 200) and `fluent_template/README.md` say the script is removed (and `package.json` has none). Text contradiction; confirmed. | tools README |
| C-2 | FLU-043 reset names `dist/` and `target/` only; the build also writes `.now/bom.json` with the temporary scope id. The generator deleted it. After my build `.now/` is there again with the real id (harmless). | 6.1, 14.2, FLU-043 |
| C-3 | Static card pattern, `queries` in node styles, equal widths (LAY-016): same as path A, still open. | 2.4, 13.2, LAY-016 |
| C-4 | The template `README.md` in the project lists now-sdk commands with no `-a` and `<x_scope>` placeholders (help file, not a command file). Still open; note only. | tools (`fluent_template/README.md`), CHK-017 |
| C-5 | Where the read-back folder goes on path C is not said (the answer used `readback/` in the project folder, which works). | 14.3, 15.1.1 |

## Records left on the instance
App `299a986d920aebc21ed6a700ef3ef130` "UIBM J5 Fluent" (12 rows), rollback context `26ad5f7683789b10d6401665eeaad3f7`, ACL role row `b295c2d4f9d145ac82f93a5cb964282a`. No incident read or changed. Current application and update set not changed. Files added in `project/`: `build.log`, `install.log`, `dist/`, `target/`, `.now/`, `readback/`; `../readback_commands.sh`. `node_modules` deleted.
