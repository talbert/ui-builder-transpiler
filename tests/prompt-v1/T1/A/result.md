# T1/A result: UIBM P1 Hello, path A (update set XML)

**Status: PASS** (I, Q, R, B, S pass; N not run). dev435256, UI Builder 30.1.12, 2026-11-29 about 10:27 to 10:55 Denver time. Applied exactly as `answer.md` says. No hand fix.

| Letter | Status | What I saw |
|---|---|---|
| I | PASS | Pre-flight: no registry with path `uibm-p1*`; role `itil` = `282bf1fac6112285017366cb5f867469` (the id in the file); UI Builder 30.1.12 (read with the Table API, because `now-sdk query sys_store_app` gives 403). Upload `uibm-p1.xml` as retrieved set "UIBM P1 Hello" `a00758df6a53434b283166d97bcb99d0`; Preview: state `previewed`, 0 rows in `sys_update_preview_problem`; Commit: "Succeeded in 1 Second", Total 11, Collisions 0. Local set `c8bf116a83fc9710d6401665eeaad340` (complete): `sys_update_set_log` 13 rows, all `Info`, no Error; `sys_update_xml` 11 rows (expected 11). |
| Q | PASS | `verify_readback.py records.json <dir>` after its printed queries (run with `now-sdk`, alias `pdi`): 0 errors, 0 warnings, 0 notes. ACL `now.uibm-p1.*`: `active` true, `admin_overrides` true, `decision_type` allow, `local_or_existing` Existing; role row with `itil`. |
| R | PASS | `/now/uibm-p1/home`: title "UIBM P1 Hello Home \| UIBM P1 Hello \| ServiceNow", H1 "Hello from P1". No console error. The page loads its own rows (resource URLs name the registry and app config of path A, not of path C). |
| B | PASS | Experience page: URL path `/now/uibm-p1/`, scope Global, Workspace App Shell, **Roles "itil"**. Editor opens with no repair prompt; tree Body > Heading 1; stage shows "Hello from P1". |
| S | PASS (no write) | Selected Body in the editor: Save stays disabled (the editor sees no change), so no Save could be pressed. `sys_ux_macroponent` `06ff15a3...` still `sys_mod_count` 0 afterwards. |
| N | NOT RUN | The negative case (a user with only `canvas_user`) needs a login as another user; not done (no impersonation, no other logins). |

## Hand fixes
None.

## Deviations and notes
- Same registry path as T1/C: both `sys_ux_page_registry` rows have `path` `uibm-p1` (Global `f2ec9c82...` and scope `x_906694_uibm_p1` `bffb937e...`). Both commit/install without error and each URL (`/now/...` and `/x/906694/...`) serves its own rows. See `../../results-T1-T3.md` (prompt finding P-SAMEPATH).
- `now-sdk query sys_store_app` returns 403 on this instance; the pre-flight check of the answer cannot run as written (prompt finding).
- `verify_readback.py` prints `npx now-sdk ...` commands; I ran them with the global `now-sdk` 4.14.2 from a folder without a project.

## sys_ids created
| Table | sys_id |
|---|---|
| `sys_ux_app_config` | `4750eefe6aac49d79d217b3d425c3712` |
| `sys_ux_page_registry` | `f2ec9c820c474079885002ea43b0bc0c` |
| `sys_ux_page_property` | `a49dcdc39512489681a7bec5fd90be63`, `31565538ddfa40bebebded43c34e8f39` |
| `sys_ux_screen_type` | `5a27cdd4e91045ff940b18852f0ddabc` |
| `sys_ux_app_route` | `44652e5c3f384bd685da20e38ae1629d` |
| `sys_ux_macroponent` | `06ff15a3a52e4970a79173d19685f8d2` |
| `sys_ux_screen` | `a38c76ac880d40c4ae9999c22c4fb99d` |
| `sys_uib_screen_test_values` | `afd9e8f6a84846958851f91b500a8e57` |
| `sys_security_acl` | `ac9e350c46514fcbb42627092b263a78` |
| `sys_security_acl_role` | `adabfb39d7d34a8f93dafe98b35d0edf` |
| `sys_remote_update_set` | `a00758df6a53434b283166d97bcb99d0` |
| `sys_update_set` | `c8bf116a83fc9710d6401665eeaad340` |
