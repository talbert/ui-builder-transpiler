# UIBW-19: change an `api.state` object in place, then a copy

**Status: PASS.** Letters R, Q. dev435256, UI Builder 30.1.12, user `admin`, 2026-11-28 about 17:20 to 18:00 Denver (2026-11-29 00:20 to 01:00 UTC). Batch S-web-tests.

Page: `/now/uibm-tw09/home` (the page of UIBW-09; bodies in `../UIBW-09/records.json`). State `obj` (`fieldType` `json`, initial `{"n":0}`), state `probe` (string). Heading 2 shows "Obj n: " + `@state.obj.n`. Heading 3 shows "Probe: " + `@state.probe`.

Client scripts:
- Mutate: `const o = api.state.obj; o.n = o.n + 1; api.setState('obj', o);`
- Copy: `api.setState('obj', {...api.state.obj, n: api.state.obj.n + 1});`
- Read: `api.setState('probe', 'read: ' + JSON.stringify(api.state.obj));`
- Count: `api.setState('clickCount', api.state.clickCount + 1);`

| Click | Heading 2 after the click | Note |
|---|---|---|
| (load) | Obj n: 0 | |
| Mutate | Obj n: 0 | no new render |
| Mutate | Obj n: 0 | no new render |
| Read | Obj n: 2 | another state changed, the page rendered, and the changed object shows: probe = `read: {"n":2}` |
| Count | Obj n: 2 | |
| Copy | Obj n: 3 | renders at once |
| Mutate | Obj n: 3 | no new render |
| Read | Obj n: 4 | |

Facts:
1. `api.state.obj` is the live object, not a copy, and it is not frozen (`Object.isFrozen` = false). A change in place changes the stored state.
2. `api.setState('obj', sameObject)` makes no new render. The value is not lost: the next render for any other reason shows it.
3. A new object (spread copy) renders at once.
4. A first run had a second `setState` in the Mutate script (it wrote `probe`). Then the heading changed at once, because the other state change made the render. A test of this claim must change one state only.

| Statement | What the test showed | Settled |
|---|---|---|
| web note "the state mutation reports" (ch18 18.13.12 UIBW-19) | Confirmed on 30.1.12, with fact 2 as an addition. | yes |
| rule for the generator (ch06) | Generated scripts must set a new object or array (`{...old}`, `[...old]`), never the changed old one. | new rule |
