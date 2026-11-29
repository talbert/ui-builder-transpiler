# UIBT-120: cross-scope rules

**Status: PASS** (letters I, Q, R). B, S, F not run. All runs as `admin`; a user without admin was not used.
dev435256, UI Builder 30.1.12, 2026-11-28 about 17:00 to 17:10 Denver, batch Q-backlog4, session application Global.

## What was written
Generator `gen_t120.py`; rows as sent `rows.json`; files in `out/`.

| File | Scope | Rows |
|---|---|---|
| `uibm-t120-tt10.xml` (22 rows) | `x_906694_tt10` ("TT10 Scoped Test", `runtime_access_tracking` empty) | includes "UIBM T120 Priv" (`access` `package_private`) and "UIBM T120 Pub" (`public`); transform brokers "UIBM T120 Private" (`private` = `true`), "UIBM T120 T10 Read" (reads `incident` and `sys_ux_list`), "UIBM T120 T10 Insert" (inserts into `sys_ux_list_menu_config`, `create_access` = `false`, and into `sys_ux_screen_type`, `create_access` = `true`); 3 broker ACLs (execute, no role); experience `uibm-t120`, page `home` |
| `uibm-t120-a.xml` (18 rows) | `x_906694_uibm_a` ("UIBM Scope Test A", `runtime_access_tracking` = `permissive`) | brokers "UIBM T120 A Read", "UIBM T120 A Insert" (same scripts), 2 ACLs; experience `uibm-t120a`, page `home` that binds the two TT10 brokers and imports the TT10 includes |
| `uibm-t120-g.xml` (30 rows) | Global | broker "UIBM T120 G Read"; experience `uibm-t120g`, pages `home` and `g2`; 5 broker ACLs |
| `caseb-broker.json` | named global application (Table API) | broker "UIBM T120 B Read" `0bdd5ddbc05378d672829b41d23080ed` |

Each page has five buttons. Each runs a client script that reads one key of `imports`: the TT10 `package_private` include, the TT10 `public` include, the case B `package_private` include of UIBT-116, the platform include `sn_sow_record.NACMUtils` (`public`) and the platform include `sn_now_list_common.ListControllerUtils` (`package_private`). On `home` pages each script lists its include in `sys_ux_client_script.includes`. On `g2` no script lists any include.

## I and Q
All three files: preview 0 problems, committed (retrieved sets `dc45ac492c71b06f1b062fd7a495ab1a`, `c0499c7fcfbe6d3eec8350711e8b04db`, `bf3c3d75647dc55383ddd90469d3f2c6`). Every row equals its payload; `sys_scope` = `sys_package` = the scope of the file (`rows-*-after-commit.json`). Nothing was refused at import: no preview problem for a cross-scope `includes` value or for a cross-scope broker id in `data`.

## R
| Page | Scope of the page | Result |
|---|---|---|
| `/x/906694/uibm-t120/home` | `x_906694_tt10` | own brokers run; all five imports work |
| `/x/906694/uibm-t120a/home` | `x_906694_uibm_a` | "TT10 private=true broker ran in scope x_906694_tt10"; TT10 read broker runs; "x_906694_tt10.UIBM T120 Priv -> got TT10 package_private include"; Pub works; "global.UIBM T116 Inc -> got CASE B include"; both platform includes: `typeof function` |
| `/now/uibm-t120g/home` | Global | the same: the `private` broker of TT10 runs, the `package_private` include of TT10 and of the case B application import fine, both platform includes are functions |
| `/now/uibm-t120g/g2` | Global, no script lists an include | no button changed the heading and the console showed no message. The scripts did not reach `api.setState`. So an include is only there when some script of the page lists it in `includes`. |

So the platform refused **no import and no binding** in this test. `access` = `package_private` did not block an import from another `x_` scope, from Global, or of a store include (`sn_now_list_common.ListControllerUtils`) into three custom scopes. `private` = `true` did not block a binding by sys_id from another `x_` scope or from Global.

Server scripts:
- Read broker text, in all scopes: "... ran in scope <scope> | incident count 162 | first sys_ux_list 00a08b02ff9472104603ffffffffff85". `gs.getCurrentScopeName()` is `x_906694_tt10`, `x_906694_uibm_a`, and `rhino.global` for both the true Global broker and the case B broker.
- Insert broker, both `x_` scopes: "sys_ux_list_menu_config: canCreate true, insert returned null | sys_ux_screen_type: canCreate true, insert returned <sys_id>". So a scoped script cannot insert into a UX table with `create_access` = `false`: `insert()` returns null, no error is thrown, and no row exists. The same script inserts into a table with `create_access` = `true`. The two rows it made (`sys_ux_screen_type` "UIBM T120 open insert tt10" `876ee1d283bc1710d6401665eeaad3f0` and "... uibm_a" `148ee95a83bc1710d6401665eeaad331`) have `sys_scope` = `sys_package` = `global`, not the scope of the script.

`sys_scope_privilege` after the page loads (none of the three applications had a row before):
| Source scope | `runtime_access_tracking` | Rows |
|---|---|---|
| `x_906694_uibm_a` | `permissive` | 7, all `status` = `allowed`, made at the first load: read on `incident`, `sys_ux_list` (target scope `sn_rec_list_menu_c` id `3db80278…`), `sys_ux_list_menu_config`, `sys_ux_screen_type`; create on `sys_ux_screen_type`; execute on scriptable `GlideRecord.setValue` and `GlideRecord.insert`. No row for create on `sys_ux_list_menu_config`. |
| `x_906694_tt10` | empty | 0. The scripts ran the same way. |
| named global application (case B) | `permissive` | 0 |
| Global | - | 0 |

## Open points
| Place | Statement in the monograph | What the test showed | Settled |
|---|---|---|---|
| ch06 6.3.11 (U-0258) | "A scoped app can import a platform include only when its `access` is `public`. ... No test proves it." | Wrong on this instance for admin: three custom scopes import the `package_private` store include `sn_now_list_common.ListControllerUtils` (`typeof function`). | yes (admin only) |
| ch14 14.12.1 (U-0615, U-0639) | "No test ran a scoped server script that inserts into a closed table. The expected result is a refusal." | Refused: `insert()` returns null with no exception; `canCreate()` is true. The open table accepts the insert. | yes |
| ch14 14.12.2 (U-0616) | "No test ran the broker scripts, so no test exercised runtime tracking." | Ran. With `permissive` tracking the first run creates `sys_scope_privilege` rows (7 for this script). With an empty `runtime_access_tracking` none are created. | yes |
| ch14 14.12.2 (U-0617) | "For case B, the expected number of rows is zero, because the scope string is `global`." | Zero rows, although the application has `permissive`. | yes |
| ch14 14.12.3, 14.17, ch15 15.x, ch18 18.12 q28 (U-0618) | "No test proved that a `package_private` include is blocked when a client script in another scope imports it." | It is not blocked: `x_` to `x_`, `x_` to Global, case B to Global, case B to `x_`, store to `x_` all import. The field did not act as a runtime gate for admin. A user without admin: needs a second user, not run. | yes (admin only) |
| ch14 14.12.3 (U-0619) | "In case B the include has the prefix `global.` ... If it uses the string, true Global scripts can import it." | True Global scripts import it (UIBT-116 page `g`, this test page `home`). So do `x_` scripts, so the question of string or id does not arise. | yes |
| ch14 14.12.4 (U-0620, U-0641) | "No test bound a private broker from another scope by `sys_id`." | Bound from `x_906694_uibm_a` and from Global: the broker runs. `private` does not gate the binding. | yes |
| ch14 14.17 (U-0625) | "Whether a Global client script or broker script meets any cross-scope check when it touches scoped tables." | A Global broker reads `sys_ux_list` (table of scope `sn_rec_list_menu_c`) with no check and no privilege row. No custom `x_` table exists on the instance, and no write was tried. | partly |
| ch14 14.17 (U-0633) | "Whether runtime tracking ever creates `sys_scope_privilege` rows for it" (case B) | No rows. | yes |
| ch14 14.17 (U-0640) | "Whether an `x_` broker script that reads a Global table creates `sys_scope_privilege` rows." | Yes with `permissive` tracking, no with empty tracking. | yes |

New, not in the chapters: a row that a scoped broker script inserts lands in scope `global`; `imports` holds an include only when some client script of the page lists it.

## Records
Experiences: `uibm-t120` and `uibm-t120a` (URL prefix `/x/906694/`), `uibm-t120g`. Brokers, includes, ACL ids: `rows.json` and the three `out/*.manifest.json`. Local update sets `8a0eed9683bc1710d6401665eeaad3cc` (TT10), `e83ea11a83bc1710d6401665eeaad383` (UIBM Scope Test A), `db5ead1a83bc1710d6401665eeaad3f4` (Global). 7 `sys_scope_privilege` rows of source scope "UIBM Scope Test A" made by the platform. Two `sys_ux_screen_type` rows made by the insert scripts.
