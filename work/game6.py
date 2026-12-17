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
args = parser.parse_args()
online = args.site
subprocess.run(["node", "-e", """
require("esbuild").buildSync({
    entryPoints:["game6.js"], bundle:true, minify:true, outfile:"play6.js"
})
"""], cwd=root, check=True)
text = (root / "game6.html").read_text(encoding="utf8")
if args.qing:
    data = base64.b64encode(args.qing.read_bytes()).decode("ascii")
    text = text.replace("<!-- audio -->", '<audio id="qing" loop preload="metadata" src="data:audio/mpeg;base64,' + data + '"></audio>')
    text = text.replace("<title>北邮漫游 · 西土城</title>", "<title>北邮之夏 · 清 ｜ 西土城漫游</title>")
for key, file in [("player", "player.html"), ("music-settings", "music-settings.html")]:
    text = text.replace(f"<!-- {key} -->", (root / file).read_text(encoding="utf8"))
player = (site / "music.js").read_text(encoding="utf8")
text = text.replace("<!-- soundtrack -->", "<script>" + player + "</script>")
trees = [(x,-z) for k,x,_,z,*_ in json.loads((root / "plants7.json").read_text()) if k<2]
circles = [[round(x,2),round(-y,2),.38] for x,y in trees]
for d in [-10.15,-5.15,5.15,10.15]:
    for y in (0,3):
        circles.append([-232+.039*d+y,191.05+.999*d-.039*y,1.0])
text = text.replace("@CIRCLES@",json.dumps(circles))
for key, file in [
    ("ROUTES","routes6.json"), ("INDEX","index4.json"), ("JETS","jets3.json"),
    ("POLYS","collision4.json"), ("NAMES","labels4.json"), ("SOURCE","play6.js"),
    ("LICENSE","three-LICENSE.txt")
]:
    content = (root/file).read_text(encoding="utf8").replace("</script","<\\/script")
    text = text.replace("@"+key+"@", content)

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
    (site / "walk.html").write_text(text,encoding="utf8")
    (site / ".nojekyll").touch()
else:
    asset = base64.b64encode(packed.read_bytes()).decode()
    (out / ("北邮漫游-清.html" if args.qing else "北邮漫游.html")).write_text(text.replace("@DATA@",asset),encoding="utf8")
