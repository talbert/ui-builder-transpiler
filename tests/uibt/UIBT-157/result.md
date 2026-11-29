# UIBT-157: property shapes of complex components

Status: **PARTIAL**, read-only. No page was written and nothing was rendered. Source: `tests/uibt/B1-06/catalog.json` (stock rows of dev435256); extract in `stock-props.json`.

| Component | Macroponent | Properties that carry the data | Default shape on the instance |
|---|---|---|---|
| Stepper | `e72c75f648cda0becbd28db9a44b569f` (scope `sn_stepper`, category `primitives`) | `items` (`fieldType` `collection`), `selectedItem`, `manageSelectedItem`, `hideNumbers`, `showCompletedCount`, `readonly`, `pageToSelectedItem`, `size`, `labelPosition`; none mandatory | `[{"id":"step1","label":"Not started","progress":"none"},{"id":"step2","label":"Active","progress":"partial"},...,{"id":"step4","label":"Complete","progress":"done","disabled":true}]` |
| Kanban Board | `4e24b0556fdcf0a629b41408a5b98d86` (scope `sn_visual_board`) | 38 properties; `lanes`, `swimlanes`, `cards`, `cellHeaders`, `selectedCards`, `dependencyLines` are `json`; none mandatory | a lane has `id`, `title`, `name`, `_style_` (not `styles`) and `options` (`board_type`, `lane_field`, `table`, ...); `cards` default is `[]`, so the card keys are not on the instance |
| Nested comments | `556d420ecbb471307b6be5ccfa9beb22` (scope `sn_nested_comments`) | `comments` (json, mandatory), `userInformation` (object, mandatory, default `@context.session.user`), `actions` (json), `reactionLabel`, `reactionIcon`, `initialDisplayCount`, `indentationLimit` | `comments` and `actions` have no default and no schema |

## Open points (ch07, the place that gives the Stepper, Kanban and Nested comments shapes)
- U-0299, Stepper items `[{"id":"1","label":"New"},...]`: the stock default confirms `id` and `label` and adds `progress` (`none`, `partial`, `done`) and `disabled`. Settled: partly (not rendered).
- U-0301, Kanban lane and card keys: lane keys confirmed except that the style key is `_style_`; card keys not on the instance. Settled: partly.
- U-0302, other card keys: no data. Settled: no.
- U-0303, Nested comments item keys: only the two property names and that `comments` and `userInformation` are mandatory. Settled: no.
