"""Usage: python3 check_sites.py file1.html [file2.html ...]
Loads each page at 1440, 390 and 320px wide (offline, external requests blocked) and checks:
no JS errors, no horizontal scroll, preview banner + noindex present, phone link present.
Prints OK or the problems for each file. Needs: pip install playwright; Chrome at /usr/bin/google-chrome."""
import os, sys
from playwright.sync_api import sync_playwright

bad = 0
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    for f in sys.argv[1:]:
        probs = []
        html = open(f).read()
        if "Not the official site yet" not in html: probs.append("missing preview banner")
        if 'name="robots" content="noindex' not in html: probs.append("missing noindex")
        if 'href="tel:' not in html: probs.append("missing phone link")
        for w, h in [(1440, 900), (390, 844), (320, 640)]:
            pg = b.new_page(viewport={"width": w, "height": h})
            errs = []
            pg.on("pageerror", lambda ex: errs.append(str(ex)))
            pg.route("**/*", lambda r: r.continue_() if r.request.url.startswith("file:") else r.abort())
            pg.goto("file://" + os.path.abspath(f)); pg.wait_for_timeout(600)
            if errs: probs.append(f"JS error at {w}px: {errs[0][:120]}")
            if pg.evaluate("document.documentElement.scrollWidth") > w: probs.append(f"horizontal scroll at {w}px")
            pg.close()
        print(f, "OK" if not probs else "PROBLEMS: " + "; ".join(probs))
        bad += bool(probs)
    b.close()
sys.exit(1 if bad else 0)
