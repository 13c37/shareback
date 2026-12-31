**makes share buttons work again when the windscribe browser extension is installed.** works on all sites.

windscribe's extension replaces the browser's share function (`navigator.share`) with an empty one on every site. the empty one reports success, so a share button that uses it just does nothing, e.g. **share post via …** in x's (twitter's) share menu. shareback gives sites the browser's own function back.

### good to know
- install it and reload the page, there is nothing to set up
- it touches only that one function: no settings, no requests, nothing is stored
- it runs on every site because windscribe does too. without windscribe it changes nothing
- checked in the code of windscribe's extension 4.3.2 (chromium). not made by or connected to windscribe

### a share button still does nothing?
open the browser console (`f12`) on that page and enter `String(navigator.share)`. if the answer contains `[native code]`, the browser's own function is there and the cause is something else.

source, changelog & bug reports: [github.com/13c37/shareback](https://github.com/13c37/shareback)
