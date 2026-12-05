"""Record an animated version of feature.html for the post's hero video.

Writes PNG frames to /tmp/feature-frames/ at 2400x1350 (1200x675 @ 2x), then
prints the ffmpeg command to encode featured.mp4 with a seamless-loop
crossfade. The static featured.jpg comes from capture.py; this script injects
the tile drift at runtime so feature.html itself stays static.

Playwright's video recording caps at 800px and resizes the window in ways that
break this fixed-size card, so instead we seek the CSS animations to
deterministic timestamps and screenshot each frame.

Usage:

    uv run --with playwright python capture_video.py
"""

import pathlib

from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).parent
SRC = (HERE / "feature.html").as_uri()
FRAMES = pathlib.Path("/tmp/feature-frames")

WIDTH, HEIGHT = 1200, 675
FPS = 24
# All columns share one drift period (phase-shifted for variety), so capturing
# exactly one period gives a pixel-perfect loop with no crossfade. 40s at
# 830px/period is a slow ~21px/s drift.
SECONDS = 40  # must equal the animation period passed to the page
OFFSET_MS = 0
# One set of 5 tiles + 5 gaps in feature.html's .col (5*150 + 5*16)
DRIFT_PX = 830

FRAMES.mkdir(exist_ok=True)

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(
        viewport={"width": WIDTH, "height": HEIGHT},
        device_scale_factor=2,
    )
    page.goto(SRC)
    page.evaluate("() => document.fonts.ready")
    broken = page.evaluate(
        "[...document.images].filter(i => !i.naturalWidth).map(i => i.src)"
    )
    if broken:
        raise SystemExit(f"images not loaded: {broken}")

    page.evaluate(
        """([driftPx, periodSeconds]) => {
            const style = document.createElement('style');
            style.textContent = `@keyframes sw-drift {
                from { transform: translateY(0); }
                to { transform: translateY(-${driftPx}px); }
            }`;
            document.head.appendChild(style);
            document.querySelectorAll('.wall .col').forEach((col, i) => {
                col.innerHTML += col.innerHTML;  // repeat the set so the drift loops
                col.style.animation = `sw-drift ${periodSeconds}s linear infinite`;
                col.style.animationDelay = `-${(periodSeconds * i) / 3}s`;
                if (i === 1) col.style.animationDirection = 'reverse';
            });
            document.getAnimations().forEach(a => a.pause());
        }""",
        [DRIFT_PX, SECONDS],
    )

    total = FPS * SECONDS
    for i in range(total):
        page.evaluate(
            "(t) => document.getAnimations().forEach(a => { a.currentTime = t })",
            OFFSET_MS + i * 1000 // FPS,
        )
        page.screenshot(path=str(FRAMES / f"{i:04d}.png"))
        if (i + 1) % 100 == 0:
            print(f"{i + 1}/{total}")
    browser.close()

print(f"frames in {FRAMES}")
# 1280px is plenty for the hero banner (at most 384px tall, cropped), and keeps
# the 40s loop near 2 MB instead of ~7 MB at 1920px.
print("encode: ffmpeg -y -framerate 24 -i /tmp/feature-frames/%04d.png "
      "-vf scale=1280:720:flags=lanczos -an -c:v libx264 -pix_fmt yuv420p "
      "-crf 28 -preset slow -movflags +faststart featured.mp4")
