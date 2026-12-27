#!/usr/bin/env python3
"""Open a web game in a real browser on three screen sizes and report what is wrong.

  check_game.py game/index.html --shots shots/
  check_game.py http://localhost:8000 --click "#play" --seconds 6

Checks: errors, missing files, blank or frozen picture, sideways scroll, small touch
targets, first picture time, download size, frame time. Takes a picture of each size.

Needs Playwright: pip install playwright && playwright install chromium
Exit code 0 when nothing failed, 1 when something did.
"""
import argparse, functools, http.server, json, pathlib, sys, threading

SCREENS = {"phone-upright": (390, 844, True), "phone-sideways": (844, 390, True), "desktop": (1440, 900, False)}

FRAMES = """(ms) => new Promise(done => {
  const t = []; let last = performance.now(); const end = last + ms;
  const f = now => { t.push(now - last); last = now; now < end ? requestAnimationFrame(f) : done(t.slice(2)); };
  requestAnimationFrame(f); })"""

PAGE = """() => {
  const small = [...document.querySelectorAll('button,a,[role=button],input,select')].filter(e => {
    const r = e.getBoundingClientRect(), s = getComputedStyle(e);
    return r.width && s.visibility !== 'hidden' && s.display !== 'none' && +s.opacity > .1 && (r.width < 44 || r.height < 44);
  }).map(e => (e.id && '#' + e.id) || e.textContent.trim().slice(0, 30) || e.tagName);
  let gpu = ''; try {
    const g = document.createElement('canvas').getContext('webgl'), x = g.getExtension('WEBGL_debug_renderer_info');
    gpu = x ? g.getParameter(x.UNMASKED_RENDERER_WEBGL) : ''; } catch {}
  const paint = performance.getEntriesByName('first-contentful-paint')[0];
  return { small, gpu, wide: document.documentElement.scrollWidth - innerWidth,
    paint: paint ? Math.round(paint.startTime) : null,
    bytes: performance.getEntriesByType('resource').concat(performance.getEntriesByType('navigation')).reduce((a, r) => a + (r.transferSize || 0), 0) };
}"""


def changed(a, b):
    """Share of the picture that differs between two PNG frames, and whether the frame has any content."""
    try:
        import io
        from PIL import Image, ImageChops, ImageStat
    except ImportError:
        return None, None
    x, y = (Image.open(io.BytesIO(i)).convert("L").resize((160, 160)) for i in (a, b))
    hist = ImageChops.difference(x, y).histogram()
    return round(sum(hist[8:]) / sum(hist), 3), ImageStat.Stat(y).stddev[0] > 4


def judge(r, still_ok=False):
    """Turn raw readings into (fails, warnings). Kept apart from the browser so it can be tested."""
    bad, warn = [], []
    bad += [f"error: {e}" for e in r["errors"][:5]]
    bad += [f"missing file: {m}" for m in r["missing"][:5]]
    if r["has_picture"] is False:
        bad.append("the screen is blank")
    if r["moving"] is not None and r["moving"] < .002 and not still_ok:
        bad.append("nothing moves: the game may be frozen, or needs --click to start")
    if r["wide"] > 1:
        bad.append(f"page is {r['wide']} px too wide")
    if r["touch"] and r["small"]:
        warn.append("touch targets under 44 px: " + ", ".join(r["small"][:6]))
    if r["paint"] and r["paint"] > 3000:
        warn.append(f"first picture after {r['paint']} ms")
    if r["bytes"] > 10e6:
        warn.append(f"{r['bytes'] / 1e6:.1f} MB before play")
    if r["frame_ms"] and r["frame_ms"] > 34:
        soft = "swiftshader" in r["gpu"].lower() or "llvmpipe" in r["gpu"].lower()
        warn.append(f"slow frames, {r['frame_ms']} ms" + (". No graphics card here, so test on a real phone" if soft else ""))
    return bad, warn


def serve(folder):
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    s = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(folder)))
    threading.Thread(target=s.serve_forever, daemon=True).start()
    return s


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("game", help="an .html file or an address")
    p.add_argument("--shots", default="shots")
    p.add_argument("--click", action="append", default=[], help="press this before play, can be repeated")
    p.add_argument("--seconds", type=float, default=4)
    p.add_argument("--still", action="store_true", help="the game is allowed to stand still")
    p.add_argument("--json", action="store_true")
    a = p.parse_args()
    try:
        from playwright.sync_api import Error, sync_playwright
    except ImportError:
        sys.exit("This needs Playwright: pip install playwright && playwright install chromium")
    server = None
    if a.game.startswith(("http://", "https://")):
        url = a.game
    else:
        f = pathlib.Path(a.game).resolve()
        if not f.is_file():
            sys.exit(f"No such file: {f}")
        server = serve(f.parent)
        url = f"http://127.0.0.1:{server.server_port}/{f.name}"
    shots = pathlib.Path(a.shots)
    shots.mkdir(parents=True, exist_ok=True)
    report = {}
    with sync_playwright() as pw:
        b = pw.chromium.launch(args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--autoplay-policy=no-user-gesture-required"])
        for name, (w, h, touch) in SCREENS.items():
            errors, missing = [], []
            page = b.new_context(viewport={"width": w, "height": h}, has_touch=touch, is_mobile=touch).new_page()
            page.on("pageerror", lambda e: errors.append(str(e).split("\n")[0]))
            page.on("console", lambda m: m.type == "error" and "Failed to load resource" not in m.text and errors.append(m.text[:200]))
            page.on("response", lambda r: r.status >= 400 and not r.url.endswith("favicon.ico") and missing.append(r.url))
            page.on("requestfailed", lambda r: missing.append(r.url))
            try:
                page.goto(url, wait_until="load", timeout=60000)
                page.wait_for_timeout(1500)
                for sel in a.click:
                    page.click(sel, timeout=90000)  # slow without a graphics card
                    page.wait_for_timeout(400)
                one = page.screenshot(timeout=120000)
                times = sorted(page.evaluate(FRAMES, a.seconds * 1000)) or [0]
                two = page.screenshot(path=str(shots / f"{name}.png"), timeout=120000)
                info = page.evaluate(PAGE)
            except Error as e:
                report[name] = {"fails": [f"could not play: {str(e).splitlines()[0]}"], "warnings": []}
                continue
            moving, has = changed(one, two)
            bad, warn = judge({**info, "errors": errors, "missing": missing, "moving": moving, "has_picture": has,
                               "touch": touch, "frame_ms": round(times[len(times) // 2])}, a.still)
            report[name] = {"fails": bad, "warnings": warn, "frame_ms": round(times[len(times) // 2]), "gpu": info["gpu"]}
        b.close()
    if server:
        server.shutdown()
    if a.json:
        print(json.dumps(report, indent=2))
    else:
        for name, r in report.items():
            print(f"{'FAIL' if r['fails'] else 'pass'}  {name}")
            for x in r["fails"]:
                print("      fail:", x)
            for x in r["warnings"]:
                print("      look:", x)
        print(f"\nPictures are in {shots}/. Open them. A pass here does not mean it looks good.")
    sys.exit(any(r["fails"] for r in report.values()))


if __name__ == "__main__":
    main()
