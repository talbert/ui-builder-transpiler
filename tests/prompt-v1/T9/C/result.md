# T9 path C (Fluent), result

Tester run 2026-11-29, about 10:36 to 11:05 Denver. dev435256, UI Builder 30.1.12, now-sdk 4.14.3, alias `pdi`.

| Letter | Status | Note |
|---|---|---|
| I | PASS | Build clean (no ERROR, no `author_elective_update`), install "Installation completed", no "Duplicate entry" in `syslog`. No hand fix. |
| Q | PASS (tool false alarm) | `verify_readback.py`: 1 ERROR V01 "MISSING" for `sys_security_acl_role` `0ad1e17b…`. The answer said this row would be a note (V02) because `Acl()` makes its own role row. It did: `9fc94641749f4af487949821f31f44de` (ACL `617493b9…`, role `itil`). All other rows equal. `parent_app` empty, `root_macroponent` `1e3d29d9…`, path `uibm-p9`. ACL active, admin_overrides, allow. |
| R | **FAIL** (partial) | Heading "Themed page" and the button show; the button is teal `rgb(0, 121, 107)` (primary works, `--now-color--primary-1` = `0, 121, 107` on the page). The header background stays white `rgb(255, 255, 255)`: the theme key `--now-unified-nav_header--background-color` is set on the page but the portal header does not read it. The shell is unchanged (below). |
| B | PASS (read-only) | Editor opens, no repair prompt, scope banner "The page is in UIBM P9 Fluent"; tree Heading 1, Button 1; teal button in the canvas; 1 error "Buttons need at least one event to work" (builder linter; the request asked for a button with no action). |
| S | not run | Needs a change of the current application. |
| N | PASS | Platform shell theme unchanged (checks below). |

## User steps required by the answer
`npm install` only. Pre-flight reads: 30.1.12; no `uibm-p9` registry before; company code 906694; macroponent `1e3d29d9…` "Portal App Shell" exists.

## Hand fixes needed
None for I. R fails on the header colour; to learn more, the right key was found on T9/A (see T9/A result): the portal header reads `--now-canvas-header-container--background-color` (CSS of `sn-canvas-header`: `.sn-canvas-header-container { background-color: RGB(var(--now-canvas-header-container--background-color, var(--now-color_background--primary, var(--now-color--neutral-0,255,255,255)))) }`). Not applied to this run's theme row.

## Shell checks (Coral / Unified Navigation)
| When | `m2m_app_theme` rows | `/now/nav/ui/home` after reload: `--now-color--primary-1` / `--now-unified-nav_header--background-color` |
|---|---|---|
| Before any T9 install | `070175b4…` (order 0), `a5b075b4…` (order 1), both for `c86a62e2…` | `0,128,163` / `3,45,66` |
| After T9/C install | same 2 rows | `0,128,163` / `3,45,66` |
| After T9/A commit and its header fix | same 2 rows | `0,128,163` / `3,45,66`; `/now/uibm-p7/home` the same |
No `m2m_app_theme` row was added, so nothing had to be removed.

## Same path in two scopes
Global `/now/uibm-p9/` (T9/A) and `/x/906694/uibm-p9/` (this run) both work; no clash.

## sys_ids created
| What | sys_id |
|---|---|
| sys_app "UIBM P9 Fluent" | `f6dfdc0828ae4b0ee30025f817dfe85d` |
| rows of `records.json` (ids as written) | registry `f0380e7c243d46818287eb05e41f819b`, app config `d4aa4f13…`, page `48911a8f…`, screen `55a53f82…`, route `08d2236c…`, theme `ce0cd6c5274a4447892974bea9c1bfbe`, m2m_app_config_theme `086a0ede…`, ACL `617493b9b23c429f9cb84ac9a1380f2d` |
| ACL role row made by `Acl()` | `9fc94641749f4af487949821f31f44de` |
| install rollback context | `34e025ae83fc9710d6401665eeaad33c` |
