# T3 path C (Fluent), round 2, result

**Status: PASS** (pre-flight, I, Q, R, B, N pass; S not run). No hand fix.

Tester run 2026-12-25, 00:56 to 01:20 Denver time. dev435256, UI Builder 30.1.12, admin. Commands from `project/`, every now-sdk command that reads or writes the instance with `-a pdi`.

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | `sys_app` by scope or name: 0. `sys_scope`: 0. Path: 0. ACL `x.906694.uibm-l3.*`: 0. Company code 906694. `itil`: 1 row. 30.1.12. |
| I | PASS | scopeId `6a075c3b2f0a6c4e7c510748fd88d84a`. "Build completed successfully", no ERROR, "the install deletes nothing", 17 files, `check_page.py` 0/0/0 clean. "Installation completed" 00:59:13 (rollback context `f495917e83511f50d6401665eeaad385`). syslog "Duplicate entry": 0. `sys_metadata`: 17 rows. |
| Q | PASS | 9 commands (9 with `-a pdi`), 0 errors, 0 warnings, 1 note (V02, the role row by name: the answer says it is normal), RESULT: clean. |
| R | PASS (note) | 10 cards, clicks and direct URL work, no console error. The first open stayed white; the first reload worked (the answer allows two). |
| B | PASS | Both editor URLs open, no repair prompt, right trees. Banner "Different application scope. The page is in UIBM L3 Fluent.", Save disabled (the answer says both are normal). Save not pressed. |
| S | not run | |
| N | PASS | Direct URL, two states. Access as another user: not run (testers never impersonate). |

## R and N details
- First open of `/x/906694/uibm-l3/home` about 3 minutes after the install: white for about 45 s while several testers worked. I loaded it again: heading after 10 s, cards a few seconds later.
- Cards INC0010845 to INC0010836 = the first 10 rows of the Table API list `active=true^ORDERBYDESCsys_created_on` that I read a moment before.
- Sizes as path A: padding 16 px, cards 975x128, 8 px from card to card.
- Real clicks: INC0010843 -> "Incident INC0010843", "UIBM K4 double C", New. INC0010848 -> "UIBM L other test", New. INC0010836: the sys_id in the URL was right, but I left the page before the values came. The sys_id was in the URL each time.
- "Loading..." and then labels without values stood for 5 s or more after a click, with no loading sign.
- Direct URL `/x/906694/uibm-l3/detail/e94e74be831ddb50d6401665eeaad345`: INC0010833, "UIBM K3 test two changed again", "In Progress".
- Not run on this path: wrong id, and the list after a return (both done on path A, same page design).

## B details
- Home: Heading 1, Repeater 1 > Card Base Container 1 > Heading 2, Stylized text 1; Look Up Records 1; 1 warning (not opened).
- Detail: Heading 1, Label value 1, Label value 2; Look Up Records 1; "Missing test values for URL parameters"; 1 warning (not opened).

## Hand fixes
None.

## Prompt problems found
As path A: 8 px between cards, the editor notice "Missing test values" is not named, the list is not read again on a return (disclosed in the answer).

## Records left
App "UIBM L3 Fluent" `6a075c3b2f0a6c4e7c510748fd88d84a` (17 rows). `node_modules` deleted; `build.log`, `install.log`, `readback/`, `dist/`, `target/` and `src/fluent/generated/keys.ts` kept.
