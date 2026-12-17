"""Build the offline edition by default and the GitHub Pages edition with --site."""
import argparse
import base64
import json
from pathlib import Path
import subprocess


root = Path(__file__).resolve().parent
out = root.parent / "outputs" / "v7"
site = root.parent / "docs"
out.mkdir(parents=True, exist_ok=True)
packed = site / "campus7.bin"
parser = argparse.ArgumentParser()
mode = parser.add_mutually_exclusive_group()
mode.add_argument("--site", action="store_true")
mode.add_argument("--qing", type=Path, help="Embed a local MP3 of 清 in the offline edition only")
parser.add_argument("--shahe", action="store_true", help="Use the Shahe campus geometry and routes")
args = parser.parse_args()
shahe = args.shahe
if shahe:
    packed = site / "shahe8.bin"
    config = json.loads((root / "shahe8.json").read_text(encoding="utf8"))
    assert not args.qing, "Embedded audio is only used for private Xitucheng builds"
online = args.site
subprocess.run(["node", "-e", """
require("esbuild").buildSync({
    alias:process.argv[1]==="shahe"?{"plants-data":"./shahe-plants.json"}:{"plants-data":"./plants7.json"},
    entryPoints:["game6.js"], bundle:true, minify:true, outfile:"play6.js"
})
""", "shahe" if shahe else "xitu"], cwd=root, check=True)
text = (root / "game6.html").read_text(encoding="utf8")
if args.qing:
    data = base64.b64encode(args.qing.read_bytes()).decode("ascii")
    text = text.replace("<!-- audio -->", '<audio id="qing" loop preload="metadata" src="data:audio/mpeg;base64,' + data + '"></audio>')
    text = text.replace("<title>北邮漫游 · 西土城</title>", "<title>北邮之夏 · 清 ｜ 西土城漫游</title>")
for key, file in [("player", "player.html"), ("music-settings", "music-settings.html")]:
    text = text.replace(f"<!-- {key} -->", (root / file).read_text(encoding="utf8"))
player = (site / "music.js").read_text(encoding="utf8")
text = text.replace("<!-- soundtrack -->", "<script>" + player + "</script>")
trees = [(x,-z) for k,x,_,z,*_ in json.loads((root / ("shahe-plants.json" if shahe else "plants7.json")).read_text()) if k<2]
circles = [[round(x,2),round(-y,2),.38] for x,y in trees]
for d in [] if shahe else [-10.15,-5.15,5.15,10.15]:
    for y in (0,3):
        circles.append([-232+.039*d+y,191.05+.999*d-.039*y,1.0])
text = text.replace("@CIRCLES@",json.dumps(circles))
if shahe:
    keys = dict(POLYS="polys", NAMES="names", ROUTES="routes", JETS="jets", INDEX="records")
    for key, field in keys.items():
        text = text.replace("@"+key+"@", json.dumps(config.pop(field), ensure_ascii=False))
    text = text.replace("window.routes=", "window.shahe="+json.dumps(config, ensure_ascii=False)+";window.routes=")
    text = text.replace("音乐喷泉","景观湖喷泉").replace("控制未来学习大楼前的喷泉水柱","切换两片湖面的喷泉，雪天暂停")
for key, file in [
    ("ROUTES","routes6.json"), ("INDEX","index4.json"), ("JETS","jets3.json"),
    ("POLYS","collision4.json"), ("NAMES","labels4.json"), ("SOURCE","play6.js"),
    ("LICENSE","three-LICENSE.txt")
]:
    if "@"+key+"@" not in text: continue
    content = (root/file).read_text(encoding="utf8").replace("</script","<\\/script")
    text = text.replace("@"+key+"@", content)

def campus_page(text):
    if not shahe:
        return text
    return (text.replace("西土城", "沙河").replace("campus7.bin","shahe8.bin")
            .replace("从西门走到教三","从西门走到景观湖").replace("111 个地点","31 个地点")
            .replace("晴雨、飘雪、晚霞与星空","晨光、晴雨、飘雪、晚霞与星空"))
if online:
    # Serve the compressed mesh separately. The JS runs only after decompression.
    text = text.replace('<title>北邮漫游 · 西土城</title>', '''<title>北邮之夏 · BUPT Summer | 西土城校区 3D 漫游</title>
<link rel="icon" type="image/svg+xml" href="./icon.svg">
<meta name="description" content="从西门走到教三，逛一逛北京邮电大学西土城校区。探索 111 个地点，在晴雨、飘雪、晚霞与星空之间切换。">
<meta property="og:title" content="北邮之夏 · BUPT Summer">
<meta property="og:type" content="website">
<meta property="og:url" content="https://li-guoyu-bupt.github.io/BUPT-Summer/">
<meta property="og:description" content="从西门走到教三，在浏览器里重游北京邮电大学西土城校区。">
<meta property="og:image" content="https://li-guoyu-bupt.github.io/BUPT-Summer/cover.jpg">
<meta name="twitter:card" content="summary_large_image">''')
    loader = (root/"loader.html").read_text(encoding="utf8")
    text = text.replace('<script type="application/octet-stream" id=asset>@DATA@</script><script>', loader)
    text = text.replace('</script></html>', '</script><script>startCampus()</script></html>')
    (site / ("shahe.html" if shahe else "walk.html")).write_text(campus_page(text),encoding="utf8")
    (site / ".nojekyll").touch()
else:
    asset = base64.b64encode(packed.read_bytes()).decode()
    text = campus_page(text).replace('<nav>', '<nav><a style="color:inherit;text-decoration:none;padding:12px" aria-label="切换校区" href="index.html">←</a>')
    (out / ("北邮漫游-沙河.html" if shahe else "北邮漫游-清.html" if args.qing else "北邮漫游.html")).write_text(text.replace("@DATA@",asset),encoding="utf8")
