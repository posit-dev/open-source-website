"""Record the gallery "stage" on the shinywidgets.org landing page.

The stage auto-plays each of the six featured apps (a ~7s gesture animation,
then it advances). This script drives it deterministically: a scripted cursor
glides onto each app in the picker list, a JS click restarts that app's
animation just as the cursor arrives, and it plays start-to-finish before the
cursor moves on. Clicks are timed ~100ms before autoplay would advance so the
auto-advance never fires mid-recording.

Playwright's video doesn't render an OS cursor, so we inject an SVG cursor
that follows the (scripted) mouse via mousemove events.

Usage:

    uv run --with playwright python capture_gallery_hover.py

Writes gallery-hover.mp4 next to this script (2320x1182 h264). Playwright's
video captures at CSS-pixel size even with a device scale factor, so for a
hi-res recording we zoom the page 2x inside a 2560x1600 viewport and crop to
the stage. The injected cursor lives outside the zoomed body (mouse events
report viewport coordinates regardless of zoom) and is drawn 2x to match.
"""

import pathlib
import subprocess
import tempfile
import time

from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).parent
OUT = HERE.parent / "gallery-hover.mp4"
URL = "https://shinywidgets.org/"

WIDTH, HEIGHT = 2560, 1600
ZOOM = 2
# landing.js: each showcase plays for DUR ms, then autoplay advances.
DUR_MS = 7000
# Click the next app this long after the previous click: the full gesture
# (done by 5600ms) plus most of the progress bar, but before autoplay fires.
ITEM_MS = DUR_MS - 100
N_ITEMS = 6

CURSOR_JS = """
() => {
    const c = document.createElement('div');
    c.style.cssText = 'position:fixed;z-index:999999;pointer-events:none;left:0;top:0;margin:0';
    c.innerHTML = `<svg width="40" height="40" viewBox="0 0 24 24">
        <path d="M4 2 L20 12 L12.5 13.5 L9 22 Z" fill="white" stroke="black" stroke-width="1.5"/>
    </svg>`;
    document.documentElement.appendChild(c);
    addEventListener('mousemove', e => {
        c.style.transform = `translate(${e.clientX}px, ${e.clientY}px)`;
    });
}
"""

PRELOAD_JS = """
async () => {
    const imgs = SHOWCASES.flatMap(s => [0, 1].map(i => {
        const img = new Image();
        img.src = `assets/landing/img/show-${s.id}-${i}.webp`;
        return img.decode().catch(() => {});
    }));
    await Promise.all(imgs);
    return SHOWCASES.map(s => s.id);
}
"""


def main() -> None:
    with sync_playwright() as p, tempfile.TemporaryDirectory() as vdir:
        browser = p.chromium.launch()
        context = browser.new_context(
            viewport={"width": WIDTH, "height": HEIGHT},
            record_video_dir=vdir,
            record_video_size={"width": WIDTH, "height": HEIGHT},
        )
        page = context.new_page()
        t0 = time.monotonic()  # video starts recording with the page
        page.goto(URL, wait_until="networkidle")
        page.evaluate(f"() => {{ document.body.style.zoom = {ZOOM} }}")
        ids = page.evaluate(PRELOAD_JS)
        assert len(ids) == N_ITEMS, ids
        page.evaluate(CURSOR_JS)

        # Frame just the stage (the app picker + animated browser, not the
        # section title/subtitle); scrolling it into view starts the autoplay.
        page.evaluate(
            "() => scrollTo(0, document.getElementById('stage')"
            ".getBoundingClientRect().top + scrollY - 12)"
        )
        page.wait_for_timeout(800)
        # trim the pre-scroll page top off the head of the video, keeping a
        # short lead-in before the cursor starts moving
        head = max(0.0, time.monotonic() - t0 - 0.3)
        stage_box = page.locator("#stage").bounding_box()
        # h264/yuv420p needs even dimensions
        crop = [
            2 * int(stage_box["x"] // 2),
            2 * int(stage_box["y"] // 2),
            2 * int(stage_box["width"] // 2),
            2 * int(stage_box["height"] // 2),
        ]

        items = page.locator("#picker li")
        centers = []
        for i in range(N_ITEMS):
            box = items.nth(i).bounding_box()
            centers.append((box["x"] + box["width"] / 2, box["y"] + box["height"] / 2))

        # Park the cursor above the first item, then glide in.
        page.mouse.move(centers[0][0], centers[0][1] - 140 * ZOOM)
        for i, (x, y) in enumerate(centers):
            page.mouse.move(x, y, steps=25)  # ~GLIDE_MS of mousemove events
            items.nth(i).evaluate("(el) => el.click()")
            # Don't outwait the last item's DUR or autoplay loops to item 0
            page.wait_for_timeout(ITEM_MS if i < N_ITEMS - 1 else DUR_MS - 400)

        context.close()  # finalizes the .webm
        browser.close()

        webm = next(pathlib.Path(vdir).glob("*.webm"))
        subprocess.run(
            [
                "ffmpeg", "-y", "-ss", f"{head:.2f}", "-i", str(webm),
                "-vf", f"crop={crop[2]}:{crop[3]}:{crop[0]}:{crop[1]}",
                "-an", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                "-crf", "21", "-preset", "slow", "-movflags", "+faststart",
                str(OUT),
            ],
            check=True,
        )
        print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
