"""Smoke-test the published files without contacting GitHub Pages."""
from functools import partial
from io import BytesIO
import wave
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread

from playwright.sync_api import sync_playwright


# Substitute a short local fixture to verify browser playback without a music service.
fixture = BytesIO()
with wave.open(fixture, "wb") as samples:
    samples.setparams((1, 2, 16000, 0, "NONE", ""))
    samples.writeframes(bytes(32000 * 8))

docs = Path(__file__).resolve().parents[1] / "docs"
handler = partial(SimpleHTTPRequestHandler, directory=str(docs))
with ThreadingHTTPServer(("127.0.0.1", 0), handler) as server, sync_playwright() as w:
    Thread(target=server.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{server.server_port}/"
    browser = w.chromium.launch(channel="chrome", args=["--enable-unsafe-swiftshader"])
    errors = []
    for campus, key, name, weather in [
        ("sha", "gate", "西门", "晨光"),
        ("sha", "library", "图书馆", "雨天"),
        ("sha", "snow", "鸿雁路", "雪天"),
        ("sha", "night", "景观湖", "银河夜"),
        ("xitu", "gate", "西门", "傍晚"),
        ("xitu", "street", "红楼商业街", "晴天"),
        ("xitu", "snow", "教三楼", "雪天"),
        ("xitu", "night", "时光广场", "银河夜"),
    ]:
        mobile = key == "night"
        size = {"width": 390, "height": 844} if mobile else {"width": 1280, "height": 800}
        page = browser.new_page(viewport=size, has_touch=mobile)
        page.route("https://music.163.com/song/media/outer/**",
                   lambda route: route.fulfill(content_type="audio/wav", body=fixture.getvalue()))
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.goto(url)
        page.click("#" + campus)
        page.wait_for_selector(".reel")
        page.evaluate("localStorage.setItem('bupt.weather', '1')")
        page.click("#guide")
        assert page.is_visible("dialog")
        page.keyboard.press("Escape")
        page.click(f'[data-place="{name}"]')
        assert name in page.inner_text(".enter")
        assert page.get_attribute(".enter", "href").endswith("?style=classic&scene=" + key)
        assert page.get_attribute(".real", "href").endswith("?scene="+key+"&style=real")
        real = key in ("street", "night")
        page.click(".real" if real else ".enter")
        page.wait_for_selector("#loading", state="detached", timeout=60000)
        page.wait_for_function("document.querySelector('#hint').textContent.length > 0")
        page.wait_for_function("document.getElementById('qing').currentTime > 0")
        assert page.locator("#qing").evaluate("a => a.loop && !a.paused")
        page.keyboard.press("b")
        assert page.locator("#qing").evaluate("a => a.paused")
        page.keyboard.press("b")
        page.wait_for_function("!document.getElementById('qing').paused")
        assert weather in page.inner_text("#sun")
        assert name in page.inner_text("#hint")
        assert page.evaluate("localStorage.getItem('bupt.weather')") == "1"
        assert page.is_visible("#forward") == mobile
        print(key, page.inner_text("#hint"), flush=True)
        assert page.locator("input[value=real]").is_checked() == real
        before = page.inner_text("#hint")
        page.keyboard.press("r")
        assert page.locator("input[value=real]").is_checked() != real
        assert page.inner_text("#hint") == before and weather in page.inner_text("#sun")
        page.click("#settings")
        page.click("input[value=real]")
        page.fill("#musicVolume", "23")
        assert page.locator("#qing").evaluate("a => a.volume === .23 && !a.paused")
        page.click("#done")
        assert page.locator("input[value=real]").is_checked()
        assert page.locator("#menu button").count() == (31 if campus=="sha" else 111)
        if mobile:
            old = page.inner_text("#hint")
            button = page.locator("#forward")
            button.hover()
            page.mouse.down()
            page.wait_for_function("old => document.querySelector('#hint').textContent !== old", arg=old)
            page.mouse.up()
        page.click("nav a")
        page.wait_for_selector("#sha")
        page.close()
    browser.close()
    server.shutdown()
    assert not errors, errors
