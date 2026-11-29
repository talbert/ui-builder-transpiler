# UIBT-32: Container with children and nested layout

Status: **PASS** (2026-11-27, dev435256, UI Builder 30.1.12)

Letters: R, B, S ran (Q too). I not run.

Experience (shared by the batch): "UIBM T-B Editor 1", path `uibm-tb1`, `sys_ux_app_config` acbe63ca573cf16f34084f9cc2f9d1ee, `sys_ux_page_registry` 995f9608447f7a126a92dbb717aa41ee, three `sys_ux_page_property` rows. Rows: `../B-editor1-experience/records.json`.

sys_ids: route 5c35a402fd1f935f68cf3fa4458bb1af, macroponent d9e5a6231f6e8f99c4281693e7a930c6, screen 69461928e1dc3224b2d9bb47aea6901f, test values 7b1e04e902c4a364e07ee8bcae80c777 (ours) and 33f3d9ce83f49310d6401665eeaad380 (inserted by the Save).

## Runtime (check R)
`/now/uibm-tb1/t32`: Container 1 is a flex row: "A in flex row" at x=0 and Container 2 at x=142 on the same line. Container 2 is a grid with `1fr 2fr`: "B in grid col 1" is 133 px wide and "C in grid col 2" is 266 px wide. Both containers were written with empty `propertyValues`. No console error. Same result after the Save.

## UI Builder (check B)
Opens with no repair prompt. Tree: Body > Container 1 > Heading A, Container 2 > Heading B, Heading C. Container 2 > Styles > Layout: Type Grid, Columns 2, Rows 1, Gap XL; "The parent container is a Flex". Open wrote nothing.

## Save (check S)
- I selected Container 2 and opened its Styles tab (no edit; the undo list was empty). Save was enabled. I pressed Save.
- Diff: only the selected node changed. `container_2` got seven default `propertyValues` (`ariaRegionHeadingLevel` "1", `ariaRegionName` empty `TRANSLATION_LITERAL`, `ariaRole` "", `hideEmptyStateUi` true, `includeAriaHeading` false, `slotWrapperBehavior` "fullheight", `type` "section") and the key `"preset": null`. `container_1` and the three headings did not change. `overrides.layout` of both containers and the page `layout` did not change.
- Also: `sys_ux_macroponent.bundles` empty -> `[]`; `sys_ux_screen.event_mappings` empty -> `[]`; `sys_mod_count` 0 -> 1 on both; one new `sys_uib_screen_test_values` row (`macroponent` = the page, `macroponent_config` = `{}`).
## Deviations from the chapter and new facts
- 18.6.3: "The first Save in UI Builder adds `preset: null` to a node that lacks it." More exact: UI Builder 30.1.12 rewrites a node when the node is selected in the editor. It then fills the default property values and adds `preset: null`, and it marks the page as changed. Nodes that were never selected keep the generated form.
- `overrides.layout` with `version` 3.0.0 inside a page layout with `version` 3.1.0 works.

## How it was built
- Table API only, as admin, Global scope, UI Builder 30.1.12. The script that built every body is `../B-editor1-experience/build-browser.js` (search for "UIBT-32"). It copies the rows of "UIBM Gen C" and changes the page content.
- `records.json` here is the read-back of the rows with `now-sdk query -a pdi` after the test (after the Save for tests with the letter S).
- Route ACL not created (brief rule). Only admin opened the page.

## Fields the instance changed on insert (check Q)
- `sys_ux_macroponent.composition`, `.layout`, `.data`, `.state_properties`, `.props`: sent as compact JSON, stored with an indent of four spaces and keys in alphabetical order. Same content.
- `sys_ux_macroponent.required_translations`: each entry got `"code": ""` between `message` and `comment` (pages with a `TRANSLATION_LITERAL` only).
- All other sent fields came back as sent. `sys_mod_count` was 0.
