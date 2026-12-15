"""Build the offline edition by default and the GitHub Pages edition with --site."""
import base64
import gzip
import json
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parent
out = root.parent / "outputs" / "v6"
site = root.parent / "docs"
out.mkdir(parents=True, exist_ok=True)
glb = out / "campus.glb"
packed = site / "campus.bin"
if not glb.exists():
    glb.write_bytes(gzip.decompress(packed.read_bytes()))
online = "--site" in sys.argv
if online:
    packed.write_bytes(gzip.compress(glb.read_bytes(), compresslevel=7, mtime=0))
subprocess.run(["node", "-e", """
require("esbuild").buildSync({
    entryPoints:["game6.js"], bundle:true, minify:true, outfile:"play6.js"
})
"""], cwd=root, check=True)
text = (root / "game6.html").read_text(encoding="utf8")
trees = json.loads((root / "trees4.json").read_text())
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
    (site / "index.html").write_text(text,encoding="utf8")
    (site / ".nojekyll").touch()
else:
    asset = base64.b64encode(glb.read_bytes()).decode()
    (out / "北邮漫游.html").write_text(text.replace("@DATA@",asset),encoding="utf8")
