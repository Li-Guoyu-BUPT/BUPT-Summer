"""Assemble the two self-contained game pages and a file:// launcher."""
from pathlib import Path
from shutil import copyfile
from zipfile import ZipFile, ZIP_DEFLATED

base = Path(__file__).resolve().parents[1]
docs = base / "docs"
out = base / "outputs" / "v7"
portable = out / "portable"
portable.mkdir(parents=True, exist_ok=True)
files = []

def include(source, name):
    target = portable / name
    target.parent.mkdir(parents=True, exist_ok=True)
    copyfile(source, target)
    files.append(target)

for name in ("index.html", "summer.css", "gate.jpg", "street.jpg", "night.jpg",
             "snow.jpg", "music.js", "icon.svg"):
    include(docs / name, name)
for item in sorted((docs / "shahe").iterdir()):
    if item.suffix in (".jpg", ".html", ".md"):
        include(item, "shahe/" + item.name)
include(out / "北邮漫游.html", "walk.html")
include(out / "北邮漫游-沙河.html", "shahe.html")
include(docs / "index.html", "北邮漫游.html")
include(base / "work" / "three-LICENSE.txt", "three-LICENSE.txt")
guide = portable / "开始漫游.txt"
guide.write_text("""北邮之夏 · 双校区
请完整解压压缩包，双击「北邮漫游.html」。选择西土城或沙河，选一张风景，再点击经典或写实漫游。使用支持 WebGL 2 的新版 Chrome 或 Edge，开启硬件加速。

WASD 移动，Shift 跑步，鼠标拖动环视，滚轮缩放。数字键 1–5 切换天气与时间，沙河按 6 切到晨光。R 切换画风，M 看全景，G 抬头，H 隐藏界面。点击导航栏返回箭头重新选择校区。

校园和预览影集均可离线打开。配乐《清》由花粥演奏，通过网易云音乐在线播放，可能需要按键或拖动画面后开始播放。按 B 暂停或继续。压缩包不包含录音。
https://music.163.com/song?id=1358003715

个人室外场景，部分楼体和高差为估建。地图数据 © OpenStreetMap contributors，ODbL 1.0。
https://www.openstreetmap.org/copyright
环境和地表素材来自 Poly Haven（CC0）。更多说明见 https://github.com/Li-Guoyu-BUPT/BUPT-Summer
""", encoding="utf-8-sig")
files.append(guide)
zip_path = out / "BUPT-Summer-v8-play.zip"
with ZipFile(zip_path, "w", compression=ZIP_DEFLATED, compresslevel=5) as bundle:
    for source in files:
        bundle.write(source, source.relative_to(portable))
with ZipFile(zip_path) as bundle:
    assert len(set(bundle.namelist())) == len(files) and bundle.testzip() is None
print(zip_path, zip_path.stat().st_size)

