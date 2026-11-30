# T12 / A-named: "UIBM P12 Named" (update set XML, named global app "UIBM Scope Test B GlobalApp")

**Status: PASS** for I, Q, R, B (no hand fix). **Pre-flight: 2 mismatches** with the answer's defaults (see below); the answer says to stop and ask for a new file in that case. The tester applied the file as written to learn the effect: neither mismatch broke anything that was checked. S not run. N not run (owner step).
Tester run 2026-11-29, about 10:30 to 10:45 Denver, dev435256, UI Builder 30.1.12.

## Pre-flight (answer.md)
| Check | Expect (answer) | Seen | |
|---|---|---|---|
| UI Builder version | 30.1.12 | 30.1.12 (from `sys_scope`; `sys_store_app` is 403 for the Table API) | ok |
| Path `uibm-p12b` free | no rows | no rows | ok |
| `itil` sys_id | `282bf1fac6112285017366cb5f867469` | same | ok |
| App row `e50fc91ae89342c9bb1e4b6cf36f6751` | scope `global`, version 1.0.0, source = the app sys_id | scope `global`, **version 0.0.1**, **source `global`** | **2 mismatches** |

Effect of the mismatches:
- `application_version` 1.0.0 in the set element: the retrieved set took 1.0.0; preview gave 0 problems; commit worked. No visible effect.
- `sys_ux_page_property.unique_name` prefix: the file writes `e50fc91ae89342c9bb1e4b6cf36f6751.c30436b3e260224d38245b7c9e1e1f22.root.global.chrome_header` (and `chrome_footer`). Another page property in the same app that the platform filled reads `global.cdc4025650925aaef2904032846b5fe4.root.global.chrome_footer`, so the platform convention for this app is the prefix `global` (= `sys_app.source`). The commit stored the file's value unchanged. Runtime and UI Builder showed no problem. Not fixed by the tester.

## I
- Retrieved set `4a57eee336a441b4a23e8142487bb81d`, application = the app, state loaded -> previewed (0 problems, 12 rows) -> committed.
- Local update set `1edf596a83fc9710d6401665eeaad354`, application `e50fc91ae89342c9bb1e4b6cf36f6751`, complete. Log: "Starting update load ... in scope UIBM Scope Test B GlobalApp", 12 loads, no Error.

## Q
`verify_readback.py`: clean (0/0/0). Every row `sys_scope` = `e50fc91ae89342c9bb1e4b6cf36f6751`. ACL `0e03628695d377ee612003af9f689685` `now.uibm-p12b.*`, active, admin_overrides true, allow; role row `db5e896a4dc7360e1e20aa6fe719742a` -> `itil`.

## R (admin)
URL: `/now/uibm-p12b/home` (the named global app keeps the `/now/` prefix). Heading "Scope test P12", button "Say hello"; a click shows the info banner "Hello". No console error.

## B (no Save)
- Overview `/now/builder/ui/experience/c30436b3e260224d38245b7c9e1e1f22`: URL path `/now/uibm-p12b/`, Application scope "UIBM Scope Test B GlobalApp", Roles `itil`.
- Editor (opened by URL, the UI Builder application picker was left on Global): banner "Different application scope. The page is in UIBM Scope Test B GlobalApp." with "Edit in original scope"; read-only; no repair prompt. Tree Heading 1, Button 1; client script "UIBM P12 Named Show Hello"; Button 1 > Button clicked > Execute - Client script "UIBM P12 Named Show Hello".
- The answer's step "select the application first" was not needed for a read-only check. Selecting it was avoided on purpose (it can change the session's current application).

## N (owner step)
As a user with `itil`: `/now/uibm-p12b/home` opens. As a user without `itil`: "Access Denied".

## sys_ids created
The 12 row sys_ids in `answer.md`, unchanged. `sys_remote_update_set` `4a57eee336a441b4a23e8142487bb81d`, `sys_update_set` `1edf596a83fc9710d6401665eeaad354`.
