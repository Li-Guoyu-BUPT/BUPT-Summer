# 模型与测试

## 双校区

入口为 `docs/index.html`。用 `?campus=xitucheng` 或 `?campus=shahe` 可跳过校区选择。进入漫游才加载所选校区的网格。西土城仍使用 `walk.html`。沙河使用 `shahe.html`，支持 `scene=gate`、`library`、`snow`、`night`、`field` 和 `hall`，可搭配 `style=real`。

沙河由 `docs/shahe8.bin`、`work/shahe-plants.json` 和 `work/shahe8.json` 组成。后者包含校界、障碍物、路网、栈道、传送点和喷泉位置。平面坐标以米为单位，对应 Blender 的 X 和负 Y。小地图按校园主轴绘制。楼梯和部分台地按三角面取高，未实现楼内或全部多层连廊。贴图和天气由两校区共用的实时着色器生成。图集使用单独的 Cycles 渲染。

若需重新导出沙河模型，在仓库根目录执行下列命令，替换为下载的工程路径。

~~~sh
blender -b Shahe-Atmosphere.blend --python-exit-code 3 -P work/export7.py -- --shahe
~~~

## 在线版

`docs/music.js` 负责首页与校园内的音乐播放。修改后运行下方构建命令同步到漫游页与离线包。默认仅引用在线曲目。需要本地配乐时，用 `python -X utf8 work/game6.py --qing 本地音乐路径.mp3` 将个人使用的音源嵌入本地 HTML。该选项不能与 `--site` 同时使用。

西土城的两种画风共用压缩模型 `docs/campus7.bin`、植被 `work/plants7.json` 与材质 `work/materials7.json`。构建网页和离线包无需安装 Blender。

~~~sh
npm ci --prefix work
npm test --prefix work
npm run build --prefix work
npm run site --prefix work
python -m http.server 8000 --directory docs
~~~

在线版由 docs 目录提供，在浏览器访问 http://localhost:8000/ 即可预览。离线版直接打开 outputs/v7/portable/北邮漫游.html。

首页是手写的 `docs/index.html` 和 `docs/summer.css`。在线构建会更新 `docs/walk.html` 和 `docs/shahe.html`，请在 `work/game6.html`、`work/loader.html` 和 `work/game6.js` 修改漫游界面。直接打开 `/walk.html` 会从西门开始，沿用上次保存的天气。链接参数 `?scene=gate`、`street`、`snow`、`night` 可指定起点与天气。

附加参数 `&style=real` 或 `&style=classic` 可指定画风。没有指定画风时会读取本地设置。

## V7 模型与材质

仓库提供可直接运行的压缩 GLB 与实时材质。V7 的离线 Blender 工程体积较大，未包含在仓库。维护者如有对应的 BUPT-Day.blend 工程，可用 Blender 4.5 执行下列命令重新导出，并重算人行路线。

~~~sh
blender -b BUPT-Day.blend --python-exit-code 3 -P work/export7.py
python -X utf8 work/routes6.py
~~~

导出器将三角形按面积排序，保留玻璃、金属、沥青和石材等表面编号。切换画风只更新着色器和光照参数。漫游时，树木与建筑根据镜头距离分级显示。碰撞仍以校园平面轮廓和台阶表面为主，部分小型栏杆不能阻挡角色。

## 素材

[Poly Haven CC0](https://polyhaven.com/license) 素材经色调映射与通道压缩后嵌入游戏。可选运行 `python work/textures7.py 素材目录`，需 NumPy 和 OpenCV。目录根部放同名 .hdr，pbr 子目录放同名 _Diffuse.jpg。

- [kloofendal_48d_partly_cloudy_puresky](https://polyhaven.com/a/kloofendal_48d_partly_cloudy_puresky) 与 [evening_road_01_puresky](https://polyhaven.com/a/evening_road_01_puresky)
- [concrete_floor_03](https://polyhaven.com/a/concrete_floor_03)、[asphalt_02](https://polyhaven.com/a/asphalt_02)、[leafy_grass](https://polyhaven.com/a/leafy_grass)

## 旧版场景重建

以下步骤保留作历史参考，不能生成 V7 的新增建筑细节。

V6 的天气、人流与设置在浏览器中运行。静态 GLB 和 Blender 工程沿用第四版的场景管线。以下是可选的模型重建步骤，会覆盖生成文件。先保存手工修改，再从项目根目录执行。建议在 Windows x64、Python 3.13 的独立虚拟环境中安装依赖。默认字体读取系统楷体，可用 BUPT_FONT 指向本地中文 TTF。

~~~powershell
python -m pip install -r requirements.txt
python -X utf8 work/index4.py
python -X utf8 work/build4.py
python -X utf8 work/gallery4.py
python -X utf8 work/mkmap4.py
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
