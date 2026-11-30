# Prompt v1.1 reruns T7 and T8: results (2026-11-29)

dev435256, UI Builder 30.1.12, admin. Order: T8/C (install), then T7/A, then T8/A, about 15:03 to 15:20 Denver. Path A: upload (`upload.do` with `sysparm_target=sys_remote_update_set`), Preview, Commit. Path C: `npm install`, `now-sdk build -a pdi`, `now-sdk install -a pdi`. Q by the answers' own queries and `prompt/tools/verify_readback.py --alias pdi`. Details in each `T<n>/<path>/result.md`.

## Summary

| Run | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T8/C | PASS | PASS (note) | PASS | PASS (note) | not run | PASS | **PASS** | Button "UIBM Q8 Ping" shows only for "UIBM Q8" incidents and only in this workspace; click shows "Ping". Empty own list menu works. Checker flags the `Acl()` role row (false positive). |
| T7/A | PASS | PASS | PASS | PASS (note) | not run | n/a | **PASS** | Finishing steps ran as written (v1.0 needed a hand fix here); list "UIBM Q7 Active incidents" shows active incidents; Number link opens the record page. |
| T8/A | PASS | PASS | PASS | PASS (note) | not run | PASS | **PASS** | Same button behaviour as T8/C on path A; workspace with no `listConfigId` works ("No lists available" on `/list`). Pre-flight 3 and 4 found T8/C rows (no real clash). |

B note (all three): the answers' editor URL uses the route **name** (`…/<registry>/record/<screen>`). On 30.1.12 it redirects to the experience overview. With the route **sys_id** (`…/<registry>/<route sys_id>/<screen>`) each record page opened in about 30 s with no repair prompt, 2 warnings, Save disabled.
S was not run: no natural editor change.

## Source record page (T7/A and T8/A)
Both answers ask for an "Export > XML" of a customer-owned workspace record page. I used the `Workspace()` record page of T8/C, "Record Default" `aebcb65f89e044a3a93d0763d1f87e85` (app "UIBM Q8 Fluent", no client scripts, no relays). The browser export (`sys_ux_macroponent_list.do?UNL&…`, 71,381 characters) could not be saved by the browser tool without a download; I wrote the same `<unload>` file from a `now-sdk query` read and checked all 45 fields against the browser export by SHA-256: equal. No donor install was needed.

## Hand fixes
None in any run.

## Prompt problems found

| # | Problem | Prompt section | Runs |
|---|---|---|---|
| U-1 | **Editor URL needs the route sys_id.** Section 14.3 and EXP-015 write `/now/builder/ui/edit/experience/<registry>/<route>/<screen>`; all three answers filled `<route>` with the route name `record`, which redirects to the overview. Write `<route sys_id>` (the `sys_ux_app_route` row) and print one example. (Read after the results: the T7/A generator named this doubt in `gen-notes.md` item 10 and chose the route type. Both answers for T8 left out list menus in two different ways, as their gen-notes say; both ways worked.) | 14.3 (Editor row), EXP-015, CHECKS_AFTER_APPLY template | T7/A, T8/A, T8/C |
| U-2 | **Path pre-flight ignores the URL root**, and the name pre-flight ignores the scope. After the path C run, the path A answer's checks `path=uibm-q8` and `sys_ux_action_config nameSTARTSWITH UIBM Q8` find rows, although nothing clashes. (Same as v1.0 T-3, still open.) | 14.x pre-flight, ID-006 | T8/A |
| U-3 | `verify_readback.py` reports `sys_security_acl_role.sys_user_role` as CHANGED on path C: the build writes a placeholder id with `name="itil"`, the install binds by name (FLU-042). The tool should skip or name-check such a field. | tools (`verify_readback.py`), FLU-042 | T8/C |
| U-4 | Small: "Export > XML" is a 70 KB download; the answers could name the equal `now-sdk query` read as a second way. | 4.5, WSP-032 | T7/A, T8/A |

## New platform facts (seen on dev435256, 30.1.12)
- A workspace with **no** `listConfigId` page property: `/list` opens, the list menu says "No lists available. You can request list access from your admin.", the main area keeps a "Loading" spinner; nothing else breaks. (T8/A)
- An own **empty** `UxListMenuConfig()` (no categories): the "Lists" tab is empty, "My Lists" still shows the user's personal lists. (T8/C)
- `client_script` declarative action with `experience_restricted` true works on both paths (Fluent and update set). Two workspaces with action configs of the same name, each with an `incident` layout of the same name, keep their buttons apart. (T8/A, T8/C)
- The same `path` in Global (`/now/uibm-q8`) and in an `x_` app (`/x/906694/uibm-q8`) works side by side, each with its own record page and button. (T8)
- The editor route `…/<registry>/<route name>/<screen>` redirects to the overview; `…/<registry>/<route sys_id>/<screen>` opens the page. (all)
- The experience overview shows "Roles: itil" for a Global `now.<path>.*` ACL, but "No roles found" for an `x.<code>.<path>.*` ACL of an `x_` app, although that ACL works at run time. (T8/C)
- `upload.do` without `sysparm_target=sys_remote_update_set` says "File uploaded" but makes no retrieved set. (T7/A, tester note)

## Records left on the instance
App "UIBM Q8 Fluent" (`3a55433c426fdc0d39e6501e4411b826`); Global sets "UIBM Q7 Workspace" (retrieved `7e525050795d4f72ae1cb4fa388a93d0`, local `596f9e668378d710d6401665eeaad37d`, 30 rows) and "UIBM Q8 Workspace" (retrieved `bf9e5575ebe67fb9d8a0f76195fc6539`, local `0fa0a6ea8378d710d6401665eeaad30c`, 32 rows); incidents INC0010108 "UIBM Q8 test C", INC0010109 "UIBM Q8 test A", INC0010110 "Other Q8 test", INC0010114 "UIBM Q7 test A". No record without the "UIBM"/"Other Q8" prefix was changed. I did not change the session's application or update set (the header showed Global / Default [Global] throughout). My Chrome tab was closed.
