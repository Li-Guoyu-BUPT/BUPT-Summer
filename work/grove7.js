import * as T from "three";
import { mergeGeometries } from "three/addons/utils/BufferGeometryUtils.js";
import plants from "plants-data";

export function grove(scene, camera) {
  let seed = 667;
  const random = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  const V = T.Vector3;
  const c = document.createElement("canvas");
  c.width = c.height = 512;
  const ctx = c.getContext("2d");
  function twig(x, y, L, a, n) {
    let X = x + L * Math.sin(a),
      Y = y - L * Math.cos(a);
    ctx.strokeStyle = "#6f6342";
    ctx.lineWidth = n * 1.35 + 1;
    ctx.beginPath();
    ctx.moveTo(x, y);
    ctx.lineTo(X, Y);
    ctx.stroke();
    for (let j = 1; j <= 7; j++) {
      let f = j / 7,
        b = a + (j % 2 ? -1 : 1) * (0.45 + random() * 0.7);
      let u = x + (X - x) * f,
        v = y + (Y - y) * f;
      if (n > 0) twig(u, v, L * (0.45 + random() * 0.28), b, n - 1);
      else {
        ctx.save();
        ctx.translate(u, v);
        ctx.rotate(b);
        const k = 125 + Math.floor(130 * random());
        ctx.fillStyle = "rgb(" + [k, k, k * 0.89].join(",") + ")";
        ctx.beginPath();
        ctx.moveTo(0, 0);
        ctx.quadraticCurveTo(-14, -10, 0, -30);
        ctx.quadraticCurveTo(15, -12, 0, 0);
        ctx.fill();
        ctx.restore();
      }
    }
  }
  for (let j = -1; j <= 1; j++) twig(256, 509, 228, j * 0.56, 2);
  const leaf = new T.CanvasTexture(c);
  leaf.anisotropy = 2;
  const bark = new T.MeshLambertMaterial({ vertexColors: true });
  const crown = new T.MeshLambertMaterial({
    map: leaf,
    alphaTest: 0.37,
    side: T.DoubleSide,
    vertexColors: true,
  });
  const groups = [];
  function model(kind, far) {
    let wood = [],
      verts = [],
      normals = [],
      uv = [],
      indices = [],
      colors = [];
    function limb(p, q, r, s, hex) {
      const g = new T.CylinderGeometry(
        s,
        r,
        p.distanceTo(q),
        far ? 4 : 7,
        1,
        true,
      );
      g.applyQuaternion(
        new T.Quaternion().setFromUnitVectors(
          new V(0, 1, 0),
          q.clone().sub(p).normalize(),
        ),
      );
      g.translate(...p.clone().lerp(q, 0.5).toArray());
      const rgb = new T.Color(hex).toArray();
      g.setAttribute(
        "color",
        new T.Float32BufferAttribute(
          Array(g.attributes.position.count).fill(rgb).flat(),
          3,
        ),
      );
      wood.push(g);
    }
    const pine = kind === 1,
      tree = kind < 2;
    if (tree) {
      limb(new V(), new V(0, 1.42, 0), 0.225, 0.168, 0xd6d2bb);
      limb(new V(0, 1.42, 0), new V(0, 9.1, 0), 0.168, 0.026, 0x66503a);
    }
    const count = tree ? (far ? 12 : pine ? 28 : 17) : kind === 2 ? 9 : 4;
    for (let j = 0; j < count; j++) {
      const a = j * 2.39996,
        f = j / count;
      const L = tree
        ? (pine
            ? 3.4 * (1 - f)
            : 0.82 + 2.35 * Math.sin((0.18 + f * 0.82) * Math.PI)) *
          (0.8 + 0.35 * random())
        : 0;
      const p = new V(0, tree ? 3 + f * 5.7 : 0, 0),
        q = new V(
          L * Math.cos(a),
          tree ? p.y + (pine ? 0.1 : 1.5) : 0,
          L * Math.sin(a),
        );
      if (tree && !far) limb(p, q, 0.088 - f * 0.045, 0.017, 0x604c39);
      for (let i = 0; i < (tree ? (far ? 2 : 6) : 1); i++) {
        const ang = a + i * 2.4;
        const root = p.clone().lerp(q, tree ? 0.28 + 0.79 * random() : 1);
        const sz = tree
          ? (far ? 4.8 : 2.68) *
            (pine ? 1 - f * 0.45 : 1) *
            (0.8 + random() * 0.4)
          : kind === 2
            ? 0.91
            : 0.32;
        const up = new V(
          Math.cos(ang),
          pine ? 0.33 : kind === 3 ? 1.4 : 0.55 + random(),
          Math.sin(ang),
        )
          .normalize()
          .multiplyScalar(sz);
        const across = new V(-Math.sin(ang), 0, Math.cos(ang)).multiplyScalar(
          sz * 0.66,
        );
        const start = verts.length / 3;
        const color = new T.Color(
          [0x829d42, 0x406743, 0x67863b, 0x91a44e][kind],
        ).multiplyScalar(0.62 + f * 0.39 + 0.33 * random());
        for (const [s, t] of [
          [-1, 0],
          [1, 0],
          [1, 1],
          [-1, 1],
        ]) {
          verts.push(
            ...root
              .clone()
              .addScaledVector(across, s)
              .addScaledVector(up, t)
              .toArray(),
          );
          normals.push(
            ...new V(0.5 * Math.cos(a), 1, 0.5 * Math.sin(a))
              .normalize()
              .toArray(),
          );
          colors.push(...color.toArray());
          uv.push((s + 1) / 2, t);
        }
        indices.push(start, start + 1, start + 2, start, start + 2, start + 3);
      }
    }
    const geo = new T.BufferGeometry();
    for (const [key, array, n] of [
      ["position", verts, 3],
      ["normal", normals, 3],
      ["color", colors, 3],
      ["uv", uv, 2],
    ])
      geo.setAttribute(key, new T.Float32BufferAttribute(array, n));
    geo.setIndex(indices);
    return wood.length
      ? [
          [mergeGeometries(wood), bark],
          [geo, crown],
        ]
      : [[geo, crown]];
  }
  const matrix = new T.Object3D();
  for (let kind = 0; kind < 4; kind++) {
    const rows = plants.filter((p) => p[0] === kind);
    for (const far of kind < 2 ? [false, true] : [false]) {
      const list = model(kind, far).map(([geo, mat]) => {
        const o = new T.InstancedMesh(geo, mat, rows.length);
        o.frustumCulled = false;
        o.castShadow = !far && kind < 3;
        o.receiveShadow = true;
        scene.add(o);
        return o;
      });
      const transforms = rows.map(([, x, y, z, w, h, rot]) => {
        matrix.position.set(x, y, z);
        matrix.rotation.y = rot;
        matrix.scale.set(w, h, w);
        matrix.updateMatrix();
        return matrix.matrix.clone();
      });
      groups.push({ list, transforms, far, kind });
    }
  }
  const onLawn = new WeakSet();
  const boundary = window.shahe?.lawn;
  if (boundary) {
    for (const { transforms } of groups) {
      for (const m of transforms) {
        const x = m.elements[12], z = m.elements[14];
        let inside = false;
        for (let j = 1; j < boundary.length; j++) {
          const [a,b] = boundary[j-1], [c,d] = boundary[j];
          if ((b > z) !== (d > z) && x < a + (z-b)*(c-a)/(d-b)) inside = !inside;
        }
        if (inside) onLawn.add(m);
      }
    }
  }
  const last = new V(Infinity, 0, 0);
  return (mode, over) => {
    crown.color.set(mode === 2 ? 0xd9ebff : 0xffffff);
    crown.emissive.set(mode === 2 ? 0x708091 : 0x000000);
    if (last.distanceToSquared(camera.position) < 4) return;
    last.copy(camera.position);
    for (const { list, transforms, far, kind } of groups) {
      let n = 0;
      for (const m of transforms) {
        if (over && window.shahe && !onLawn.has(m)) continue;
        const a = m.elements,
          d = (a[12] - last.x) ** 2 + (a[14] - last.z) ** 2 + last.y ** 2;
        if (
          kind >= 2
            ? d > (kind === 2 ? 135 : 65) ** 2
            : far !== d > 110 ** 2 || (!over && d > 550 ** 2)
        )
          continue;
        for (const o of list) o.setMatrixAt(n, m);
        n++;
      }
      for (const o of list) {
        o.count = n;
        o.instanceMatrix.needsUpdate = true;
      }
    }
  };
}
