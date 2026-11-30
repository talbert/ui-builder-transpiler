# Prompt v1.2 full rerun, test T10 (Access): results (2026-11-29)

dev435256, UI Builder 30.1.12, admin, about 19:28 to 19:36 Denver. Admin checks only (no impersonation; the N step runs later). Path A: upload, preview, commit in Chrome. Path C: `npm install`, `now-sdk build -a pdi`, `now-sdk install -a pdi`. Q by `prompt/tools/verify_readback.py`. Details in `T10/A/result.md` and `T10/C/result.md`.

## Summary

| Run | I | Q | R (admin) | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T10/A | PASS | PASS | PASS | PASS | not run | later | **PASS** (admin checks) | 15 rows, preview 0 problems, log all Info, read-back clean; `/now/uibm-v10/home` shows "Agent view"; both variants open in the editor, audience "UIBM V10 Agents" on the Agent variant. |
| T10/C | PASS | PASS | PASS | PASS | not run (banner noted) | later | **PASS** (admin checks) | Build and install clean, 17 rows, own role `x_906694_uibm_v10.uibm_v10_viewer` stored and bound to the ACL; read-back clean (1 V02 note, expected); `/x/906694/uibm-v10/home` shows "Agent view". |

## For the N step
| Path | Role | Page URL | Viewer-only user | Viewer + itil user | itil-only user |
|---|---|---|---|---|---|
| A | `uibm_v10a_viewer` (`6369678d78a34a7aae1310c5a23e0bd7`) | `/now/uibm-v10/home` | "Viewer view" | "Agent view" | Access Denied |
| C | `x_906694_uibm_v10.uibm_v10_viewer` (`df8591041d974303a44b5d734d3241f6`) | `/x/906694/uibm-v10/home` | "Viewer view" | "Agent view" | Access Denied |
Admin sees "Agent view" on both (seen). A user with only the path A role should be refused on the path C page, and the other way round.

## Compared with v1.0 and v1.1
v1.1 did not rerun T10, so the last result before this one is v1.0.
| Run | v1.0 | v1.1 | v1.2 | Change |
|---|---|---|---|---|
| T10/A | PASS (admin checks; N passed later) | not rerun | PASS (admin checks) | same |
| T10/C | PARTIAL (role row dropped: same role name as path A) | not rerun | PASS (admin checks) | better (the test plan now gives path C its own role; the row is stored and the ACL binds to it) |
No regression.

## Hand fixes
None in either run.

## Prompt problems found
| # | Problem | Section | Run |
|---|---|---|---|
| T10-1 | The path C pre-flight does not check that the audience name is free (ID-029); the path A answer does. Both answers used "UIBM V10 Agents", so after A then C two audience rows share one name (in Global and in the app). No harm seen. | 15.3, ID-029 | T10/C |
| T10-2 | ACC-014 (and Section 10.2): UI Builder can show the role of **another** experience for an `x_` experience: the role of the Global route ACL `now.<same path>.*`. Add this case. | 10.2, ACC-014! | T10/C |
| T10-3 | The Fluent editor banner was not the same on two opens in one session: "Private application scope ... can't be edited" on the first variant, then "Different application scope ... Edit in original scope" on the second. The v1.2 fact 2 ("no Edit in original scope link") is not always true. | 14.4 checks, CHK-014 | T10/C |

## New platform facts (proved here)
1. **UI Builder's experience "Roles" field reads the route ACL by path, not by scope.** The Fluent experience `/x/906694/uibm-v10` (its own ACL `x.906694.uibm-v10.*` bound to `x_906694_uibm_v10.uibm_v10_viewer`) showed "Roles: uibm_v10a_viewer", the role of the Global ACL `now.uibm-v10.*`. With two different role names this is now clear (v1.0 could only guess it). Run time still used each path's own page and ACL.
2. Two `sys_ux_applicability` rows with the same `name` in two scopes (Global and an `x_` app) both import and stay active; their `api_name` values differ by the scope prefix (`global.` and `x_906694_uibm_v10.`). This does not settle ID-029's open case (two rows with one stored `api_name`).

## Records left on the instance
T10/A: the 15 rows, retrieved set `76ecf58363ccfc900653b9d6e90edb3e`, local set `057a532a83701b10d6401665eeaad3d5`. T10/C: app "UIBM V10 Fluent" `f49e32618f2b1d90288fa8ab1845fe7b` (17 rows), rollback context `ca0b9fea83701b10d6401665eeaad306`. No incident was read or changed. No user was made. Session scope (Global) and update set (Default) not changed. The tester's Chrome tab was closed.
