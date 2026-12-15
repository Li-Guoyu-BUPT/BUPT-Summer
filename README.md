<p align="center"><a href="https://li-guoyu-bupt.github.io/BUPT-Summer/"><img width="100%" alt="北邮之夏 · BUPT Summer | 北京邮电大学西土城校区" src="docs/cover.jpg"></a></p>

<div align="center">

**[▶ 在线漫游](https://li-guoyu-bupt.github.io/BUPT-Summer/)**　 ·　 **[↓ 下载离线版](https://github.com/Li-Guoyu-BUPT/BUPT-Summer/releases/latest)**　 ·　 [校园纠错](https://github.com/Li-Guoyu-BUPT/BUPT-Summer/issues/new?template=campus.md)　 ·　 [English](docs/README.en.md)

</div>

## 在浏览器里，走一遍北邮

**北邮之夏** 是一个由校园爱好者制作的北京邮电大学西土城校区 3D 漫游项目。我们结合公开地图、校园照片和在校反馈，重建教学楼、宿舍、运动场和连接它们的小路。希望新生能提前熟悉校园，毕业生也能再走一次从西门到教三的路。

从西门走进校园，沿摩斯电码路穿过树荫。下雨时，路过的同学会撑起伞。傍晚到校训石旁看晚霞，入夜去时光广场，按 **G** 抬头看银河。

<p align="center"><img width="100%" alt="实机录制 · 雨天走过西门，傍晚经过校训石" src="docs/CampusLife.webp"></p>

| 111 个地点条目 | 5 种天气与时段 | 4 档校园人流 |
| :--- | :--- | :--- |
| 输入楼名、简称或地标，跳转到附近并查看建模依据。 | 在晴天、雨天、雪天、傍晚和银河夜之间自由切换。 | 从独自散步到 440 名虚拟学生在校园里走动。 |

## 开始漫游

[打开在线版](https://li-guoyu-bupt.github.io/BUPT-Summer/)，推荐使用支持 WebGL 2 的桌面 Chrome 或 Edge。首次载入需下载约 10 MB 的模型数据。也可以[下载试玩包](https://github.com/Li-Guoyu-BUPT/BUPT-Summer/releases/latest/download/BUPT-Summer-v6-play.zip)，解压后双击 **北邮漫游.html**，无需安装或联网。

| 操作 | 按键 |
| --- | --- |
| 行走 / 加速 | W A S D / Shift |
| 环视 / 调整远近 | 拖动鼠标 / 滚轮 |
| 晴天、雨天、雪天、傍晚、银河夜 | 1 至 5 |
| 仰望天空 / 恢复视角 | G |
| 切换全景 / 隐藏界面 | M / H |

**地点** 支持在 111 个地点条目中搜索和跳转。试试“教三楼”“红楼商业街”“体育馆侧梯”和“音乐喷泉”。

**设置** 里可切换人流、音乐喷泉和高清画面。默认选择日常人流，喷泉和高清关闭。开启喷泉后，跳转到“音乐喷泉”近看水柱。允许本地存储时会保留偏好。

| 雪中的教三楼 | 时光广场的夜空 |
| --- | --- |
| ![教三](docs/snow.jpg) | ![时光广场](docs/night.jpg) |
| **红楼商业街** | **漫游设置** |
| ![红楼](docs/street.jpg) | ![设置](docs/settings.jpg) |

## 这座校园是怎么做的

我们用 OpenStreetMap 整理建筑轮廓和道路，结合[实景记录](docs/evidence.md)，在 Blender 中生成建筑、室外台阶和植被，导出 glTF 场景。Three.js 负责实时渲染，着色器模拟湿路、涟漪、屋顶积雪和星空。

学生会在路口选路、在尽头折返、偶尔停步，遇到玩家会尝试让行。方向、速度、发型、衣着和背包由固定随机种子生成。全校模拟人数可选 0、96、242 或 440 人。近景使用实例化网格绘制人物，远处的学生不绘制，切到全景时继续模拟路线。

路网来自校内道路与步道中心线。构建时剔除建筑、树干和西门立柱周围的区域。路线测试以最高人流模拟 60 秒，每秒抽查一次所有学生的位置。路口避让是简化规则，拥挤时仍可能短暂重叠。模拟人流不代表真实学生行程。

![夕阳下的林荫道](docs/avenue.jpg)

## 本地构建

在项目根目录执行。构建需要 Node.js、npm 和 Python 3，可使用 Windows 环境。项目包含预生成的校园 GLB 和路线数据，构建漫游无需启动 Blender。

~~~sh
npm ci --prefix work
npm test --prefix work
npm run build --prefix work
~~~

用浏览器打开 `outputs/v6/北邮漫游.html`。在 Windows 上可选运行 `./work/launcher6.ps1` 生成未签名的启动器。启动器将内嵌网页解压到临时目录，再调用系统浏览器。

| 文件 | 用途 |
| --- | --- |
| [game6.html](work/game6.html) · [game6.js](work/game6.js) | 界面、视角、天气、喷泉与碰撞 |
| [routes6.py](work/routes6.py) · [students6.js](work/students6.js) | 可行走路网、选路和步态 |
| [checkroutes.mjs](work/checkroutes.mjs) · [test6.py](work/test6.py) | 路线回归和浏览器交互测试 |
| [build4.py](work/build4.py) · [模型重建](docs/build.md) | 生成 V6 沿用的校园场景 |
| [loop6.py](work/loop6.py) | 录制本页实机动图 |

## 地图与授权

这是个人制作的校园室外场景，未获校方认证。建筑高度、部分立面和台阶尺寸仍有估计。银河、路灯效果与天气为艺术化表达。请勿将模型用于导航或测绘。

地图数据 © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright)，源自 [Geofabrik 北京提取数据](https://download.geofabrik.de/asia/china/beijing.html)，地图和衍生数据库遵循 ODbL 1.0。Esri World Imagery 仅供目视参考。外部实拍照片、视频和字体文件未随包分发。[Three.js 采用 MIT 许可](work/three-LICENSE.txt)。原创代码与美术尚未指定对外许可。
