import { campusLife } from "./students6.js";
import * as T from "three";
import fs from "node:fs";
import assert from "node:assert/strict";
const load = (f) => JSON.parse(fs.readFileSync(new URL(f, import.meta.url)));
const shahe = process.argv.includes("--shahe");
if (shahe) globalThis.shahe=load("shahe8.json");
const [camp, ...buildings] = shahe ? globalThis.shahe.polys : load("collision4.json");
function inside(p, x, z) {
  let hit = false;
  for (let i = 0, j = p.length - 1; i < p.length; j = i++) {
    let [a, b] = p[i],
      [c, d] = p[j];
    if (b > z != d > z && x < ((c - a) * (z - b)) / (d - b) + a) hit = !hit;
  }
  return hit;
}
if (shahe) {
  for (const [name,[x,z]] of Object.entries(globalThis.shahe.quick)) {
    assert(inside(camp,x,z) && !buildings.some(p=>inside(p,x,z)), name);
  }
}
const player = new T.Vector3(-222, 0, 188),
  scene = new T.Scene();
const { students, update } = campusLife(
  scene,
  shahe ? globalThis.shahe.routes : load("routes6.json"),
  () => 0,
  player,
  { position: new T.Vector3(-225, 1.7, 188) },
);
const start = students.map((s) => s.phase);
let bad = 0;
for (let j = 0; j < 1200; j++) {
  update(0.05, 3, false, true);
  if (j % 20 === 0)
    for (const s of students) {
      if (!inside(camp, s.x, s.z) || buildings.some((p) => inside(p, s.x, s.z)))
        bad++;
    }
}
const moved = students.filter((s, i) => s.phase > start[i] + 5).length;
console.log({ bad, moved });
assert.equal(bad, 0);
assert.equal(moved, students.length);
update(0.05, 3, true, false);
assert(
  scene.children.every((m) => m.count > 0 && m.count <= m.instanceMatrix.count),
);
update(0.05, 0, false, false);
assert(scene.children.every((m) => !m.visible));
