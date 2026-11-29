# UIBT-09: route ACL with a custom role, and access by non-admin users

**Status: PASS.** Letters I, Q, R (as five users) ran. B, S, F not run. This file also holds task 2 of batch F-access ("access by a non-admin user").
Run on 2026-11-28 about 02:20 to 03:00 Denver time on dev435256 (UI Builder 30.1.12), batch F-access. Impersonation: `POST /api/now/ui/impersonate/<sys_id>` from the test tab; every run ended with `POST /api/now/ui/impersonate/<admin sys_id>` and a check that `gs.getUserID()` is `admin` again (it was, each time).

## What was imported (I)
`gen_t09.py` (this folder; reuses `tests/import/gen.py` and the row source of UIBT-23-XML) wrote `out/uibm-t09.xml`: 13 rows, 42 988 bytes.
- The 10 rows of "UIBM Gen C" under new sys_ids as "UIBM T09", path `uibm-t09`.
- `sys_user_role` `uibm_t09_role` (`cbb0bf6939006c2eec38fc99d4f75d39`). `sys_update_xml.type` = "Role". A role imports by update set with no problem.
- `sys_security_acl` `now.uibm-t09.*` (`07f5063af1091340845ed3d65b278edf`, type `ux_route`, operation `read`) and `sys_security_acl_role` (`4f4e1f0d1e6b6b5061f5cd1a9949369f`) to the new role.
Upload at `/upload.do`, Preview ("Succeeded", 0 problems, 0 collisions, total 13), Commit ("Update set committed"). No elevated role.
Retrieved set `5fd00271756464838412123531f95b47`, local set `c2d5a2c283b0d310d6401665eeaad325`.

## Q
ACL, ACL role and role exist as written. The instance set `sys_user_role.suffix` as sent. All sys_ids: `out/uibm-t09.manifest.json`.

## R: what each user sees
HTTP: for EVERY user and page below, `GET /now/<path>/home` answers 200 with the page shell (the HTML even holds the sys_id of the page macroponent), and the API calls `POST /api/now/uxf/databroker/exec/macroponent`, `/api/now/graphql` and `/api/now/uxf/databroker/exec` answer 200. A refusal is not an HTTP error. It shows as the browser title "Access Denied | <experience> | ServiceNow" and the text "Security constraints prevent access to requested page" in the content area. The Polaris header still renders.

| User | `/now/uibm-t09/home` (ACL: `uibm_t09_role`) | `/now/uibm-gen-c/home` (no own ACL) | `/now/uibm-t23x/home` (ACL: `canvas_user`) |
|---|---|---|---|
| `admin` | page ("Clicks: 0", "Count") | page | page |
| `uibm.t09.with` (only `uibm_t09_role`) | **page**: title "UIBM T09 Home | UIBM T09 | ServiceNow", "Clicks: 0", "Count" | **Access Denied** | not opened in the browser |
| `uibm.t09.without` (no role) | **Access Denied** | not opened | not opened |
| `uibm.t02.none` (no role) | not opened | **Access Denied** | **Access Denied** |
| `uibm.t02.canvas` (only `canvas_user`) | **Access Denied** | **page** | **page** |
| `uibm.roletest` | not opened | **page** | **page** |

## What this proves
1. A route ACL with a custom role works when it comes in by update set. Only users with that role (and admin) get the page.
2. No base role is needed to reach a Next Experience page on this instance. A user whose only role is `uibm_t09_role` gets the Polaris shell and the page. A user with no role at all also gets the shell (with the first-run tour), then "Access Denied" in the content.
3. A page with NO own route ACL is not open to everyone. The instance has two `ux_route` ACLs with the name `*` (operation `read`): `f3d39740771300105dccab6f58106184` (scope sn-canvas-core, role `canvas_user`) and `0875c850c7d71010d447c17cf4c2601a` (scope App Engine Studio, roles `delegated_developer`, `sn_app_eng_studio.admin`, `sn_app_eng_studio.user`). So a page with no ACL of its own needs `canvas_user` (or one of the three other roles). This is why "UIBM Gen C" opens for `uibm.t02.canvas` and not for a user with no role or with only another role.
4. The specific ACL `now.<path>.*` wins over `*`: `uibm.t02.canvas` has `canvas_user` and still gets "Access Denied" on `uibm-t09`.

## Deviations from the chapter
| Where | Chapter text | What was seen |
|---|---|---|
| 18.13.6 row UIBT-09; 18.13 "not started" list | NOT STARTED | PASS |
| 18.6.3 deviation a; UIBT-23-XML result | "Access by a non-admin user is still untested." | Tested, see table. |
| 18.6.1 set A (route ACL pair) | (check the wording) | A page without the pair is NOT open to all: the `*` ACL asks for `canvas_user`. A page with the pair needs exactly the role(s) on the pair; `canvas_user` is then not enough. |

## Records created
Rows of the update set: see manifest. Users and roles (Table API):
| User | sys_id | Roles given (not inherited) |
|---|---|---|
| `uibm.t09.with` | `fcf5a6c283b0d310d6401665eeaad3b6` | `uibm_t09_role` |
| `uibm.t09.without` | `09f5a6c283b0d310d6401665eeaad3f2` | none |
| `uibm.t02.none` | `41f5a6c283b0d310d6401665eeaad3f6` | none |
| `uibm.t02.canvas` | `89f5a6c283b0d310d6401665eeaad3f9` | `canvas_user` |
| `uibm.t07.with` | `45f5e6c283b0d310d6401665eeaad316` | `uibm_t07_role`, `canvas_user` |
| `uibm.t07.without` | `8df5e6c283b0d310d6401665eeaad319` | `canvas_user` |
| `uibm.t27.with` | `c5f5e6c283b0d310d6401665eeaad31d` | `uibm_t27_role`, `canvas_user` |
| `uibm.roletest` (existing, not changed) | `ffbd17fd83f45310d6401665eeaad3a2` | builder roles; has `canvas_user`, `ui_builder_admin`, `delegated_developer`, `sn_app_eng_studio.user` |
No password was set on any user. A user with at least one role also gets the inherited role `snc_required_script_writer_permission`.

`sys_user_role`: `uibm_t09_role` `cbb0bf6939006c2eec38fc99d4f75d39` (update set), `uibm_t07_role` `b4f5a6c283b0d310d6401665eeaad32e`, `uibm_t27_role` `f0f5a6c283b0d310d6401665eeaad361` (Table API).
