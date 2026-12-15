# BUPT Summer

[Walk through campus](https://li-guoyu-bupt.github.io/BUPT-Summer/) · [Download the offline edition](https://github.com/Li-Guoyu-BUPT/BUPT-Summer/releases/latest) · [中文](../README.md)

![BUPT Summer at the west gate](cover.jpg)

BUPT Summer is an unofficial, third-person tour of the Xitucheng campus of Beijing University of Posts and Telecommunications. We combine public map data, reference photographs and community feedback to reconstruct outdoor spaces in Blender and bring them to the browser with Three.js.

Start at the west gate. Follow the tree-lined avenue to the fountain, or jump to one of 111 entries in the location menu. Virtual students choose paths at junctions and carry umbrellas when it rains. The game interface is in Chinese.

![Students walking through the campus](CampusLife.webp)

## Controls

Use **WASD** to walk, **Shift** to run, drag to look around and scroll to zoom. Press **1–5** to switch between sunshine, rain, snow, sunset and a starry night. Press **G** to look up, **M** for an aerial view and **H** to hide the interface. Under **设置** you can change crowd density, enable the fountain and turn on high resolution.

## Build

From the repository root, with Node.js, npm and Python 3 installed, run the commands below. Open `outputs/v6/北邮漫游.html` in a desktop browser with WebGL 2 enabled.

~~~sh
npm ci --prefix work
npm test --prefix work
npm run build --prefix work
~~~

Some building dimensions and facade details are approximate. This is an artistic recreation for exploration, unsuitable for navigation. See the [reference notes](evidence.md) and [contribution guide](../CONTRIBUTING.md).

Map data © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), ODbL 1.0. [Three.js license](../work/three-LICENSE.txt). Original code and artwork have no separate open-source license at this time.
