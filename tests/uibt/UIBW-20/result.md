# UIBW-20: `GlideAjax` on a scoped script include, with and without the scope prefix

**Status: PASS for a client script in the same scope. One part open.** Letters Q, R. dev435256, UI Builder 30.1.12, user `admin`, 2026-11-28 about 17:20 to 18:00 Denver (2026-11-29 00:20 to 01:00 UTC). Batch S-web-tests.

Written with the Table API and `sysparm_transaction_scope` = `8d3077db83e41310d6401665eeaad336` (TT10 Scoped Test, `x_906694_tt10`):
- `sys_script_include` "UIBMW20Ajax" `45c9f59283705710d6401665eeaad392` (`api_name` `x_906694_tt10.UIBMW20Ajax`, `client_callable` true, `access` `package_private`; extends `global.AbstractAjaxProcessor`; function `ping` returns `'pong from ' + gs.getCurrentScopeName()`).
- `sys_script_client` "UIBM TW20 GlideAjax scope prefix" `55c9799283705710d6401665eeaad311` on `incident`, `onLoad`, `ui_type` 10 (All), scope TT10. It returns at once unless the short description starts with "UIBM T56". It calls `new GlideAjax('UIBMW20Ajax')` and `new GlideAjax('x_906694_tt10.UIBMW20Ajax')` and writes each answer as an info message.

Runtime: `/now/uibm-t50/record/incident/0c67638008004b1ea9921d75c2d0e855` (UIBM T56 test incident, workspace "UIBM T50 Workspace"), user `admin`:
- "W20 no prefix: pong from x_906694_tt10"
- "W20 with prefix: pong from x_906694_tt10"

So from a client script of the same scope both forms reach the script include in a workspace form.

Open part: a second client script in Global ("UIBM TW20 GlideAjax from Global" `70e9bd9283705710d6401665eeaad342`, the same two calls with other message texts) showed no message in the one page load that followed its insert; the two messages of the scoped script showed again. It was not found out if the Global script did not load yet or if its calls returned nothing.

**Both client scripts are now `active` = false**, so no incident form runs them. The script include stays active (nothing calls it). Read-back: `script-include.json`, `client-scripts.json`.

| Statement | What the test showed | Settled |
|---|---|---|
| web note "the scoped GlideAjax report" | In the same scope the prefix is not needed and does not hurt. The cross-scope case is open. Only `admin` ran it, so the ACL for client-callable script includes was not tested. | partly |
