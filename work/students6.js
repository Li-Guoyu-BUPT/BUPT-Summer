import * as T from "three";
import { RoundedBoxGeometry } from "three/addons/geometries/RoundedBoxGeometry.js";

// Directed lanes on the same centerline graph as the campus paving.
export function campusLife(scene, edges, ground, player, camera) {
  const nodes = new Map(),
    links = [],
    students = [];
  let seed = 661;
  const random = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  const choose = (xs) => xs[Math.floor(random() * xs.length)];
  function node(p) {
    const k = p.join();
    if (!nodes.has(k)) nodes.set(k, { x: p[0], z: p[1], out: [] });
    return nodes.get(k);
  }
  function lane(a, b) {
    let x = b.x - a.x,
      z = b.z - a.z,
      d = Math.hypot(x, z);
    const e = { a, b, d, x: x / d, z: z / d, angle: Math.atan2(-x, -z) };
    a.out.push(e);
    return e;
  }
  let total = 0;
  for (const [pa, pb] of edges) {
    let a = node(pa),
      b = node(pb);
    let f = lane(a, b),
      r = lane(b, a);
    total += f.d;
    links.push({ f, r, end: total });
  }
  const coats = [
    0x265693, 0xf1e8d6, 0xc95640, 0x49817c, 0xebbb59, 0x8995bd, 0x394155,
    0x8b464b, 0xd49ca2, 0xf5f3eb,
  ];
  const trousers = [0x2e3851, 0x43444a, 0x537299, 0x202633, 0xb39670];
  const bags = [0x253246, 0x623f38, 0x718372, 0x385678, 0xe3c494, 0x914632];
  function spawn(e, t) {
    const s = {
      e,
      t,
      phase: random() * 6.28,
      speed: 1.01 + random() * 0.66,
      angle: e.angle,
      side: 0.39 + random() * 0.28,
      wait: 0,
      pace: 1,
      scale: 0.89 + random() * 0.15,
      shirt: choose(coats),
      pants: choose(trousers),
      pack: choose(bags),
      hair: choose([0x251f24, 0x47302b, 0x211e1d]),
      skin: choose([0xf1c0a1, 0xe0ad8d, 0xd59471]),
      style: Math.floor(random() * 4),
      backpack: random() < 0.79,
      umbrella: choose(coats),
    };
    locate(s);
    students.push(s);
  }
  function locate(s) {
    const { e, t } = s;
    // Ease the lateral offset through turns so the path stays continuous.
    const k = T.MathUtils.smoothstep(Math.min(t, e.d - t), 0, 1.4);
    const offset = s.side + (s.yielding || 0) * (0.96 - s.side);
    const right = e.x * offset,
      down = e.z * offset;
    s.x = e.a.x + e.x * t - down * k;
    s.z = e.a.z + e.z * t + right * k;
  }
  // Include the arrival path even at low density.
  for (const [x, z] of globalThis.shahe ? [[-451,-94],[-430,-94],[27,-94],[188,-98],[188,95],[258,-104],[190,0],[89,-187]] : [
    [-240, 191],
    [-234, 191],
    [-224, 190],
    [-216, 188],
    [-15, 180],
    [50, -104],
    [88, 130],
    [-42, 32],
  ]) {
    let best = null,
      t = 0,
      dist = Infinity;
    for (const { f } of links) {
      const u = T.MathUtils.clamp(
        (x - f.a.x) * f.x + (z - f.a.z) * f.z,
        0,
        f.d,
      );
      const delta = Math.hypot(x - f.a.x - u * f.x, z - f.a.z - u * f.z);
      if (delta < dist) {
        best = f;
        t = u;
        dist = delta;
      }
    }
    const forward = students.length % 2 === 1;
    spawn(
      forward ? best : best.b.out.find((l) => l.b === best.a),
      forward ? t : best.d - t,
    );
  }
  const cap = 440;
  while (students.length < cap) {
    const m = random() * total,
      { f, r } = links.find((l) => l.end >= m);
    const e = random() < 0.5 ? f : r,
      t = random() * e.d;
    if (
      students.some(
        (s) => Math.hypot(s.x - e.a.x - e.x * t, s.z - e.a.z - e.z * t) < 2.1,
      )
    )
      continue;
    spawn(e, t);
  }
  function step(s, dt, near) {
    if (s.wait > 0) s.wait -= dt;
    let speed = s.wait > 0 ? 0 : 1;
    const close =
      1 -
      T.MathUtils.smoothstep(
        Math.hypot(s.x - player.x, s.z - player.z),
        1.3,
        3.7,
      );
    s.yielding = T.MathUtils.lerp(s.yielding || 0, close, Math.min(1, dt * 6));
    for (let other of near) {
      if (other === s) continue;
      const dx = other.x - s.x,
        dz = other.z - s.z;
      const e = s.e,
        front = dx * e.x + dz * e.z;
      if (
        front > 0.05 &&
        front < 1.55 &&
        Math.abs(dx * e.z - dz * e.x) < 0.47
      ) {
        if (other.e === e || other === player)
          speed = Math.min(speed, Math.max(0, (front - 0.61) * 1.12));
      }
    }
    s.pace += (speed - s.pace) * Math.min(1, dt * 8);
    const advance = dt * s.pace * s.speed;
    s.phase += advance * 4.7;
    s.t += advance;
    while (s.t >= s.e.d) {
      const old = s.e,
        options = old.b.out.filter((e) => e.b !== old.a);
      s.t -= old.d;
      s.e = choose(options.length ? options : old.b.out);
      if (!options.length || random() < 0.063) s.wait = 0.6 + random() * 2.9;
    }
    locate(s);
    const a = s.e.angle - s.angle;
    s.angle += Math.atan2(Math.sin(a), Math.cos(a)) * Math.min(1, dt * 9);
  }
  // One instanced draw per geometry, with independent clothing colors.
  const mat = new T.MeshStandardMaterial({
    roughness: 0.81,
    side: T.DoubleSide,
  });
  function batch(geo, n) {
    const mesh = new T.InstancedMesh(geo, mat, cap * n);
    mesh.count = 0;
    mesh.frustumCulled = false;
    mesh.castShadow = mesh.receiveShadow = true;
    mesh.instanceMatrix.setUsage(T.DynamicDrawUsage);
    scene.add(mesh);
    return mesh;
  }
  const box = batch(new RoundedBoxGeometry(1, 1, 1, 1, 0.17), 24);
  const sphere = batch(new T.SphereGeometry(0.5, 10, 8), 6);
  const canopy = batch(new T.ConeGeometry(0.74, 0.32, 12, 1, true), 1);
  const root = new T.Object3D(),
    part = new T.Object3D(),
    matrix = new T.Matrix4(),
    color = new T.Color();
  function piece(mesh, c, x, y, z, w, h, d, rx = 0, rz = 0) {
    part.position.set(x, y, z);
    part.scale.set(w, h, d);
    part.rotation.set(rx, 0, rz);
    part.updateMatrix();
    const idx = mesh.count++;
    mesh.setMatrixAt(idx, matrix.multiplyMatrices(root.matrix, part.matrix));
    mesh.setColorAt(idx, color.setHex(c));
  }
  function draw(s, rain, far) {
    root.position.set(s.x, ground(s.x, s.z) + 0.016, s.z);
    root.rotation.y = s.angle;
    root.scale.setScalar(s.scale);
    root.updateMatrix();
    const swing = Math.sin(s.phase) * s.pace,
      top = 0.91 + Math.abs(Math.cos(s.phase)) * 0.029 * s.pace;
    const white = 0xf8f4e9;
    piece(box, s.shirt, 0, top + 0.275, 0, 0.435, 0.57, 0.266);
    piece(sphere, s.skin, 0, top + 0.747, -0.022, 0.29, 0.346, 0.287);
    piece(sphere, s.hair, 0, top + 0.824, 0.017, 0.322, 0.26, 0.319);
    if (s.style === 1)
      piece(sphere, s.hair, 0, top + 0.64, 0.118, 0.33, 0.43, 0.182);
    if (s.style === 2)
      piece(sphere, s.hair, 0, top + 0.67, 0.201, 0.152, 0.36, 0.135, -0.35);
    if (s.backpack) {
      piece(box, s.pack, 0, top + 0.278, 0.18, 0.352, 0.45, 0.161);
      if (!far) {
        piece(box, s.pack, 0, top + 0.2, 0.27, 0.28, 0.166, 0.05);
        piece(box, white, 0, top + 0.366, 0.269, 0.105, 0.04, 0.015);
      }
    }
    if (!far) {
      piece(box, s.skin, 0, top + 0.589, 0, 0.153, 0.17, 0.15);
      piece(box, white, 0, top + 0.509, -0.129, 0.114, 0.064, 0.017);
      if (s.style === 3)
        piece(box, s.pack, 0, top + 0.849, -0.081, 0.34, 0.088, 0.392);
    }
    for (const i of [-1, 1]) {
      const k = swing * i,
        leg = k * 0.405,
        shin = leg - 0.43 * Math.max(0, -i * Math.cos(s.phase)) * s.pace;
      let z = -0.417 * Math.sin(leg),
        y = top - 0.417 * Math.cos(leg);
      const foot = z - 0.404 * Math.sin(shin),
        heel = Math.max(0.078, y - 0.404 * Math.cos(shin));
      piece(
        box,
        s.pants,
        0.103 * i,
        top - 0.204 * Math.cos(leg),
        z * 0.5,
        0.178,
        0.459,
        0.193,
        leg,
      );
      piece(
        box,
        s.pants,
        0.103 * i,
        (y + heel) * 0.5,
        (z + foot) * 0.5,
        0.157,
        0.444,
        0.17,
        shin,
      );
      piece(
        box,
        white,
        0.103 * i,
        heel,
        foot - 0.048,
        0.17,
        0.134,
        0.278,
        shin * 0.45,
      );
      const holding = rain && i === 1,
        arm = holding ? 0.64 : -k * 0.47;
      piece(
        box,
        s.shirt,
        i * 0.258,
        top + 0.326,
        -0.163 * Math.sin(arm),
        0.135,
        0.366,
        0.157,
        arm,
      );
      const a = holding ? 2.16 : arm + 0.28;
      piece(
        box,
        s.skin,
        i * 0.258,
        top + 0.172 - 0.149 * Math.cos(a),
        -0.32 * Math.sin(arm) - 0.149 * Math.sin(a),
        0.104,
        0.321,
        0.117,
        a,
      );
      if (!far) {
        piece(box, s.hair, i * 0.057, top + 0.748, -0.159, 0.021, 0.027, 0.018);
        if (s.backpack)
          piece(box, s.pack, i * 0.151, top + 0.406, -0.129, 0.05, 0.32, 0.039);
      }
    }
    if (rain) {
      piece(box, 0x3a3d48, 0.25, top + 0.734, -0.414, 0.026, 1.02, 0.026);
      piece(canopy, s.umbrella, 0.25, top + 1.17, -0.35, 1, 1, 1);
    }
  }
  const cells = new Map();
  function obscures(s, rain) {
    const x = camera.position.x - player.x,
      z = camera.position.z - player.z;
    const dx = s.x - player.x,
      dz = s.z - player.z,
      l = x * x + z * z;
    const t = T.MathUtils.clamp((dx * x + dz * z) / Math.max(0.01, l), 0, 1);
    if (camera.position.y * t + (1 - t) * (player.y + 1.3) > player.y + 2.6)
      return false;
    return Math.hypot(dx - t * x, dz - t * z) < (rain ? 1.08 : 0.59);
  }
  function update(dt, amount, rain, over) {
    const count = [0, 96, 242, cap][amount];
    cells.clear();
    const key = (s) => Math.floor(s.x / 3) * 8192 + Math.floor(s.z / 3);
    function add(s) {
      const k = key(s);
      if (!cells.has(k)) cells.set(k, []);
      cells.get(k).push(s);
    }
    if (!over) add(player);
    for (let i = 0; i < count; i++) add(students[i]);
    for (const mesh of [box, sphere, canopy]) mesh.count = 0;
    for (let i = 0; i < count; i++) {
      const s = students[i],
        k = key(s),
        near = [];
      for (let u = -1; u <= 1; u++)
        for (let v = -1; v <= 1; v++) {
          const group = cells.get(k + u * 8192 + v);
          if (group) near.push(...group);
        }
      step(s, dt, near);
      const d = Math.hypot(player.x - s.x, player.z - s.z);
      if (!over && d < 105 && (d > 13 || !obscures(s, rain)))
        draw(s, rain, d > 31);
    }
    for (const mesh of [box, sphere, canopy]) {
      mesh.visible = mesh.count > 0;
      if (!mesh.visible) continue;
      for (const attr of [mesh.instanceMatrix, mesh.instanceColor]) {
        attr.clearUpdateRanges();
        attr.addUpdateRange(0, mesh.count * attr.itemSize);
        attr.needsUpdate = true;
      }
    }
  }
  return { update, students };
}
