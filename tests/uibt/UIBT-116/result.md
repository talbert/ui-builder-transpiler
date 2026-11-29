# UIBT-116: a named application in global scope (case B) and name clashes

**Status: PASS** (letters I, Q, R, B, N). S and F not run. The part "which ACL name the runtime reads for a user without admin" needs a second user: not run.
dev435256, UI Builder 30.1.12, 2026-11-28 about 16:50 to 17:05 Denver, batch Q-backlog4, user `admin`, session application Global (never changed).

## What was written
Generator: `gen_t116.py` (helper `../_Q-backlog4/qlib.py`). Rows as sent: `rows.json`. Files: `out/uibm-t116b.xml`, `out/uibm-t116g.xml`.

| Step | How | Rows |
|---|---|---|
| 1 | Update set XML, application "UIBM Scope Test B GlobalApp" (`sys_app` `e50fc91ae89342c9bb1e4b6cf36f6751`, scope string `global`), 21 rows | Set C: experience "UIBM T116" (path `uibm-t116`), page `home`, 5 client scripts; route ACL pair `now.uibm-t116.*` + `canvas_user`; transform brokers "UIBM T116 Lanes" (`api_name` written: `global.UIBM T116 Lanes`) and "UIBM T116 NoApi" (`api_name` left out); client script includes "UIBM T116 Inc" (`api_name` written) and "UIBM T116 IncAuto" (`api_name` left out); audience "UIBM T116 Aud" (`api_name` left out); the two page properties with `unique_name` left out |
| 2 | Update set XML, Global, 13 rows | Twins with the same names and the same `api_name`: broker "UIBM T116 Lanes", include "UIBM T116 Inc", audience "UIBM T116 Aud"; a Global page `g` with 5 Global client scripts in the same experience |
| 3 | Table API, `sysparm_transaction_scope` = the application | broker "UIBM T116 Auto", include "UIBM T116 AutoInc", audience "UIBM T116 AutoAud", page property `uibmT116Prop`: no `api_name`, no `unique_name` sent |
| 4 | Table API, Global | the same three names again, and page property `uibmT116PropG` |
| 5 | Update set XML of test UIBT-120 (Global) | `ux_data_broker` execute ACLs (no role) for the three case B brokers, so that they can run |

## I
- File 1: retrieved set `70c45c27a033188e3eb8eaede582fbb7`, preview 0 problems, committed. Local update set `d8bc655283bc1710d6401665eeaad342`, `application` = the case B application. Uploaded and committed while the session application was Global.
- File 2: retrieved set `3bcd4691981bfea3ed01be309dcd308c`, preview **0 problems**, state **committed**. But two rows were NOT written (see Q). Local update set `cf0d6d9283bc1710d6401665eeaad36e`.

## Q
After file 1 (`rows-b-after-commit.json`): all 21 rows exist, every sent field is unchanged.
- `sys_scope` and `sys_package` of every row, also of the `sys_security_acl` row: `e50fc91ae89342c9bb1e4b6cf36f6751` (the application sys_id).
- `sys_ux_client_script_include.api_name` left out in the file: the commit filled it, `global.UIBM T116 IncAuto`.
- `sys_ux_applicability.api_name` left out: the commit filled it, `global.UIBM T116 Aud`.
- `sys_ux_data_broker_transform.api_name` left out: stays EMPTY after the commit.
- `sys_ux_page_property.unique_name` left out: stays EMPTY after the commit.

After file 2 (`rows-g-after-commit.json`, `commit-log-errors-g.json`):
- The Global broker "UIBM T116 Lanes" and the Global include "UIBM T116 Inc" do **not exist**. `sys_update_set_log` of the local set has two rows with status Error: `java.sql.BatchUpdateException: Duplicate entry 'global.UIBM T116 Lanes' for key 'api_name'` (table `sys_ux_data_broker`) and `Duplicate entry 'global.UIBM T116 Inc' for key 'api_name_2'` (table `sys_ux_client_script_include`), then "Write for null_<sys_id> was unsuccessful, subsequent records in the file will skip loading". The retrieved set still says `committed`, the preview showed no problem, and the local set still holds a `sys_update_xml` row for each of the two missing records.
- The Global audience "UIBM T116 Aud" DOES exist. Two `sys_ux_applicability` rows now have `api_name` = `global.UIBM T116 Aud` (one in the application, one in Global). That table has no unique database index on `api_name`.

Table API (steps 3 and 4):
| Table | Case B insert | Value the platform computed | Global twin |
|---|---|---|---|
| `sys_ux_data_broker_transform` | 201 | `api_name` = `global.UIBM T116 Auto` | **403** "Error during insert of sys_ux_data_broker_transform (UIBM T116 Auto)" |
| `sys_ux_client_script_include` | 201 | `api_name` = `global.UIBM T116 AutoInc` | **403** "Error during insert of sys_ux_client_script_include (UIBM T116 AutoInc)" |
| `sys_ux_applicability` | 201 | `api_name` = `global.UIBM T116 AutoAud` | **403** "Error during insert of sys_ux_applicability (UIBM T116 AutoAud)" |
| `sys_ux_page_property` | 201 | `unique_name` = `global.33b6ec87bea0475f0188cd6d9f0db68e.root.global.uibmT116Prop` | 201, `global.<registry>.root.global.uibmT116PropG` |
All four case B rows have `sys_scope` = `sys_package` = the application sys_id.

## R
`/now/uibm-t116/home` (case B page) and `/now/uibm-t116/g` (Global page in the same experience) both render. Prefix `/now/`.
- Includes: every button shows "Result: CASE B include": the script that lists the case B include, the script that lists only the (missing) Global twin, the scripts that list both, and the script with an empty `includes` field. So (1) only one row can own an `api_name`, and it is the first one written; (2) a true Global client script imports the `package_private` include of the case B application; (3) `imports` is filled for the whole page, not per script: a script with no `includes` still gets an include that another script of the page lists (compare page `g2` of UIBT-120, where no script lists an include and no script produced a result).
- Brokers (seen on `/now/uibm-t120g/home` after the ACLs of step 5): "CASE B broker, scope rhino.global, app global"; "case B broker with no api_name ran"; "auto B". Before the ACLs existed the three headings were empty (a transform broker with no ACL fails also for admin, as in UIBT-27). `gs.getCurrentScopeName()` in a case B broker is `rhino.global`, `gs.getCurrentApplicationId()` is `global`: the same as for a true Global broker.

## B
`/now/builder/ui/experience/33b6ec87bea0475f0188cd6d9f0db68e`: URL path `/now/uibm-t116/`, Application scope "UIBM Scope Test B GlobalApp", App shell "Workspace App Shell", **Roles "canvas_user"**. Pages "UIBM T116 Home" (`/home/`, Landing) and "UIBM T116 Global page" (`/g/`). The page editor was not opened; no Save.

## Open points
| Place | Statement in the monograph | What the test showed | Settled |
|---|---|---|---|
| ch13 13.16.4 (U-0583) | "In application B the `api_name` starts with `global.`. A row of true Global with the same name would have the same `api_name`. We did not test such a clash." | Brokers and client script includes: the clash cannot exist. `api_name` has a unique database index. Table API: 403. Update set commit: the second row is silently not written (error only in `sys_update_set_log`), the set still reads "committed". Audiences: Table API 403, but a commit writes a second row with the same `api_name`. | yes |
| ch14 14.5.1 (U-0597) | "No test shows a case B experience that has a route ACL. So we do not know the Roles text for that case." | UI Builder shows Roles "canvas_user" for a case B experience with the ACL `now.<path>.*` (ACL rows in the application). | yes |
| ch14 14.7 table (U-0601) | "`sys_ux_client_script_include.api_name` in case A and case B: Both get the prefix `global.`. The test did not create two rows with the same full name." | Two rows cannot share it (unique index `api_name_2`; 403 on the Table API; a commit drops the second row). | yes |
| ch14 14.7 table (U-0602) | "`sys_ux_applicability.api_name` in case A and case B: Same as above." | Table API refuses the twin (403). A commit creates it: two rows with one `api_name`. No effect seen, because audiences are referenced by sys_id. | yes |
| ch14 14.7 (U-0603) | "Whether an update set commit ... runs the rule" (unique URL path) | Skipped: UIBT-104 settled it (a commit does not run the rule). | - |
| ch14 14.9 (U-0610) | "Case B was not imported." | Case B imports like the other cases: 0 preview problems, the commit makes a local update set in the application, all rows get `sys_scope` = `sys_package` = the application sys_id, session application stays Global. | yes |
| ch14 14.16 table (U-0623) | "`api_name` on brokers: `global.<name>` expected" | Table API insert in case B: `global.UIBM T116 Auto`. An update set commit does not compute it (stays empty); the broker still runs when bound by sys_id. | yes |
| ch14 14.17 (U-0629) | "Whether `unique_name` always starts with the application `sys_id`." | No. A Table API insert in the case B application computes `global.<registry sys_id>.root.global.<name>` (scope string). A commit leaves an omitted `unique_name` empty. So the sys_id form in the Share file and the GitLab repository comes from another writer (UI Builder was not tested with a case B application selected). | partly |
| ch14 14.17 (U-0632), ch18 18.10 (U-1112) | "What happens when a case B row and a true Global row have the same `api_name`." / "Nobody tested a real collision." | See U-0583. First writer wins; the second row is refused or dropped. A page that names the dropped row's sys_id in `includes` still gets the first row under the shared key. | yes |
| ch18 18.10 (U-1113) | "The rename rule of 18.7.8 gives `now.<path>.*` ... Which name the runtime reads is not tested." | UI Builder reads `now.<path>.*` for case B (Roles "canvas_user"). Whether the runtime enforces it for a user without admin: needs a second user, not run. | partly |

## Records
Case B application: experience registry `33b6ec87bea0475f0188cd6d9f0db68e`, app config `9f4cd2f8ad7dcdf233463d774ff9b8fd`, ACL `032d87e10cfdfc98495f6502ba962b7b`, brokers `8c1e62538af53a430cf658618f49921d` (Lanes), `3e0e5f0bcfd2f6623856a6a13e73933f` (NoApi), `c87dedd283bc1710d6401665eeaad3fa` (Auto), includes `ab2845801c53ca844fade9d630f7c13f`, `44cde7e344d91a14189c9a82a2f74440`, `807da11683bc1710d6401665eeaad3ed`, audiences `86b95605f38e846ab17837e3ffd66305`, `087da11683bc1710d6401665eeaad3f4`, page property `c47de11683bc1710d6401665eeaad307`. Global: audience `8ec53138c9c6825cfd992d7af05167e4`, page property `d87dedd283bc1710d6401665eeaad376`, page `g` rows (ids in `rows.json`, key `rowsG`). Not created: Global broker `29cb5501d4ba027051c5e74aafda4398`, Global include `bd0a1ac0b9f994ac7873e3557c1facb5` (their `sys_update_xml` rows exist in the local set `cf0d6d92…`).
