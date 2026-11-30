# T5 path C (Fluent), result

**Status: PASS** (I, Q, R, B pass; S not run, as the answer says; N not asked). No hand fix.

Tester run 2026-11-30, about 13:16 to 13:24 Denver. dev435256, UI Builder 30.1.12. Project `T5/C/project`, SDK 4.14.3 (from `npm install`).

| Letter | Status | Note |
|---|---|---|
| I | PASS | `npm install` OK. `npx now-sdk build`: "Build completed successfully", no `ERROR` line, no delete folder, `dist/app/update/` 12 files, `check_page.py dist/built-records.json` 0/0/0 RESULT clean. `npx now-sdk install -a pdi`: "Installation completed" (13:17:56 to 13:18:04), rollback context `58fe8f7e83749b10d6401665eeaad352`. Check 2: no "Duplicate entry" in `syslog`. Check 3: 12 `sys_metadata` rows in scope `093d7553d8d8813ff871d76f96ac7381`. |
| Q | PASS | The 9 commands of `readback_commands.sh` (all `npx now-sdk query -a pdi`), then `verify_readback.py ../records.json ../readback --alias pdi`: 0 errors, 0 warnings, 1 note (V02: role row is `020a1932602b44febd89a08dac4018c8`, role `itil` `282bf1fac6112285017366cb5f867469`; the answer said this would happen), RESULT clean. Check 6: ACL `x.906694.uibm-n5.*` `f8f0bec6ccfb42fda450b9d470de56da` active, read, ux_route, admin_overrides true, allow; one role row with `itil`. |
| R | PASS | `/x/906694/uibm-n5/home` at 1512 px: three cards in one row; 375 px iframe: one per row. Same numbers as path A (table below). No console error. |
| B | PASS | Editor URL of the answer opened in about 10 s, no repair prompt. Tree: Body > Container 1 > Heading 1, Container 2 > Heading 2, Container 3 > Heading 3; no extra group node. Banner: "Different application scope. The page is in UIBM N5 Fluent." with the button "Edit in original scope"; Save disabled. |
| S | not run | The answer says skip (Section 14.3, row S). Editor banner text recorded above. |
| N | not asked | Check 9 (impersonation) is not done by testers in this rerun. |

## Pre-flight (steps 0 and 1, all with `-a pdi`)
- `sys_app` scope `x_906694_uibm_n5` or name "UIBM N5 Fluent": empty. `sys_scope` `x_906694_uibm_n5`: empty. So scope and name are free.
- `npm run new-scope-id`: "scopeId is already set: 093d7553d8d8813ff871d76f96ac7381" (as step 4 says).
- `sys_ux_page_registry` path `uibm-n5`: one row, `6ab373de18364ee8ba5b91a7fd2e4c13`, scope global (the T5/A run, committed a minute before). The answer says a Global row is no clash; true (both pages work at the same time).
- `itil` = `282bf1fac6112285017366cb5f867469`. UI Builder 30.1.12.
The steps were clear and easy to follow.

## Card sizes (getBoundingClientRect through shadow DOM; card = `now-uxf-page-simple-container` with padding 16px)

| Width | One | Two | Three |
|---|---|---|---|
| 1512 px (one row, y 52) | 77.8 x 88 (x 0) | 76.1 x 88 (x 93.8) | 92.4 x 88 (x 185.9) |
| 375 px iframe (stacked) | 375 x 88 (y 52) | 375 x 88 (y 156) | 375 x 88 (y 260) |

Headings 43.8 / 42.1 / 58.4 x 54 at wide, 341 x 54 at 375 px; computed padding 16px; `flex: 0 1 auto` on each card.
**Equal width in the wide row: no** (LAY-016 stays open). The answer said this before the test.

## The answer's untested guesses and how they came out
- Content-wide cards in the row, full width on a phone: true.
- "The install makes the role row under its own sys_id; in the build it is `020a1932...`": true, the instance row has that id.
- "A Global `/now/uibm-n5` row is no clash" (ID-006!): true.
- "The banner says the page is in another application scope": true, text above.
- Non-admin access: not tested here (no impersonation in the shared session).

## Hand fixes
None.

## Command files and alias
`readback_commands.sh`: `-a pdi` on all 9 lines. Every instance command in `answer.md` has `-a pdi`; `npx now-sdk build` has none (offline, right). No placeholder, no invented alias.
The template file `project/README.md` still lists commands with no `-a` and `<x_scope>` placeholders (it warns about the default alias). It is a help file, not a command file. Note only (same as v1.6 T5-2).

## Prompt problems found
| # | Problem | Section |
|---|---|---|
| C-1 | The answer ships `project/build.log`, and step 6 overwrites it with `tee build.log`. Harmless (open since v1.3). | 14.3 |
| C-2 | `project/README.md` from the template has no-alias commands with placeholders (see above). Note only. | tools (`fluent_template/README.md`), CHK-017 |
| C-3 | Check 7 says "narrow window or the device toolbar"; a 375 px iframe in the tester's own tab works too. Check 9 asks for impersonation. Notes only. | 14.3 |

## Records left on the instance
App `093d7553d8d8813ff871d76f96ac7381` "UIBM N5 Fluent" (12 rows), rollback context `58fe8f7e83749b10d6401665eeaad352`. No incident was read or changed. The session's current application (Global) and update set (Default [Global]) were the same before and after. Added: `readback/`, `project/install.log`; `project/build.log` and `project/dist/` rewritten by the build. `project/node_modules` deleted at the end.

## After reading gen-notes.md (read after the results above were written)
- Note 1 (the project ships with a `scopeId` already set; `new-scope-id` then prints "already set"): this is what happened, and the answer's step 4 said so. It worked. The prompt should still say which form the delivered project carries.
- Note 2 (keep the `scopeId` when the scope is taken): not tested, the scope was free.
- Notes 3 to 7 (card form, equal widths, `default`-only styles, Container names, heading level): same as path A; the tested form works, equal widths stay open (LAY-016).
- Note 9 (path and role checks as "step 1"): easy to follow as written; no problem in practice.
