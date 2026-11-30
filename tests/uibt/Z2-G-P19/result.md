# Z2-G-P19: second-language text for a TRANSLATION_LITERAL label (pattern P97)

**Status: NOT RUN (blocked).** Letters: none.

## Why
1. dev435256 has only one active language: `sys_language` with `active=true` returns only `en` (English) (now-sdk, 2026-11-28). A second language needs a language plugin (for example "I18N: Spanish Translations"). The brief forbids installing plugins.
2. The check needs a real login of a test user whose language is set (no impersonation, admin's language must not change). Typing the test user's password into the login form was not done by this helper; it needs the owner's go-ahead or the owner's own login.

## Ready-to-run plan (when a second language is active)
1. Page `gp19` in "UIBM Z2 Patterns" with two Headings: `heading_1` label `{"type":"TRANSLATION_LITERAL","value":{"code":null,"comment":"","message":"UIBM Z2 hello"}}`; `heading_2` label `{"type":"TRANSLATION_LITERAL","value":{"code":"global.uxf.c89427979a562cb5696267b8d741cffd.f9a2e9de6af88e0bb4185b492c0d8d6b.heading_2.label","comment":"","message":"UIBM Z2 goodbye"}}` (builder pattern `global.uxf.<app config>.<page>.<elementId>.<property>`, B1-06). List both messages in `required_translations`.
2. `sys_ui_message` rows in language `es`: key "UIBM Z2 hello" -> "UIBM Z2 hola"; key "UIBM Z2 goodbye" -> "UIBM Z2 adios (message key)"; key = the `code` text -> "UIBM Z2 adios (code key)".
3. Set `preferred_language` = `es` on one test user from `tests/.secrets/uibm-test-users.env` (not admin), log in as that user in the built-in browser, open `/now/uibm-z2/gp19`, read which text shows, log out.
4. Check also `sys_translated_text` is not used for page JSON (F-EDT-404 says there is no `sys_ux_*` translation table).

No records were created for this gap.
