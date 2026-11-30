# Prompt v1.2 rerun T6 (Tabs and a sub-page): results (2026-11-29)

dev435256, UI Builder 30.1.12, admin, about 19:18 to 19:36 Denver. Path A: `upload.do` (with `sysparm_target=sys_remote_update_set`), Preview, Commit. Path C: `npm install`, `npx now-sdk build -a pdi`, `npx now-sdk install -a pdi`. Q by `prompt/tools/verify_readback.py`. Details in `T6/A/result.md` and `T6/C/result.md`.

## Summary

| Run | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T6/A | PASS | PASS | PASS | PASS (note) | not run | n/a | **PASS** | Preview 0 problems, 14 rows, log all Info. Tabs switch; "Overview text"; "Active incidents: 166" = live 166. Data loads on the first Details click. |
| T6/C | PASS | PASS | PASS | PASS (note) | not run | n/a | **PASS** | Build/install clean, 16 rows, read-back clean (1 expected note). Same runtime result: 166 = 166, load on the first Details click. |

**True count?** Both pages show `results.length` of "Look up multiple records" with `limit` 1000. 166 is above 10 and above the default page size (100), and it equals the live count, so it is a true count up to 1000 active incidents. Above 1000 it would be cut (both answers say so).

**Load only on the Details click?** Yes, on both. Before the click there is no data call (`/api/now/v1/batch`) and no Details heading in the DOM. About 20 ms after the click one `/api/now/v1/batch` call (about 26.5 KB) runs, and the number appears. A second click on Details does not load again.

B note: the tab page editor URL works as written. The answers' **sub-page** editor URL lands on the experience overview. The sub-page editor needs the suffix `/params/is-headless-viewport/true/parent-screen-id/<parent screen sys_id>/parent-element-id/viewport_1`. With it, the sub-page opens with no repair prompt. Path C shows the banner "Different application scope. The page is in UIBM V6 Fluent." with "Edit in original scope".

## Compared with v1.0 and v1.1

| Run | v1.0 | v1.1 | v1.2 | Verdict |
|---|---|---|---|---|
| T6/A | FAIL (R): no `version` in Container `overrides.layout` | PASS | PASS | Same as v1.1 (better than v1.0). No regression. |
| T6/C | FAIL (R): same cause | PASS | PASS | Same as v1.1 (better than v1.0). No regression. |

Small gains over v1.1: the tab-page editor URLs now use the route sys_id (v1.1 used the route name), and the answers no longer claim the count is "already loaded" before the tab opens.

## Prompt problems found

| # | Problem | Prompt section | Runs |
|---|---|---|---|
| T6v2-1 | Sub-page editor URL: a route with `parent_macroponent` opens only with `/params/is-headless-viewport/true/parent-screen-id/<parent sys_ux_screen>/parent-element-id/<viewport element id>` after `<registry>/<route>/<screen>`. Without it UI Builder opens the experience overview. | EXP-015!, 14.3 / 14.4 editor rows, P63 / OVL-001! | T6/A, T6/C |
| T6v2-2 | Small: the "Look up multiple records" call goes through `/api/now/v1/batch`, not `graphql`. A network check should watch for that path. | P28/P30, CMP-018 | T6/A, T6/C |

## New platform facts (proved here)
- UI Builder 30.1.12: the editor URL of a sub-page in a headless viewport is `/now/builder/ui/edit/experience/<registry>/<sub-page route>/<sub-page screen>/params/is-headless-viewport/true/parent-screen-id/<parent screen>/parent-element-id/<viewport element id>`. Without the `/params/...` part it redirects to `/now/builder/ui/experience/<registry>`. The sub-page overview is `/now/builder/ui/experience/<registry>/params/parent-screen-id/<parent screen>/parent-element-id/<viewport id>`. Shown on both runs (Global and scoped).
- "Look up multiple records" (EAGER) in a sub-page fetches with `/api/now/v1/batch` when the sub-page mounts; the tab page's `graphql` calls at load carry no incident data. The sub-page's page bundle (`/uxpf/en/<macroponent>.jsdbx`) is fetched at page load, before the tab is opened.
- A second selection of the same tab does not re-run the look-up.

## Records left on the instance
T6/A: the 14 rows, retrieved set `45886ef46bf8a75c35bf5e31e4394c4a`, local set `9ff853ae83301b10d6401665eeaad335`.
T6/C: app `8817bef54847596e72b2b02f66038495` (16 rows), rollback context `897817aa83301b10d6401665eeaad3d5`.
No incident was written. The session's current application and update set were not changed.
