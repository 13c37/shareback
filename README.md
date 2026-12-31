# shareback

makes share buttons work again when the [windscribe](https://windscribe.com/) browser extension is installed. works on all sites.

[![greasy fork version](https://img.shields.io/greasyfork/v/614060?label=greasy%20fork)](https://greasyfork.org/en/scripts/614060-shareback)
[![greasy fork installs](https://img.shields.io/greasyfork/dt/614060?label=installs)](https://greasyfork.org/en/scripts/614060-shareback)
[![license: mit](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

windscribe's extension replaces the browser's share function (`navigator.share`) with an empty one on every site. the empty one reports success, so a share button that uses it just does nothing, e.g. **share post via …** in x's share menu. shareback gives sites the browser's own function back.

- **only that one function**: no settings, no requests, nothing is stored
- **no effect without windscribe**: sites get the function they would have had anyway
- checked in the code of windscribe's extension 4.3.2 (chromium). not made by or connected to windscribe

## install

1. install a userscript manager: [violentmonkey](https://violentmonkey.github.io/), [tampermonkey](https://www.tampermonkey.net/) or [scriptcat](https://docs.scriptcat.org/en/).
2. chrome / edge only: open `chrome://extensions` (or `edge://extensions`), open your manager's **details** and enable **allow user scripts** (on older versions: turn on **developer mode** instead). without this, manifest v3 browsers don't run userscripts.
3. install the script from **[greasy fork](https://greasyfork.org/en/scripts/614060-shareback)** or from the [latest github release](https://github.com/13c37/shareback/releases/latest/download/shareback.user.js), then reload the page.

updates arrive automatically through your userscript manager.

## a share button still does nothing?

open the browser console (`f12`) on that page and enter `String(navigator.share)`:

| answer | meaning |
|---|---|
| contains `[native code]` | the browser's own function is there, the cause is something else |
| `function(){return Promise.resolve()}` | shareback did not run: check that it is on, then reload |
| `undefined` | your browser has no share function, or the page is not on https |

## changelog

### 1.0.0

- first version: gives sites the browser's own share function back when windscribe's extension has emptied it

## license

[mit](LICENSE)
