# UIBT-F3: "No roles found" right after Create > Experience in Global

**Status: PASS. Reproduced and explained.** Letters B, Q. dev435256, UI Builder 30.1.12, user `admin`, 2026-11-28 about 17:20 to 18:00 Denver (2026-11-29 00:20 to 01:00 UTC). Batch S-web-tests.

Two experiences were made with UI Builder > Create > Experience (Global, App shell "Workspace App Shell", Landing path `home`, Roles left at the default `canvas_user`). The second one is an extra record, made to repeat the case with a fast click.

| | "UIBM S-F3" (`uibm-s-f3`) | "UIBM S-F3b" (`uibm-s-f3b`) |
|---|---|---|
| `sys_ux_app_config` / `sys_ux_page_registry` created (UTC) | 00:35:26 (`18b639d2…` / `d0b639d283305710d6401665eeaad30b`) | 00:36:48 (registry `cc07315683305710d6401665eeaad324`) |
| `sys_security_acl` + `sys_security_acl_role` created | **00:35:37, 11 seconds later** (`f2b6b9d2…` / `feb6b9d2…`) | **00:36:56, 8 seconds later** (`ca07b156…` / `0e07b156…`) |
| "Open experience" clicked | about 16 seconds after Create | **0.26 seconds** after the button showed |
| Roles field at once | `canvas_user` | **"No roles found"**, and it stayed so for the 25 seconds the page was watched |
| Roles after a reload | `canvas_user` | `canvas_user` (35 seconds after the create) |
| Roles after about 17 minutes | | `canvas_user` |

The ACL the builder made (both cases): name `now.<path>.*`, type `ux_route`, operation `read`, `active` true, `admin_overrides` true, `decision_type` `allow`, scope Global, one role row `canvas_user`. All rows went to the update set "Default" of Global (`sys_update_xml` times 00:35:26, 00:35:27, 00:35:37, 00:35:37). The page property rows came at 00:35:41, with the first open of the experience.

## Explanation
The builder writes the app config and the registry row first and shows "Your experience has been created" with the button "Open experience". It writes the route ACL and its role row 8 to 11 seconds later, in a later request. The experience page reads the roles once when it opens. If it opens before the ACL exists, it finds no ACL named `now.<path>.*`, shows "No roles found", and does not ask again. A reload reads the ACL and shows the role. The dialog text "Your initial access controls have been created for you" shows before the ACL row exists.

| Statement in the monograph | What the test showed | Settled |
|---|---|---|
| ch15 15.3.3: "Right after Create, the experience overview showed 'Roles: No roles found'. The ACL role row existed at that time. For this Global experience the cause is not known." | The cause is timing: the ACL pair is written 8 to 11 seconds after the registry row, and the Roles field is read once. With a slow click the role shows at once. The sentence "The ACL role row existed at that time" was probably read a little later than the page. | yes |
| ch15 15.3.3: order of the four writes | Confirmed, with the gap between row 2 and row 3. | yes |

Later use of "UIBM S-F3": the page "UIBM TW11 Record" (test UIBW-11) and one `m2m_app_config_theme` row (test UIBT-F1). Read-back: `acl-rows.json`, `registry-rows.json`.
