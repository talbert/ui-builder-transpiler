# UIBS-41: Small values that the builder stores (result, sweep X3-clicks, 2026-11-28)

Status: **PARTIAL** — 12 of the 30 listed points settled or partly settled (8 yes, 4 partly), 18 not settled (17 not run for time, 1 observation only). Letters: B, S (two Saves with changes), R (one runtime look).

Page: p3 of "UIBM X3 Clicks" (path `uibm-x3c`; route `23b2b367efa8c5b79a9516ef92132e7b`, screen `9da7a7595a1d745be9b52682dff9a5be`, macroponent `e872b3d4aab01da4380b604c6db42fc1`). The first X3 helper had left this page open in UI Builder with an unsaved Heading 1 and Button 1 (row still empty, sys_mod_count 0). This helper kept that work, continued on the same page and saved it.

Evidence: `p3-save1-handlers-emoji.json`, `p3-save2-network-dotwalk.json` (macroponent and screen rows after each Save).

## Ranking (larger groups first)
1. Event handler values ("Open in new tab", "Screen is dirty", issue badge): V-0241, V-0875, V-1013, V-0876, V-1015, V-0182 — 6 tags. **Done.**
2. Emoji in a heading: V-0262, V-1046 — 2 tags. **Done.**
3. Data resource values (cache policy Network, headers, dot-walked field picker): V-0162, V-0208, V-1044, V-0205, V-0221 — 5 tags. **Done except V-0221.**
4. Translatable alert `content`: V-0184, V-0238 — 2 tags. Not run.
5. Images and icons (upload, URL, custom icon): V-0829, V-0828 — 2. Not run.
6. Saved filter: V-0827. Property script at a custom breakpoint: V-1016. Page of section 4.19: V-0194, V-0588. Not run.
7. Single points (V-0102, V-0179, V-0202, V-0223, V-0264, V-0305, V-0649, V-0815, V-1018): not run (V-0179 has one observation, below).

## What was clicked and what the builder wrote

Save 1 (Heading label with emoji; Button 1 > Events > Button clicked > **Open page or URL** > External URL `https://example.com/uibm-x3`, **Open in new tab** unticked; second handler **Screen Status Changed** > Advanced > **Screen is dirty** ticked):
- Heading label: `{"type":"TRANSLATION_LITERAL","value":{"code":"global.uxf.<registry>.<macroponent>.heading_1.label","comment":"","message":"UIBM X3 emoji 🐶✅ café"}}`; the same message in `required_translations`. Emoji and accent intact.
- Open page or URL target: an `EVENT` target with `apiName` `global.NAV_ITEM_SELECTED_RELAY_<macroponent>` and payload `{"external":{"target":"_self","url":"https://example.com/uibm-x3"},"route":null,"fields":null,"params":null,"multiInstField":null,"navigationOptions":null,"passiveNavigation":null,"redirect":null,"targetRoute":null,"title":null}`. So "Open in new tab" unticked is stored as `external.target` = `"_self"`.
- Screen Status Changed target: `apiName` `global.SCREEN_STATUS_CHANGED_RELAY_<macroponent>`, payload with 15 keys all `null` except `"isDirty": true` (keys: clearStyles, closeIfCleanNotifications, color, dirtyModalId, hasError, hasUpdate, highlightedValue, icon, isDirty, message, screenKey, secondaryTitle, status, title, tooltipPreview).
- The `sys_ux_screen.event_mappings` got the matching relay mappings (page-level relay of both events).
- The handler dialog in **Advanced mode** shows only `route`, `fields`, `params` for Open page or URL (the external URL and the new-tab box are on the form view only).
- The issue badge showed "1" before the Button had an event and cleared as soon as the first handler was added.

Save 2 (Add data resource > Look up multiple records; Table = Incident; Return fields > Choose fields > Caller, then Caller > Email; editor menu > **Manage performance settings** > **Cache and headers** > Activate data policy, Policy = **Network**, Delay = 45 > Apply):
- `cachePolicy` = `{"active":true,"delay":45,"policy":"NETWORK_ONLY"}`; `headers` = `{}` written although no header was added. With Network the dialog shows **Delay** and **Initial Value** (default `null`) instead of TTL; the Initial Value `null` was not written.
- `returnFields` = `"caller_id,caller_id.email"` (picker writes the dot-walked path with a dot; same as p1 save 3).

Runtime (R) of /now/uibm-x3c/p3: the heading showed "UIBM X3 emoji 🐶✅ café". The look-up call (`/api/now/uxf/databroker/exec`) started about 1.3 s after navigation start (about 0.2 s after DOMContentLoaded), so Delay 45 is not seconds (milliseconds or not applied on first load). The output keys of the look-up were not read.

## Open points

| Tag | Statement in the monograph | What the builder did or wrote | Settled |
|---|---|---|---|
| V-0241 (ch06, list "Add event handler") | External URL writes `external` = `{"url":…}`, `route` null; new-tab not seen. | `external` = `{"target":"_self","url":…}` with the box unticked. | yes |
| V-0875 (ch17b 17b.17.2, F-EDT-348) | External URL sets `external.url`, `route` null; new-tab key not known. | Same; new-tab off = `external.target` "_self". | yes |
| V-1013 (ch18 18.12 q59) | Where is "Open in new tab" stored? Ticked showed no key (B1-07). | Unticked writes `external.target` = `"_self"`; ticked writes no `target` (B1-07). | yes |
| V-0876 (ch17b 17b.17.2, F-EDT-356) | Screen status changed: all null with defaults; tick box not set. | Ticking **Screen is dirty** writes `isDirty: true`; the other 14 keys stay null. | yes |
| V-1015 (ch18 18.12 q61) | What does the "Screen is dirty" tick box write? | `isDirty: true` in the payload of `SCREEN_STATUS_CHANGED_RELAY_<macroponent>`. | yes |
| V-0182 (ch04, references to other records) | Badge said "Buttons need at least one event to work". | A new Button gave a badge count of 1 that cleared when the first handler was added (badge text not re-read). | partly |
| V-0262 (ch07 7.4.2) | Emoji: row, runtime and editor fine; no emoji typed in the editor. | Typed in the editor, saved, row intact, runtime shows it. | yes |
| V-1046 (ch18 18.12 q98) | Does an emoji survive a Save in UI Builder? | Yes (🐶✅ and é). | yes |
| V-0162 (ch04 4.6.6) | Network was not saved; stored word unknown. | `"policy":"NETWORK_ONLY"`, with `delay` (not `ttl`). | yes |
| V-1044 (ch18 18.12 q96) | Stored word of Network; runtime of `renderStrategy` and `headers`. | Word settled (`NETWORK_ONLY`); runtime parts not tested. | partly |
| V-0208 (ch05 5.7.1) | `ttl` stored as typed; `headers` written when a header is added. | Network stores `delay` as typed (number 45); `headers` `{}` is written even with no header. | partly |
| V-0205 (ch05 5.6.2) | Hand-written `returnFields` with `caller_id.name` gave no key; the field picker not tried. | Picker writes `"caller_id,caller_id.email"` (dot notation, same as by hand). Runtime output keys not checked. | partly |
| V-0179 (ch04 4.15.2, 4.18) | `align` likely comes from selecting the heading. | The heading on p3 was selected and edited; its saved `propertyValues` contain `align` "start". Not a controlled test. | no |
| V-0102, V-0184, V-0194, V-0202, V-0221, V-0223, V-0238, V-0264, V-0305, V-0588, V-0649, V-0815, V-0827, V-0828, V-0829, V-1016, V-1018 | (see backlog entry 12 of UNSURE-BACKLOG-2) | Not run (time). | no |

## Statements proven wrong
- None strictly wrong. ch04 4.6.6 and ch05 5.7.1 describe only the Cache form (`ttl`); the Network form stores `delay` instead, and the dialog writes `headers: {}` by default.

## Records
- Changed: page p3 rows (`sys_ux_macroponent` `e872b3d4aab01da4380b604c6db42fc1` mod 0 → 2, `sys_ux_screen` `9da7a7595a1d745be9b52682dff9a5be`), all "UIBM X3C" prefixed. The builder also created the relay event definitions (`sys_ux_event`) `f146525683f45710d6401665eeaad3af` (NAV_ITEM_SELECTED_RELAY) and `3546525683f45710d6401665eeaad3af` (SCREEN_STATUS_CHANGED_RELAY), named after the macroponent.
