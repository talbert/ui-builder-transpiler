# UIBT-13

**Status: PASS** for three shells. Feature: set A (+ one page) with the other shells.

| Experience | `root_macroponent` | `parent_app` sent | `parent_app` stored | Runtime | UI Builder "App shell" |
|---|---|---|---|---|---|
| UIBM T13 Portal Shell, `uibm-t13-portal` | `1e3d29d9ff9c321033b2ffffffffffa2` | none | `c4b650c2c702201072b211d4d8c260a4` | H1 "UIBM T13 Portal Shell home", no Unified Navigation frame, "Skip to main content" link | Portal App Shell |
| UIBM T13 UXR Base Shell, `uibm-t13-uxr` | `76a83a645b122010b913030a1d81c780` | `c4b650c2c702201072b211d4d8c260a4` | same | H1 "UIBM T13 UXR Base Shell home", bare page, no frame | UXR Base Experience Shell |
| UIBM T13 Portal Shell Deprecated, `uibm-t13-portal-old` | `b66bf1075b31101016fd7c1bf481c7a7` | none | `c4b650c2c702201072b211d4d8c260a4` | H1 "UIBM T13 Portal Shell Deprecated home", no frame, "Skip to main content" link | Portal App Shell (Deprecated) |

Route and screen `parent_macroponent` = the same shell in each case. URL prefix `/now/` for all three.

## Letters
- Q: ran. All sent fields equal, apart from the two JSON rewrites below. `parent_app` was filled on insert for the two portal shells.
- R: ran. All three `/now/<path>/home` URLs render the heading (table above).
- B: ran. All three experience pages open (URL path, scope Global, the App shell names above, "No roles found", page "... Home (1)", type Landing). The editor of the Portal App Shell page opens with no repair prompt and shows Heading 1. Nothing written on open (row diff empty, all three).
- I: not run.

## Deviations from the chapter
| Where | Chapter text | What was seen |
|---|---|---|
| 18.5 | Portal App Shell `1e3d29d9...`: "No experience on the PDI uses it ... Test it before a generator writes it." [UNSURE] | It works: renders and opens in UI Builder as "Portal App Shell". |
| 18.6.1 notes | "A portal experience in the Share files has an empty `parent_app`." | On this instance an insert with no `parent_app` and a portal shell gets `parent_app` = UXR Base Unified App. The rule of 18.8 for the UXR Base Experience Shell also acts on both portal shells. Experience settings then say "The parent application, UXR Base Unified App, sets the theme for this experience." |

## Fields the instance changed on insert
`sys_ux_page_registry.parent_app` (filled, portal shells). `sys_ux_macroponent.composition` (key order), `.required_translations` (`code` added).

## How it was written

Written on 2026-11-27 (Denver) on dev435256 as `admin`, UI Builder 30.1.12. Writes: Table API from a classic page tab.
Recipe: `../_batch-A-experience/helpers.js` + the lines for this test in `../_batch-A-experience/writes.js` (the helper builds the exact JSON bodies; sys_ids are random per run).
Rows as stored: the `rows-*.json` files in this folder (read with `now-sdk query -a pdi`). Checks I and F: see "Letters".
Route ACL pair (`sys_security_acl` + `sys_security_acl_role`): not created (brief rule). UI Builder shows "Roles: No roles found". Only `admin` opened the pages.

## sys_ids created

| Table | sys_id | Name |
|---|---|---|
| `sys_ux_page_registry` | `262c09f29d4cf00e9a16968ab3d4408e` | UIBM T13 Portal Shell |
| `sys_ux_app_config` | `db055970dc7bf5a0a8ad5dd27596e3fb` | UIBM T13 Portal Shell |
| `sys_ux_page_property` | `235ef116dc9a4690bb95c215d886e11d` | chrome_header |
| `sys_ux_page_property` | `79ca78d06a1231bbbe56f63fb88cf197` | chrome_footer |
| `sys_ux_app_route` | `819bc1f1d2acfa1540fa747cd2604199` | UIBM T13 Portal Home |
| `sys_ux_screen_type` | `74bb695a33d7f6f8ea80ae73505af014` | UIBM T13 Portal Home |
| `sys_ux_screen` | `b7d49d31377b28d3826a00a712be6b4d` | UIBM T13 Portal Shell Home default |
| `sys_ux_macroponent` | `14673e7f2efaa3b4078f0b4a8d50b763` | UIBM T13 Portal Shell Home default |
| `sys_uib_screen_test_values` | `90500f8d3e7f4c597fb05c81479408f9` |  |
| `sys_ux_page_registry` | `3a7635c6726b9566f6ff8e1a06d4021c` | UIBM T13 UXR Base Shell |
| `sys_ux_app_config` | `e65aee0dfa2603bcb1779e05bbeb1c8d` | UIBM T13 UXR Base Shell |
| `sys_ux_page_property` | `568f3355d2cb3953b129a9dafb617635` | chrome_footer |
| `sys_ux_page_property` | `722db159272cfd49c0cdee2c2bf9c204` | chrome_header |
| `sys_ux_app_route` | `5e9473d0970834364aaaf05f3a6b6949` | UIBM T13 UXR Home |
| `sys_ux_screen_type` | `494c3c79d81262b5821b1715200f72f0` | UIBM T13 UXR Home |
| `sys_ux_screen` | `4a0acd214b3f57997e56b7b23964a15d` | UIBM T13 UXR Base Shell Home default |
| `sys_ux_macroponent` | `38217f12e17a9ec975adda361f7ed108` | UIBM T13 UXR Base Shell Home default |
| `sys_uib_screen_test_values` | `c15381a4febee0d5ba39c29e49cab126` |  |
| `sys_ux_page_registry` | `d713380a2c328421b54d9bc2ca70b3b8` | UIBM T13 Portal Shell Deprecated |
| `sys_ux_app_config` | `86cc55c09a6b09d9d5b75b0485305921` | UIBM T13 Portal Shell Deprecated |
| `sys_ux_page_property` | `a19b0a9d01ba3eac4915cfdb279ac2d8` | chrome_header |
| `sys_ux_page_property` | `bce46eba5aedf817ec7c395562eb4291` | chrome_footer |
| `sys_ux_app_route` | `7494c0b0a8f0d60de2ca3034a5f48b8a` | UIBM T13 Portal Deprecated Home |
| `sys_ux_screen_type` | `60a825fbee88d50377728bb60c22b5cc` | UIBM T13 Portal Deprecated Home |
| `sys_ux_screen` | `2cb72befcf1036c742c6b51dd864a3f1` | UIBM T13 Portal Shell Deprecated Home default |
| `sys_ux_macroponent` | `042959754a84c7a3107ff93dd4a41665` | UIBM T13 Portal Shell Deprecated Home default |
| `sys_uib_screen_test_values` | `bc70a0ad5a4bd81fd519085d6b246c6f` |  |
