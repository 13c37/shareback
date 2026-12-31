// ==UserScript==
// @name         shareback
// @namespace    https://github.com/13c37/shareback
// @version      1.0.0
// @description  makes share buttons work again with the windscribe extension installed · all sites
// @author       13c37
// @license      MIT
// @homepageURL  https://github.com/13c37/shareback
// @supportURL   https://github.com/13c37/shareback/issues
// @downloadURL  https://raw.githubusercontent.com/13c37/shareback/main/shareback.user.js
// @updateURL    https://raw.githubusercontent.com/13c37/shareback/main/shareback.user.js
// @match        *://*/*
// @run-at       document-start
// @inject-into  page
// @grant        none
// ==/UserScript==

// windscribe's content script runs `navigator.share = function () { return Promise.resolve(); }` on every site.
// a getter that always answers with the browser's own function works whichever of the two runs first:
// it replaces windscribe's value, and a later assignment lands in the empty setter.
(() => {
  'use strict';
  const native = Navigator.prototype.share;
  if (typeof native !== 'function') return;
  Object.defineProperty(navigator, 'share', { configurable: true, enumerable: true, get: () => native, set() {} });
})();
