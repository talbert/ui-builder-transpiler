# T13 and T14: a fresh model builds a small game (2026-12-24, 22:52 to 23:15 Denver)

Blind generation from the first draft of `prompt/ui_builder_prompt_v1.10.md` (commit 501bf13) and its tools only. Applied on dev435256 (UI Builder 30.1.12) exactly as each answer says, then played in Chrome as admin.

| Check | T13, path C, `/x/906694/uibm-k20/` | T14, path A, `/now/uibm-k21/` |
|---|---|---|
| Install or import | Build with no error, 38 files, nothing deleted; clean install | Preview 0 problems, 19 rows; committed |
| Rows read back | No MISSING, no CHANGED | No MISSING, no CHANGED |
| Opens at the first try | Yes | Yes |
| Press before Start | Not tried | Nothing happens |
| Lit square: one point, another square lights up | Yes | Yes |
| Wrong square: one point less, never under zero | Yes | Yes |
| Clock | One second per second | 996 to 1003 ms per step |
| Start pressed again during a game | Nothing happens (disabled) | Nothing happens |
| Leave for 5 to 15 seconds and come back | Goes on from the same second, points and square | The same |
| End window | One window, right points | One window, right points, in two games |
| Press after the end | Not tried | Nothing happens |
| Play again | New game, 0 points, 30 seconds | The same |
| Saved score | One row per game, right player | No score saved (as asked) |
| Scores after a new game, no reload | New score in the list; the bar grew from 1 to 2 | |

**Result: PASS on both paths, no hand fix.**

## Problems seen

1. The answer of T13 prints one `now-sdk query` command with no `-q`. The SDK refuses it ("required"). The prompt must say that `-q` is always needed.
2. The check "syslog has no Duplicate entry" found a row of another app that ran at the same time. The query must name the own app or table.
3. The chart stayed empty in the test browser: `QuotaExceededError`, because this Chrome profile has 4.5 MB of old menu copies of the PDI in `localStorage`. The answer names this case. With the storage error caught in the page, the chart drew. A chart that failed once stays empty until the page is loaded again.
4. The end window of T13 shows a small scroll bar: its content is a little higher than the window.
5. The tooltip of a toolbar icon can cover the icon above it, and Escape closes the tooltip of the X before it closes the window. This is how the platform works.

## New tested facts

- A script opens a Custom modal from a timer: `api.emit` with the event name of the relay `MODAL_SELECTED_RELAY_<page>` and the ten payload keys, also from an include (both paths). The same relay with `showModal` false closes it.
- `css` of a Stylized text bound to a REPEATER item draws a colour per item (both paths).
- A chart reads again when its `filterQuery` is bound to a client state and the state changes (path C).
- `chrome_toolbar` items keep both pages in the first tab, also in an experience that is not in the Workspaces menu; a button with a navigation target finds the open page again (both paths).
- `api.data.<id>.execute()` from a timer saves a record on the server (path C).
- A `Table()` with two `Acl()` calls in a file of its own beside the output of `to_fluent.py` builds and installs (path C).
