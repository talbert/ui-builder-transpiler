# UIBS-20: Issues panel and Scan all issues — result

Status: PASS. Run 2026-11-28, about 17:35 to 17:37 Denver time. Page p1 of "UIBM T2 Clicks" (a Button with no event, an Image with no alt text, a "Look up multiple records" resource with no table).
Files: `p1-04-after-dismiss.json`, `dismiss-row.json`, `rule-of-dismiss.json`.

## What happened
1. The editor shows a badge next to Preview as soon as the page has issues (1 error, 2 warnings). A Save is not stopped.
2. Click on the badge: a panel with the filters All, errors, warnings, a search box and one card per issue:
   - error "Buttons need at least one event to work." > Button 1, tag Functionality
   - warning "This data broker is not eligible for early evaluation with its current configuration. …" > Look up multiple records 1, tag Performance, link Learn more
   - warning "Add alt text to briefly describe the purpose of the content." > Image 1, tag Accessibility
3. X on the alt text card: the card goes, the panel shows "Show dismissed issues (1)", Save turns on.
4. Save wrote one new row `sys_ux_diagnostic_rule_dismiss` `3fa6f5d283305710d6401665eeaad3a7`: `table_name` = `sys_ux_macroponent`, `target_id` = the page macroponent, `dismiss_targets` =
   `{"039259554373311026f1f7bb68b8f2c7":[{"image_1":{"queryId":"","dismissTimestamp":"2026-11-29T00:35:13.692Z","dismissedBy":"<sys_user sys_id>"}}]}`.
   The key is the `sys_ux_diagnostic_rule` "image alt text empty" (`category` `accessibility_compliance`, `severity` `warning`). The row is in the update set. The page macroponent and the screen were saved too (`sys_mod_count` +1), with no content change.
5. Experience overview > **Scan all issues**: the page stays; one `POST /api/now/v1/batch`; the block "Find and fix issues" then reads "Errors: 1 / Warnings: 1" with a link **See more**.
6. **See more** opens the builder route `/now/builder/ui/experience-assistant/<sys_ux_page_registry sys_id>`: page "Find and fix issues" with filters All (2), Errors (1), Warnings (1), a tick box "Show dismissed issues (0)", a search box, and a table grouped by page and variant with the columns Issue, Page/variant, Type, How to fix, Reference item ("Go to Button 1"), Category, Breakpoint.
7. The scan listed the Button error and the alt text warning. It did not list the Performance warning of the data resource. It listed the alt text warning although that issue was dismissed in the editor one minute before, and its own counter of dismissed issues was 0.

## Open points

| Tag | Statement in the monograph | What the builder did or wrote | Settled |
|---|---|---|---|
| U-0733 (ch16) | "An issue does not stop a Save. The X on an issue card dismisses the issue. This counts as an edit, so it turns Save on. Where UI Builder …" | Confirmed. The dismissal is stored at Save in `sys_ux_diagnostic_rule_dismiss.dismiss_targets`, keyed by rule sys_id, then by `elementId`. | yes |
| U-0809 (ch17a, F-SET-004) | "Scan all issues: Result of the click: not yet observed" | Counts "Errors: n / Warnings: n" and a link "See more" on the overview. | yes |
| U-0810 (ch17a, F-SET-004) | "The builder has a route `experience-assistant`. If the button opens it: not yet observed" | The button does not open it. The link "See more" does: `/now/builder/ui/experience-assistant/<registry sys_id>`. | yes |
| U-0811 (ch17a, F-SET-004) | "The checks are diagnostic rules. … If the scan runs exactly those rules: not yet observed" | Not exactly the same result as the editor panel: the scan left out the Performance rule of the data resource and did not apply the editor's dismissal. Which rule rows the scan runs was not read from the request. | partly |
| U-0824 (ch17a) | "The rule "button event empty" fits the issue that videos show for the Builder Assistant. No source states that the Builder Assistant …" | The editor and the scan both show "Buttons need at least one event to work." as an error for a Button with no handler. The name "Builder Assistant" is not on the screens of 30.1.12; the page is called "Find and fix issues" and its route is `experience-assistant`. | partly |
