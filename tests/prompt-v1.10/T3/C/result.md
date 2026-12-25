# T3 path C (Fluent), result

**Status: PASS** (pre-flight, I, Q, R, B, N pass; S not run). No hand fix.

Tester run 2026-12-24, 23:07 to 23:31 Denver time. dev435256, UI Builder 30.1.12, admin. Commands from `project/`, every now-sdk command that reads or writes the instance with `-a pdi`.

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | `sys_app` by scope or name: 0. `sys_scope`: 0. Path: 0 rows. ACL `x.906694.uibm-k3.*`: 0. `itil`: 1 row. `sn_ui_builder` 30.1.12. |
| I | PASS | scopeId `011b872d6a1569370e20ad1e295a95b8`. "Build completed successfully", no ERROR, "the install deletes nothing", 19 files, `check_page.py` clean (0/0/0). "Installation completed" 23:11:56 (rollback context `580d307a831ddb50d6401665eeaad316`). syslog "Duplicate entry": 0. `sys_metadata` in the scope: 19 rows. |
| Q | PASS | 10 commands (10 with `-a pdi`), 0 errors, 0 warnings, 1 note (V02, the role row by name: the answer says it is normal), RESULT: clean. |
| R | PASS | `/x/906694/uibm-k3/home`: heading and 10 cards = the Table API list. Clicks, direct URL and refresh work. No console error. |
| B | PASS (note) | Both editor URLs open, no repair prompt, right trees. Banner "Different application scope. The page is in UIBM K3 Fluent." Save not pressed. |
| S | not run | |
| N | PASS | Refresh, two states, direct URL. Access as another user: not run (testers never impersonate). |

## R and N details
- 10 cards: INC0010837, 0836, 0835, 0834, 0833, 0832, 0222, 0221, 0220, 0219, the same as the Table API at that moment. Same sizes and 8 px space as path A.
- Real clicks: INC0010836 -> "UIBM K8 test A", "State: New". INC0010833 -> "UIBM K3 test two changed", "State: In Progress". Values came after 0.2 s and 0.5 s.
- Refresh: with the detail of INC0010833 open I changed its short description. Home icon: the old text stood for 0.2 s, then "UIBM K3 test two changed again", no reload.
- Direct URL `/x/906694/uibm-k3/incident/e94e74be831ddb50d6401665eeaad345`: right values.
- As on path A: no visible tab strip was seen (the 0 px height was measured on path A only), no page padding.

## B details
- Home: Heading 1, Repeater 1 > Card Base Container 1 > Heading 2, Stylized text 1; Look Up Records 1; 1 warning. The first open took about 30 s on "Loading...".
- Incident: Heading 1, Stylized text 1, Stylized text 2; "Missing test values for URL parameters"; 1 warning (not opened).

## Hand fixes
None.

## Prompt problems found
| # | Problem | Kind |
|---|---|---|
| C-1 | Same as A-1 on path A: "A new tab opens inside the experience" is not what the user sees. | wrong text, small |
| C-2 | This answer does not say that the banner "Different application scope" is normal; the T4/C answer does. | small |
| C-3 | No loading sign, no page padding (as path A). | cosmetic |

## Records left
App "UIBM K3 Fluent" `011b872d6a1569370e20ad1e295a95b8` (19 rows). `node_modules` deleted; `build.log`, `install.log`, `readback/`, `dist/` and `src/fluent/generated/keys.ts` kept.
