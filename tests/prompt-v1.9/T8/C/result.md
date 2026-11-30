# T8 path C (Fluent), result

**Status: PASS (with N)** (I, Q, R, B, N pass; S not run)

Tester run 2026-11-30, about 15:36 to 15:50 Denver time. dev435256, UI Builder 30.1.12, now-sdk 4.14.3, always with `-a pdi`.

| Letter | Status | Note |
|---|---|---|
| I | PASS | `npm install`, step 0, `npm run new-scope-id` (scopeId `415b168ba92e47291b43b6353fd47515`), `npx now-sdk build -a pdi`: "Build completed successfully", no ERROR, no delete folder, 36 files in `dist/app/update` (answer said 36). The registry file is `sys_ux_page_registry_2e36786dfc55baadf73129d4a0f00847.xml` (the `$id`). `check_page.py --copied d01b644877c94d3c802590bc6dd616ae`: 0 errors, 0 warnings, 86 notes, RESULT clean (answer: "about 86"). Install: "Installation completed", rollback context `56eee3b6837c9b10d6401665eeaad3e4`. |
| Q | PASS | syslog "Duplicate entry": empty. `sys_metadata` in the scope: 36 rows. Registry `2e36786dfc55baadf73129d4a0f00847`: "UIBM H8 Workspace", `uibm-h8`, `parent_app` `c86a62e2...`, shell `c276387c...`. Page properties of that registry: `actionConfigId` = `4f0a05d376c59f134916aab79bb3fc65` (unique_name `x_906694_uibm_h8.2e36786d....root.global.actionConfigId`), `listConfigId` = `897ef709d9af4267bd42a46ead7234cb` (the own list menu, not the stock Default). ACL: one row, active, admin_overrides, advanced false, allow. `verify_readback.py records.json readback --alias pdi`: 0 errors, 0 warnings, 1 note (V02 role by name), clean. `verify_readback.py dist/built-records.json readback-ws --alias pdi`: 0 errors, 0 warnings, 8 notes (V06 `order` = 1000 filled on 7 page properties, and one more note), clean. |
| R | PASS | INC0010207 "UIBM H8 test C" at `/x/906694/uibm-h8/record/incident/1f8febfa837c9b10d6401665eeaad314`: buttons "Save" and "UIBM H8 Ping". Click: a blue info message "Ping" at the top; the record did not change. |
| B | PASS | `/now/builder/ui/edit/experience/2e36786dfc55baadf73129d4a0f00847/90dfc47d7e4c4dd2975f43c9d73097ce/17a801a54af541e9a3c509dd8f482604`: "Record Default (Record Default)" opened, no repair prompt, 2 warnings. Banner "Different application scope. The page is in UIBM H8 Fluent." Not saved. |
| S | not run | Path C: no natural change. Banner text is under B. |
| N | PASS | INC0010209 "Other H8 test" in `/x/906694/uibm-h8`: only Save, no Ping. INC0010207 in the T7/C workspace `/x/906694/uibm-h7`: only Save. INC0010207 in Service Operations Workspace `/now/sow`: Save, Create incident task, Assign to me, Resolve; no Ping. Later, after T8/A was committed: INC0010208 "UIBM H8 test A" in `/x/906694/uibm-h8` showed exactly one "UIBM H8 Ping". |

## Pre-flight
Step 0: both reads empty (scope and name free). Path `uibm-h8`: empty. ACL `x.906694.uibm-h8.*`: empty. `itil` = `282bf1fac6112285017366cb5f867469`. `action_name` `uibm_h8_ping`: empty. Log: `tester/preflight.log`.

## The answer's untested guesses and how they came out
- **A 32-hex `$id` on `Workspace()` becomes the registry sys_id**, so `actionConfigId` can name the registry before the first build: TRUE on install. The registry is `2e36786dfc55baadf73129d4a0f00847` and the `actionConfigId` row has `page` = that id (shown by the read `page=2e36786d...` that returned it). This is the first install test of this form.
- An experience-restricted `client_script` assignment on path C: works (Ping shows, only here).
- The `actionConfigId` page property with no template row (type `string`, path C `unique_name`): works.
- No payload rows for a `client_script` action: works.
- Small answer error: "E8 side navigation: what `Workspace()` builds; **no "+" menu entries**". In fact `Workspace()` wrote `chrome_tab.newTabMenu` with "New incident" (the read shows it, and the tab bar has "+"). The T7/C answer says this right. Harmless.

## Hand fixes
None.

## Prompt problems found
1. Small: the 32-hex `$id` trick (registry sys_id = `Workspace()` `$id`) now has an install test; the prompt's tested way is still two builds and a literal from `keys.ts` (WSP-019). Section 6.4 / WSP-019 can name the `$id` form as tested.
2. Small: CONFIGURATION_NOTES E8 said "no '+' menu entries"; `Workspace()` with `tables: ['incident']` always writes one "New incident" entry (the T7/C answer states this). Section 6.4 could say it once more next to E8.

## Records left
App "UIBM H8 Fluent" `415b168ba92e47291b43b6353fd47515` (36 rows): registry `2e36786dfc55baadf73129d4a0f00847`, app config `614b8a9a43c34f6dacdee1e942458544`, record page `d01b644877c94d3c802590bc6dd616ae`, action config `4f0a05d376c59f134916aab79bb3fc65`, assignment `2161cb17d91a5aae42146d3e2c9d2e72`. Test incidents INC0010207 "UIBM H8 test C" (`1f8febfa837c9b10d6401665eeaad314`) and INC0010209 "Other H8 test" (`938febfa837c9b10d6401665eeaad3d5`), made by Table API, not changed later. Files added: `project/build.log`, `project/install.log`, `project/readback/`, `project/readback-ws/`, `project/dist/`, `project/target/`, `project/package-lock.json`, `tester/`, `npm-install.log`. `node_modules/` deleted.
