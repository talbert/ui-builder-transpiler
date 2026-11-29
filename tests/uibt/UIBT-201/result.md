# UIBT-201: update set commit, the rules and defaults that were still open

**Status: PASS for four questions, PARTLY for the raw role name.** Letters I, Q, R, B (one page), N. S, F not run. dev435256, UI Builder 30.1.12, user `admin`, 2026-11-28 about 19:19 to 19:30 Denver. Batch X2-backlog6.

## Method
`gen_t201.py` (this folder; it reuses `../_J-backlog1/jlib.py`) writes one update set file per question. Each file is the set C page ("UIBM Gen C" under new sys_ids and a new path) with one change. Import as in `../UIBT-23-XML/result.md`: upload at `/upload.do`, **Preview Update Set**, **Commit Update Set**. `ids.json` holds every sys_id, `rows-<x>.json` the source rows, `out/` the files.

| File | The one change | Preview | Commit (local update set) |
|---|---|---|---|
| `out/uibm-t201a.xml` (13 rows) | a SECOND `sys_ux_page_registry` row `e3540d5d0690183345010b6f22f06c76` (path `uibm-t201a2`) with the same `admin_panel` `cc8723bac227e643ebd9ccb0a869bd34` as the first row | previewed, 0 problems | committed (`579e8a1683345710d6401665eeaad3ee`) |
| `out/uibm-t201b.xml` (12) | `sys_ux_page_registry.path` = `uibm-t201b/x/y` (3 parts) | previewed, 0 problems | committed (`d6ce465683345710d6401665eeaad31c`) |
| `out/uibm-t201c.xml` (14) | two `sys_ux_applicability` rows with role NAMES in `roles`: `itil`, and `uibm_no_such_role,itil`; `role_names` empty; `<api_name/>` empty | previewed, 0 problems | committed (`5dee8e5683345710d6401665eeaad35f`) |
| `out/uibm-t201d1.xml` (12) | the page macroponent `33361a29aef7423e8ead4670dbcec437` with `<sys_policy>read</sys_policy>` | previewed, 0 problems | committed (`851f4e9683345710d6401665eeaad37c`) |
| `out/uibm-t201d2.xml` (1) | the same macroponent row again with `<sys_policy/>` (empty) and a new `description`; `update_guid_history` names the guid of d1 (`../UIBT-00e/add_history.py`) | previewed, 0 problems, `commit` / `update` | committed (`6ce09a1a83745710d6401665eeaad3e0`) |

## What was seen
**a. "Disallow >1 page registries per UX App" does not run on a commit.** Both registry rows are stored, both active, both with `admin_panel` `cc8723ba…`. Runtime: `/now/uibm-t201a/home` has the title "UIBM T201A Home | UIBM T201A"; `/now/uibm-t201a2/home` has the title "UIBM T201A Home | UIBM T201A second registry". So both paths open the same app config, each with its own title.

**b. "Check base url path depth" does not run on a commit.** The row is stored with `path` = `uibm-t201b/x/y`, active. But the experience cannot be opened: `/now/uibm-t201b/x/y/home` and `/now/uibm-t201b/home` both show the platform page "Page not found / The page you are looking for could not be found." So the rule protects from a dead path, and a generator must keep `path` at 2 parts or fewer itself.

**c. A raw role name in `sys_ux_applicability.roles` is stored as written.** After the commit: `roles` = `itil` and `roles` = `uibm_no_such_role,itil` (not turned into sys_ids; the display value is the same text). `role_names` stays empty. `api_name` was returned as `global.UIBM T201C Audience raw itil` (calculated field, see batch W-fluent3). `sys_mod_count` 0. Whether the runtime matches such an audience for a user was NOT tested: `admin` passes every audience (test UIBT-115), and the brief forbids impersonation. The audience rows are not linked to a screen.

**d. `sys_policy` = `read` and how (not) to remove it.**
- After d1: `sys_ux_macroponent.sys_policy` = `read`. Table API `PATCH` of `description`: HTTP 403 `{"error":{"message":"Operation Failed","detail":"ACL Exception Update Failed due to security constraints"},"status":"failure"}`.
- Runtime: `/now/uibm-t201d/home` renders ("Clicks: 0", button "Count").
- **UI Builder** (`/now/builder/ui/edit/experience/5b2a15d3…/79d68065…/a932e1b3…`): the page opens in the editor like a normal page. Content tree Body > Heading 1, Button 1; data resource "Look Up Records 1"; client script "UIBM T201D Count click". **No banner "Read-only. The page definition has a protection policy." was shown**, and no text with "read-only" or "protection" is in the page. Save is grey (no change was made). A change plus Save was not tried, so what the Save does on such a row is still open.
- After d2 (same row, empty `sys_policy`): the commit ran as an update (`description` changed to the d2 text, `sys_update_version` has a second row, state `current`), but **`sys_policy` is still `read`**. The Table API `PATCH` still gets HTTP 403 with the same text. So a second commit with an empty `sys_policy` does not remove the value.

## Open points settled
| Item | Statement in the monograph | What the test showed | Settled |
|---|---|---|---|
| V-0093 (ch03 3.4 "Notes on each field"), V-0956 (ch18 18.6.1), V-0131 (ch03 3.21 q. 27), V-1036 second half (ch18 18.12 q. 87) | "An update set commit was not tested for these rules." ("Disallow >1 page registries per UX App", "Check base url path depth") | Neither rule runs on a commit. A second registry for one app config is stored and both paths work. A path with 3 parts is stored and gives "Page not found". | yes |
| V-0620 (ch16 16.3.6), V-0953 (ch18 18.3.4), V-0971 (ch18 18.8), V-1002 (ch18 18.12) | "The other business rules … were not tested for a commit." | Two more rules tested, both do not act. Six of six rules tested do not act on a commit. | partly (six rules, not all) |
| V-0109 (ch03 `sys_ux_applicability`), V-0514 (ch13 13.6; ch15 15.6.6) | "A raw role name in `roles` … was not tested." | A commit stores the name as written, with no change to a sys_id and no preview problem, also for a name that no role has. The match at runtime for a non-admin user is not tested. | partly |
| V-0648 (ch16 16.8.3), V-0760 (ch16 16.21 q. 43) | "It did not open the row … in UI Builder, so the banner on a custom row was not seen." | A custom Global page whose macroponent has `sys_policy` = `read` opens in the editor with NO read-only banner. (A Save was not pressed.) | yes for the banner; Save open |
| V-1042 (ch18 18.12 q. 94), V-1036 "how to remove the value" | "A second commit with an empty `sys_policy` was not tried." | Tried: the second commit updates the other fields and leaves `sys_policy` = `read`. The row stays read-only for the Table API. No way to remove the value is known. | yes (answer: it does not work) |

## Deviations and new facts
| Where | Chapter text | What was seen |
|---|---|---|
| ch16 16.8.3 | UI Builder shows the banner "Read-only. The page definition has a protection policy." on a shipped `read` page | A custom Global row with `sys_policy` = `read` shows no banner. So the banner is not driven by `sys_policy` alone (the shipped row is also in another scope). |
| ch03 3.4 | one app config, one registry | With an update set two registries can share one app config, and both URLs render the same pages. |

## Records created
All in `ids.json`: four experiences (a to d, 10 rows each, plus the ACL pairs), the second registry `e3540d5d0690183345010b6f22f06c76`, audiences `d14f08994bb9ccc7e8919ea6c61c07a8` and `089c5036a630f9bfff9130be37db5f53`, 5 retrieved update sets (`e3899a50…`, `147140da…`, `24d8f374…`, `689a2895…`, `7ca33041…`) and their local sets. Left in an odd state on purpose: experience b is not reachable; macroponent `33361a29aef7423e8ead4670dbcec437` is read-only by policy. No record without the prefix "UIBM" was changed.
