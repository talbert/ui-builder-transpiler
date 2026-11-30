# T9 path C (Fluent), prompt v1.3: result

**Status: PASS.** No hand fix.

Tester run 2026-11-30, about 00:35 to 00:38 Denver. dev435256, UI Builder 30.1.12, admin. SDK 4.14.3, alias `pdi`.

| Letter | Status | Note |
|---|---|---|
| I | PASS | `npm install` ok; `npx now-sdk build`: "Build completed successfully", no ERROR line; no `author_elective_update` folder; 14 files in `dist/app/update`; `check_page.py` on the built records: clean. `npx now-sdk install -a pdi`: "Installation completed" (rollback context `6b7060b683f81b10d6401665eeaad348`). syslog "Duplicate entry" in the last 15 min: none. |
| Q | PASS | 14 `sys_metadata` rows in scope `3b3e35cf…`. `verify_readback.py`: 0 errors, 0 warnings, 1 note (V02: the `Acl()` role row is `8850f8aeb8b84644870783f51af8344c`, role `itil` `282bf1fa…`; expected), RESULT clean. Registry: `parent_app` empty, `root_macroponent` `1e3d29d9…`. |
| R | PASS | `/x/906694/uibm-w9/home`: H1 "Themed page", button "Button" (80 x 32) background `rgb(0, 121, 107)`; `.sn-canvas-header-container --tall` (1512 x 56) background `rgb(38, 50, 56)`; root `--now-color--primary-1` = `0, 121, 107`. No Unified Navigation element. No console error. |
| B | PASS (note) | Editor URL from the answer opened the page, no repair prompt, tree Heading 1 + Button 1, no extra group node, linter badge 1 ("Buttons need at least one event"). Banner: "Different application scope. The page is in UIBM W9 Fluent." with an "Edit in original scope" button; Save greyed. Note: the first open stayed a blank white page for about 20 s; a reload opened it at once. Probably load from other testers at the same time. |
| S | not run | Path C answer says skip; banner text recorded above. |
| N | PASS (theme part) | Shell kept Coral: `m2m_app_theme` for Unified Navigation still the same 2 rows after install; `/now/nav/ui/home` still `0,128,163` / `3,45,66` (table in `../A/result.md`). Access as non-admin users not run (final N step). |

## Pre-flight (read-only)
1. UI Builder `30.1.12`. 2. Path `uibm-w9`: no row. 3. Company code `906694`. 4. `itil` one row, Global. 5. `sys_app` scope `x_906694_uibm_w9`: none. 6. Names: none. All clear, easy to run.

## The answer's guesses and how they came out
- G1 theme on Portal App Shell with `parent_app: ''` in Fluent: stays empty after install; works. Confirmed.
- `Acl()` binds `itil` by name under its own role-row sys_id. Confirmed.
- 14 rows (12 + 2 `sys_module`). Confirmed.
- Editor banner "Different application scope ... Edit in original scope" (one of the two forms the answer named). Confirmed.
- "Roles: No roles found" or "itil" in the overview: not checked.

## Hand fixes
None.

## Prompt problems found
None.

## Records left on the instance
App "UIBM W9 Fluent" `3b3e35cfd3d9d9cd59a93438f0455c0f` (14 rows), rollback context `6b7060b683f81b10d6401665eeaad348`. No incident changed. Session current application and update set not changed. Added `readback/`, `install.log`; `build.log` and `dist/` rewritten by the build.
