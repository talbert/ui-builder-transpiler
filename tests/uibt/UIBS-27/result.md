# UIBS-27: ATF steps for UI Builder pages — result

Status: PARTIAL. Run 2026-11-28, about 18:07 to 18:09 Denver time, admin, classic forms.
The instance has test running turned off (`sn_atf.runner.enabled` = false; the test form shows "Running tests and test suites is disabled"). The property was not changed. So no step was run.
Files: `step-configs.json`, `steps.json`, `step-variable-values.json`, `input-variables.json`.

## What was done
1. Classic form `sys_atf_test.do`: new test "UIBM T27 ATF" `822e75d283b05710d6401665eeaad33f`, Save.
2. New `sys_atf_step` form with the step config **Open Workspace Page** (`b74ae80243700210285ffa73cbb8f2d2`): Execution order 1, Workspace URL typed as `https://dev435256.service-now.com/now/uibm-t50/home`, Submit.
   - `sys_atf_step` `3b3e39d283b05710d6401665eeaad378`: `test`, `step_config`, `order` 1, `description` = "Navigate to Workspace URL: /now/uibm-t50/home".
   - `sys_variable_value` for the step: `variable` `7ee8cdce43b00210285ffa73cbb8f2f9`, `value` = `/now/uibm-t50/home`. The form removed the host name from the typed URL.
3. New `sys_atf_step` form with the step config **Test Page** (`33bb3cb343810210285ffa73cbb8f245`): the form shows Timeout, Description, Notes and a block "Variables" with **Component** (mandatory, a choice list) and **Action to perform** (a choice list). Both lists held only "-- None --" on this direct form, so the step could not be submitted.

Step configs for UI Builder pages (category `01d93c3343810210285ffa73cbb8f27f`): "Open Workspace Page" and "Test Page". The category "Custom UI" (`581a5973…`) has Assert Text on Page, Click Component, Component State Validation, Component Value Validation, Set Component Values.
Input variables of "Test Page" (`atf_input_variable`, `model` = the step config): `component` (string, choice 3, mandatory), `function_to_call` (string, choice 1, label "Function to call"), `action_parameters` ("Action inputs"), `returns` ("Action returns"), `hidden_function_description`, `hidden_parent_macroponent`. All are strings; none is a reference to `sys_ux_atf_action`. The description script of the config reads "Perform action '<function_to_call>' on component '<component>'".
Input variable of "Open Workspace Page": `workspace_page_url` (string, mandatory).

## Open points

| Tag | Statement in the monograph | What the platform did or wrote | Settled |
|---|---|---|---|
| U-0732 (ch16) | "So a "Test Page" step picks one component and one `sys_ux_atf_action` function. This link is an inference from the names." | The step has one Component choice and one "Action to perform" choice (`function_to_call`), plus inputs and an expected return value. Both are string variables. The choices were empty on a direct form, so which rows fill them was not seen. | partly |
| U-0766 (ch16, question 13) | "Does a "Test Page" step store a `sys_ux_atf_action` reference, and where? Not tested." | By the variable definitions the step stores strings in `sys_variable_value` (`component`, `function_to_call`, `hidden_parent_macroponent`), not a reference field. No "Test Page" step could be saved here, so a stored value was not read. | partly |
| U-1069 (ch17c, F-WSP-406) | "The step stores the workspace path without the instance name. Step tables: not yet observed" | Confirmed: the value is stored as `/now/uibm-t50/home`. Tables: `sys_atf_step` plus one `sys_variable_value` row for the input `workspace_page_url`. | yes |

## Records
`sys_atf_test` "UIBM T27 ATF" `822e75d283b05710d6401665eeaad33f`; `sys_atf_step` `3b3e39d283b05710d6401665eeaad378` (name "Open Workspace Page", made by the platform) with one `sys_variable_value` row.
