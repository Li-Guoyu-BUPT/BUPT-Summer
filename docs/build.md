# 模型与测试

## 在线版

仓库包含压缩模型 docs/campus.bin。常规构建会解压到 outputs/v6/campus.glb。若已生成新的 GLB，请把它放在这个位置再构建。

~~~sh
npm ci --prefix work
npm test --prefix work
npm run build --prefix work
npm run site --prefix work
python -m http.server 8000 --directory docs
~~~

在线版由 docs 目录提供，在浏览器访问 http://localhost:8000/ 即可预览。离线版直接打开 outputs/v6/北邮漫游.html。

首页是手写的 `docs/index.html` 和 `docs/summer.css`。在线构建会更新 `docs/walk.html` 和 `docs/campus.bin`，请在 `work/game6.html`、`work/loader.html` 和 `work/game6.js` 修改漫游界面。直接打开 `/walk.html` 会从西门开始，沿用上次保存的天气。链接参数 `?scene=gate`、`street`、`snow`、`night` 可指定起点与天气。

## 重建场景

V6 的天气、人流与设置在浏览器中运行。静态 GLB 和 Blender 工程沿用第四版的场景管线。以下是可选的模型重建步骤，会覆盖生成文件。先保存手工修改，再从项目根目录执行。建议在 Windows x64、Python 3.13 的独立虚拟环境中安装依赖。默认字体读取系统楷体，可用 BUPT_FONT 指向本地中文 TTF。

~~~powershell
python -m pip install -r requirements.txt
python -X utf8 work/index4.py
python -X utf8 work/build4.py
python -X utf8 work/gallery4.py
python -X utf8 work/mkmap4.py
Copy-Item outputs/v4/campus.glb outputs/v6/campus.glb
python -X utf8 work/routes6.py
npm ci --prefix work
npm test --prefix work
npm run build --prefix work
~~~

Blender 工程、渲染图及地点核对页面生成到 outputs/v4。站点跳转、建筑标注与碰撞轮廓依赖地图数组顺序，替换数据前请核对索引。

## 浏览器验证

安装桌面 Chrome 和下列 Python 依赖后，执行交互测试。录制和截图脚本可选。

~~~sh
python -m pip install playwright pillow
python -X utf8 work/test6.py
python -X utf8 work/test_site.py
python -X utf8 work/cover.py
python -X utf8 work/gallery6.py
python -X utf8 work/loop6.py
~~~

测试覆盖天气切换、喷泉设置、密度保存、恢复默认和跳转。路线抽样独立于浏览器，无法发现所有与街边小物体、细小台阶或人物之间的短暂重叠。

`test_site.py` 启动临时本地服务器，逐个验证首页入口、地点、天气和返回首页。可选的 `cover.py` 使用本机字体和 Chrome 渲染 README 封面及场景链接图。
