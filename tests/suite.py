"""Release checks for shareback.

Runs the userscript in headless Chromium next to a copy of windscribe's content script (4.3.2). The browser's own share
function is a stand-in that notes its calls, because Chromium has none on linux and the real one opens a system dialog.

    pip install -r tests/requirements.txt && python -m playwright install chromium
    python tests/suite.py
"""
import asyncio, os, sys
from pathlib import Path
from playwright.async_api import async_playwright

SCRIPT = (Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / 'shareback.user.js').read_text(encoding='utf-8')
NATIVE = """window.calls = [];
Object.defineProperty(Navigator.prototype, 'share', { configurable: true, enumerable: true, writable: true,
  value: function share(data) { if (this !== navigator) throw new TypeError('Illegal invocation'); calls.push(data.url); return Promise.resolve(); } });"""
NONE = "delete Navigator.prototype.share;"
WINDSCRIBE = '(()=>{"use strict";navigator.share&&(navigator.share=function(){return Promise.resolve()})})();'
R = []

def check(name, ok, info=''):
    R.append(bool(ok))
    print(('PASS ' if ok else 'FAIL ') + name + (f'  [{info}]' if info != '' else ''), flush=True)

async def page(b, *scripts):
    ctx = await b.new_context()
    async def site(r): await r.fulfill(body='<!doctype html><title>t</title><iframe src="/frame"></iframe>' if r.request.url.endswith('/') else '<!doctype html>', content_type='text/html')
    await ctx.route('https://example.com/**', site)
    # one init script: the parts run in this order, in every frame
    await ctx.add_init_script('\n'.join(scripts))
    pg = await ctx.new_page()
    pg.errs = []
    pg.on('pageerror', lambda e: pg.errs.append(str(e)))
    await pg.goto('https://example.com/')
    return pg

SHARE = "async () => { await navigator.share({ url: 'u' }); return calls; }"

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ.get('CHROME') or None)
        pg = await page(b, NATIVE, WINDSCRIBE)
        check('S1 windscribe alone: sharing does nothing, though it reports success', await pg.evaluate(SHARE) == [])
        for name, order in (('before', (SCRIPT, WINDSCRIBE)), ('after', (WINDSCRIBE, SCRIPT))):
            pg = await page(b, NATIVE, *order)
            got = await pg.evaluate(SHARE)
            check(f"S2 shareback runs {name} windscribe: the browser's own share gets the call", got == ['u'], got)
            got = await pg.frames[1].evaluate(SHARE)
            check(f'S3 shareback runs {name} windscribe: also in a frame', got == ['u'], got)
            check(f'S4 shareback runs {name} windscribe: no page errors', not pg.errs, pg.errs)
        pg = await page(b, NATIVE, SCRIPT)
        got = await pg.evaluate('navigator.share === Navigator.prototype.share')
        check("S5 without windscribe: it is the browser's own function", got)
        pg = await page(b, NONE, SCRIPT)
        got = await pg.evaluate("['share' in navigator, typeof navigator.share]")
        check('S6 a browser without share: nothing is added, so sites keep their own fallback', got == [False, 'undefined'], got)
        check('S7 a browser without share: no page errors', not pg.errs, pg.errs)
        await b.close()
    print(f'{sum(R)}/{len(R)} passed')
    sys.exit(0 if all(R) else 1)

asyncio.run(main())
