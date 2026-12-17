<a href="https://li-guoyu-bupt.github.io/BUPT-Summer/"><img width="100%" alt="BUPT Summer at the west gate · Open the campus tour" src="cover.jpg"></a>

[Walk through campus](https://li-guoyu-bupt.github.io/BUPT-Summer/) · [Download the offline edition](https://github.com/Li-Guoyu-BUPT/BUPT-Summer/releases/latest) · [中文](../README.md)

## From the west gate to Teaching Building 3

BUPT Summer is an unofficial, third-person tour of the Xitucheng and Shahe campuses of Beijing University of Posts and Telecommunications. We combine public map data, reference photographs and community feedback to reconstruct outdoor spaces in Blender and bring them to the browser with Three.js.

Choose [Xitucheng](https://li-guoyu-bupt.github.io/BUPT-Summer/?campus=xitucheng) or [Shahe](https://li-guoyu-bupt.github.io/BUPT-Summer/?campus=shahe) at launch. Shahe has 31 locations and adds sunrise on key 6. The [Shahe gallery](https://li-guoyu-bupt.github.io/BUPT-Summer/shahe/) presents separate Blender renders.

In Xitucheng, start at the [west gate at sunset](https://li-guoyu-bupt.github.io/BUPT-Summer/walk.html?scene=gate). Follow the tree-lined avenue to the fountain, or jump to one of 111 entries in the location menu. Virtual students choose paths at junctions and carry umbrellas when it rains. The game interface is in Chinese.

Choose a starting point below to enter the scene directly.

<p align="center">
  <a href="https://li-guoyu-bupt.github.io/BUPT-Summer/walk.html?scene=street"><img width="32%" alt="Honglou shopping street in sunshine" src="start-street.jpg"></a>
  <a href="https://li-guoyu-bupt.github.io/BUPT-Summer/walk.html?scene=snow"><img width="32%" alt="Teaching Building 3 in the snow" src="start-snow.jpg"></a>
  <a href="https://li-guoyu-bupt.github.io/BUPT-Summer/walk.html?scene=night"><img width="32%" alt="A starry night at Shiguang Square" src="start-night.jpg"></a>
</p>

![Students walking through the campus](CampusLife.webp)

## Controls

The tour attempts to play [清 by 花粥](https://music.163.com/song?id=1358003715) on load. When the browser requires a gesture, start walking or drag to look around. Press **B** to pause or resume. Volume and pause preferences are saved. Music streams from NetEase Cloud Music and requires a connection. The campus itself works offline in the downloadable edition.

Pick a starting point, then select **经典** (Classic) or [**写实漫游** (Realistic)](https://li-guoyu-bupt.github.io/BUPT-Summer/walk.html?scene=gate&style=real). Press **R** or use **设置 → 画面风格** to switch in place. Both modes share the full V7 outdoor campus, movement, weather and students. The real-time shader uses [Poly Haven CC0 skies and textures](build.md#素材) with simplified reflections and foliage. The first visit loads about 20.5 MB of model data. On touch screens, hold **前进** to walk and drag to turn.

Use **WASD** to walk, **Shift** to run, drag to look around and scroll to zoom. Press **1–5** to switch between sunshine, rain, snow, sunset and a starry night. Press **G** to look up, **M** for an aerial view and **H** to hide the interface. Under **设置** you can change crowd density, enable the fountain and turn on high resolution.

## Build

From the repository root, with Node.js, npm and Python 3 installed, run the commands below. Open `outputs/v7/portable/北邮漫游.html` in a desktop browser with WebGL 2 enabled.

~~~sh
npm ci --prefix work
npm test --prefix work
npm run build --prefix work
~~~

Some building dimensions and facade details are approximate. This is an artistic recreation for exploration, unsuitable for navigation. See the [reference notes](evidence.md) and [contribution guide](../CONTRIBUTING.md).

Map data © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), ODbL 1.0. [Three.js license](../work/three-LICENSE.txt). Original code and artwork have no separate open-source license at this time.
