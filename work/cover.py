"""Render the GitHub masthead and three scene links with desktop Chrome."""
from pathlib import Path
from playwright.sync_api import sync_playwright

docs = Path(__file__).resolve().parents[1] / "docs"
with sync_playwright() as w:
    browser = w.chromium.launch(channel="chrome")
    page = browser.new_page(viewport={"width": 1800, "height": 810}, reduced_motion="reduce")
    page.goto((docs / "index.html").as_uri())
    page.add_style_tag(content="""
        main {padding: 72px 90px; gap: 0}
        .panorama img {width: 131%; object-position: center 45%}
        .panorama::after {background: linear-gradient(90deg,#120f0efa, #120f0ec7 24%, transparent 57%),
                            linear-gradient(0deg,#100e0c55,transparent 32%)}
        .reel, nav, .real {display: none}
        .brand {font-size: 47px; gap: 24px}
        .brand svg {width: 80px}
        h1 {font-size: 160px}
        .title p {font-size: 33px; margin: 36px 0 100px; letter-spacing: .065em}
        .enter {font-size: 32px; padding: 16px 40px; gap: 46px}
        .enter svg {width: 48px; height: 40px}
    """)
    page.locator(".enter span").evaluate("el => el.textContent='在线漫游'")
    page.screenshot(path=docs / "cover.jpg", quality=94)
    page.set_viewport_size({"width": 640, "height": 480})
    page.add_style_tag(content="""
        header, .title {display: none}
        main {padding: 0 36px 26px; justify-content: end}
        .panorama {inset: 0}
        .panorama img {width: 100%}
        .panorama::after {background: linear-gradient(0deg,#100e0ce0,transparent 40%)}
        .intro {flex-direction: row; align-items: center; font: 500 48px var(--serif)}
    """)
    for key, label in [("street","晴日红楼"), ("snow","教三初雪"), ("night","广场星夜")]:
        page.evaluate("""async ([key, label]) => {
            const image = document.querySelector(".panorama img");
            image.src = key + ".jpg";
            document.querySelector(".intro").innerHTML = label + "<span>↗</span>";
            await image.decode();
        }""", [key, label])
        page.screenshot(path=docs / f"start-{key}.jpg", quality=92)
    browser.close()
