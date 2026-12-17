import { grove } from "./grove7.js";
import materials from "./materials7.json";
import { campusLife } from "./students6.js";
import * as T from "three";
import { GLTFLoader } from "three/addons/loaders/GLTFLoader.js";
import { RoundedBoxGeometry } from "three/addons/geometries/RoundedBoxGeometry.js";
const sha = window.shahe;
const $ = (id) => document.getElementById(id),
  canvas = $("world"),
  scene = new T.Scene(),
  cam = new T.PerspectiveCamera(62, 1, 0.05, 3400),
  r = new T.WebGLRenderer({ canvas, antialias: true }),
  V = T.Vector3,
  pi = Math.PI;
r.shadowMap.enabled = true;
r.shadowMap.type = T.PCFShadowMap;
let high = false,
  night = false,
  over = false,
  theta = pi / 2,
  pitch = 0.045,
  zoom = 4,
  phase = 0,
  blend = 0,
  oy = -1.02,
  oz = sha ? 1140 : 850;
function resize() {
  r.setPixelRatio(high ? Math.max(1.5, Math.min(2, devicePixelRatio)) : 1);
  r.setSize(innerWidth, innerHeight);
  cam.aspect = innerWidth / innerHeight;
  cam.updateProjectionMatrix();
}
window.onresize = resize;
resize();
const hemi = new T.HemisphereLight(0xd1e4ff, 0xffd7b9, 1.49),
  light = new T.DirectionalLight(0xffe6c9, 3.03);
scene.add(light, light.target, hemi);
light.castShadow = true;
const sh = light.shadow;
sh.mapSize.set(2048, 2048);
Object.assign(sh.camera, { near: 1, far: 2200 });
sh.bias = -0.000028;
sh.normalBias = 0.035;
sh.radius = 1.55;
sh.camera.updateProjectionMatrix();
const wx = { mode: { value: 0 }, clockW: { value: 0 }, evening: { value: 0 } };
const maps = new T.TextureLoader();
const loadMap = (url, srgb) => {
  const t = maps.load(url);
  t.wrapS = T.RepeatWrapping;
  if (srgb) t.colorSpace = T.SRGBColorSpace;
  else {
    t.wrapT = T.RepeatWrapping;
    t.anisotropy = 4;
  }
  return { value: t };
};
const finish = {
  realism: { value: 0 },
  skyDay: loadMap(materials.day, true),
  skyLate: loadMap(materials.dusk, true),
  tiles: loadMap(materials.detail, false),
};
Object.assign(wx, finish);
const panorama = `
uniform float realism;
uniform sampler2D skyDay,skyLate,tiles;
vec3 panoramaAt(vec3 d,float m){
  vec2 coord=vec2(.5+atan(d.z,d.x)*.15915494,.5+asin(max(.015,min(1.,d.y)))*.31830989);
  vec3 clr=texture2D(skyDay,coord).rgb;
  if(m==5.)clr=mix(clr,texture2D(skyLate,vec2(1.-coord.x,coord.y)).rgb,.63)*vec3(1.15,.92,.79);
  if(m==3.)clr=texture2D(skyLate,coord).rgb*vec3(.95,.72,.66);
  if(m==1.||m==2.)clr=mix(vec3(.25,.31,.39),vec3(dot(clr,vec3(.27,.59,.14))),.39)*(m==1.?.67:1.37);
  if(m==4.)clr*=vec3(.046,.076,.17);
  return clr;
}`;
const sky = new T.Mesh(
  new T.SphereGeometry(2200, 48, 32),
  new T.ShaderMaterial({
    side: T.BackSide,
    depthWrite: false,
    uniforms: wx,
    vertexShader:
      "varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}",
    fragmentShader:
      panorama +
      `
varying vec3 d;
uniform float mode,clockW,evening;
float rnd(vec2 p){vec3 q=fract(p.xyx*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
float noise(vec2 p){
 vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);
 return mix(mix(rnd(i),rnd(i+vec2(1.,0.)),f.x),mix(rnd(i+vec2(0.,1.)),rnd(i+1.),f.x),f.y);}
float fb(vec2 p){float sum=0.,a=.53;for(int i=0;i<6;i++){sum+=noise(p)*a;p=mat2(1.62,1.21,-1.21,1.62)*p+7.4;a*=.49;}return sum;}
void main(){
 vec3 n=normalize(d);float y=max(0.,n.y),h=pow(y,.52);
 vec3 c;
 if(mode==4.){
  vec2 st=n.xz/(1.+y);
  float arc=dot(n,normalize(vec3(-.39,1.,.52)));
  float b=fb(st*11.),dust=fb(st*36.+b*3.),band=arc+.13*(b-.5);
  float haze=exp(-abs(band)*6.5)*(.2+1.55*b)*smoothstep(.01,.26,y);
  float lane=smoothstep(.008,.065,abs(band+.12*(dust-.5)));
  c=mix(vec3(.069,.088,.17),vec3(.002,.004,.023),smoothstep(0.,.68,h));
  c+=haze*(.24+lane*.86)*mix(vec3(.016,.044,.134),vec3(.18,.078,.155),smoothstep(.27,.8,b))*(.15+1.8*dust*dust);
  c+=vec3(.24,.2,.19)*haze*lane*smoothstep(.54,.85,dust);
  float phaseM=mod(clockW+7.,12.);
  if(phaseM<1.3){
   vec2 dirM=normalize(vec2(.91,-.48));
   vec2 q=st-vec2(-.16,.19)-dirM*phaseM*.68;
   float along=-dot(q,dirM),across=abs(q.x*dirM.y-q.y*dirM.x);
   float fadeM=smoothstep(0.,.19,phaseM)*(1.-smoothstep(.84,1.3,phaseM));
   c+=vec3(.61,.81,1.)*fadeM*(exp(-length(q)*192.)+exp(-across*900.)*smoothstep(-.003,.002,along)*(1.-smoothstep(.0,.24,along)));
  }
  float m=distance(n,normalize(vec3(-.57,.47,-.76)));
  c+=vec3(.34,.49,.79)*(.3*exp(-m*10.)+.66*exp(-m*34.));
  c+=vec3(1.,.97,.86)*(1.-smoothstep(.029,.031,m))*(.86+.28*fb(st*180.));
 }else{
  vec2 uv=n.xz/(.12+y)*2.7+vec2(clockW*.009,0.);
  float f=fb(uv);
  if(mode==1.||mode==2.){
   c=mix(vec3(.53,.61,.67),vec3(.09,.14,.205),h)*(.56+f*.83);
   if(mode==2.)c=c*.69+vec3(.34,.37,.4);
  }else{
   float s=max(dot(n,normalize(vec3(mode==5.?.91:-.69,mode==5.?.27:mix(.87,.15,evening),.82))),0.);
   c=mix(vec3(.8,.88,.96),vec3(.024,.18,.52),h);
   vec3 cloud=vec3(.98,.99,1.);
   if(mode==3.){
    c=mix(vec3(1.,.48,.18),vec3(.67,.19,.245),smoothstep(.0,.28,y));
    c=mix(c,vec3(.059,.043,.2),smoothstep(.13,.81,y));
    cloud=mix(vec3(1.,.46,.184),vec3(.205,.094,.243),smoothstep(.42,.72,f));
    c+=vec3(1.,.41,.09)*pow(s,14.);
   }
   c=mix(c,cloud,smoothstep(.45,.65,f)*smoothstep(.02,.16,y)*.94);
   c+=vec3(1.,.72,.32)*(pow(s,45.)*.56+pow(s,1200.)*1.6+smoothstep(.9994,.9996,s)*4.);
  }
 }
 if(realism>.5&&mode!=4.){
  vec3 photo=panoramaAt(n,mode);
  c=mix(c,photo,smoothstep(-.20,.035,n.y)*(.81+.17*smoothstep(.02,.28,n.y)));
 }
 gl_FragColor=vec4(c,1.);
 #include <colorspace_fragment>
}`,
  }),
);
scene.add(sky);
scene.fog = new T.FogExp2(0xe5f0f6, 0.0028);
const rng = () => T.MathUtils.seededRandom();
T.MathUtils.seededRandom(5247);
function points(n, generate, vertex, fragment, add = false, line = false) {
  const g = new T.BufferGeometry(),
    a = [];
  for (let i = 0; i < n; i++) a.push(...generate(i));
  g.setAttribute("position", new T.Float32BufferAttribute(a, 3));
  const mat = new T.ShaderMaterial({
    uniforms: wx,
    transparent: true,
    depthWrite: false,
    blending: add ? T.AdditiveBlending : T.NormalBlending,
    vertexShader: "uniform float clockW,mode;varying float alpha;\n" + vertex,
    fragmentShader: "varying float alpha;\n" + fragment,
  });
  const p = line ? new T.LineSegments(g, mat) : new T.Points(g, mat);
  p.frustumCulled = false;
  scene.add(p);
  return p;
}
const stars = points(
  20900,
  () => {
    let y = rng(),
      a = rng() * pi * 2,
      l = Math.sqrt(1 - y * y);
    return [l * Math.cos(a), y, l * Math.sin(a)];
  },
  `void main(){
 vec3 p=position;float seed=fract(p.x*1332.6+p.z*1993.);
 float band=exp(-abs(dot(p,normalize(vec3(-.39,1.,.52))))*10.);
 alpha=(.25+.75*seed)*(.78+.22*sin(clockW*1.8+p.z*459.))*smoothstep(.04,.22,p.y)*(.82+band);
 gl_Position=projectionMatrix*viewMatrix*vec4(cameraPosition+p*1900.,1.);
 gl_PointSize=1.8+pow(seed,8.)*3.9+band*.66;
}`,
  `void main(){float t=length(gl_PointCoord-.5);gl_FragColor=vec4(mix(vec3(.59,.8,1.),vec3(1.,.88,.69),step(.62,alpha)),min(1.,alpha*1.66*exp(-t*t*13.)));}`,
  true,
);
const flakes = points(
  6800,
  () => [rng() * 42, rng() * 25, rng() * 42],
  `void main(){
 float seed=fract(position.z*9.37);float t=clockW;
 vec3 p=position+vec3(t*.47+sin(t*1.3+position.y)*.49,-t*(1.23+.82*seed),cos(t+position.x)*.55);
 p=mod(p-cameraPosition+vec3(21.,6.,21.),vec3(42.,25.,42.))-vec3(21.,6.,21.);
 float d=length(p);
 alpha=.92*(1.-smoothstep(13.,21.,d))*smoothstep(.55,1.75,d)*smoothstep(.12,.29,p.y+cameraPosition.y);
 gl_Position=projectionMatrix*viewMatrix*vec4(p+cameraPosition,1.);
 gl_PointSize=clamp((18.+seed*32.)/max(d,1.),1.3,15.);
}`,
  `void main(){float t=length(gl_PointCoord-.5);gl_FragColor=vec4(.98,.995,1.,alpha*(1.-smoothstep(.16,.49,t)));}`,
);
const rain = points(
  5500,
  () => {
    let a = [rng() * 36, rng() * 22, rng() * 36];
    return [...a, ...a];
  },
  `void main(){
 float t=clockW*(.84+.32*fract(position.x*12.));
 vec3 p=position+vec3(t*2.1,-t*17.,-t*.79);
 p=mod(p-cameraPosition+vec3(18.,6.,18.),vec3(36.,22.,36.))-vec3(18.,6.,18.);
 float d=length(p),i=mod(float(gl_VertexID),2.);
 p+=i*vec3(-.052,.43,.02);
 alpha=(.42-.36*i)*(1.-smoothstep(11.,18.,d))*smoothstep(.7,3.,d)*smoothstep(.13,.29,p.y+cameraPosition.y);
 gl_Position=projectionMatrix*viewMatrix*vec4(p+cameraPosition,1.);
}`,
  `void main(){gl_FragColor=vec4(.76,.87,.95,alpha);}`,
  false,
  true,
);
const glowCanvas = document.createElement("canvas");
glowCanvas.width = glowCanvas.height = 128;
const gc = glowCanvas.getContext("2d"),
  gg = gc.createRadialGradient(64, 64, 0, 64, 64, 64);
for (const [k, a] of [
  [0, 1],
  [0.08, 0.93],
  [0.18, 0.35],
  [0.4, 0.12],
  [1, 0],
])
  gg.addColorStop(k, "rgba(255,216,149," + a + ")");
gc.fillStyle = gg;
gc.fillRect(0, 0, 128, 128);
const glare = new T.CanvasTexture(glowCanvas),
  lamps = new T.Group();
scene.add(lamps);
const lampMap = document.createElement("canvas");
lampMap.width = 1536;
lampMap.height = 2304;
const lc = lampMap.getContext("2d");
lc.fillStyle = "black";
lc.fillRect(0, 0, 1536, 2304);
lc.setTransform(sha ? 1.45 : 2.5, 0, 0, 2.5, 768, 800);
const pools = new T.CanvasTexture(lampMap);
pools.flipY = false;
function addLamps(o) {
  const wing = o.name.includes("双翼灯");
  if (sha ? !/道路照明|沿街灯具/.test(o.name) : !wing && !o.name.includes("校园路灯")) return;
  const { position: p, color: c } = o.geometry.attributes;
  const list = [];
  for (let i = 0; i < p.count; i++) {
    let y = p.getY(i);
    if (
      !(sha ? y > 6 && y < 8.2 : wing ? y > 3.49 && y < 4.15 : y > 5.37 && y < 5.45) ||
      c.getX(i) < 0.84 ||
      c.getY(i) < 0.73 ||
      c.getZ(i) < 0.43
    )
      continue;
    const q = new V().fromBufferAttribute(p, i);
    let a = list.find((a) => a.q.distanceToSquared(q) < 4.5);
    if (!a) list.push({ q, n: 1 });
    else a.q.lerp(q, 1 / ++a.n);
  }
  const mat = new T.SpriteMaterial({
    map: glare,
    transparent: true,
    blending: T.AdditiveBlending,
    depthWrite: false,
  });
  for (let { q } of list) {
    const s = new T.Sprite(mat);
    s.position.copy(q);
    s.position.y -= 0.085;
    s.scale.setScalar(3.7);
    lamps.add(s);
    const g = lc.createRadialGradient(q.x, q.z, 0, q.x, q.z, 8);
    g.addColorStop(0, "white");
    g.addColorStop(0.45, "#777");
    g.addColorStop(1, "#0000");
    lc.fillStyle = g;
    lc.fillRect(q.x - 8, q.z - 8, 16, 16);
  }
  pools.needsUpdate = true;
}

const player = new T.Group();
scene.add(player);
function joint(parent, x, y, z) {
  let a = new T.Group();
  parent.add(a);
  a.position.set(x, y, z);
  return a;
}
const body = joint(player, 0, 0.89, 0),
  limbs = [];
function piece(parent, c, x, y, z, w, h, d, round = false) {
  let m = new T.Mesh(
    round
      ? new T.SphereGeometry(0.5, 18, 12)
      : new RoundedBoxGeometry(1, 1, 1, 2, 0.19),
    new T.MeshStandardMaterial({ color: c, roughness: 0.8 }),
  );
  parent.add(m);
  m.position.set(x, y, z);
  m.scale.set(w, h, d);
  m.castShadow = true;
  m.receiveShadow = true;
  return m;
}
const navy = 0x19324a,
  white = 0xfaf7ed,
  skin = 0xd7986a,
  black = 0x201b23,
  blue = 0x235297,
  rust = 0xc55b32;
piece(body, navy, 0, 0.02, 0, 0.34, 0.2, 0.23);
piece(body, white, 0, 0.31, 0, 0.407, 0.54, 0.254);
piece(body, blue, 0, 0.36, 0, 0.421, 0.459, 0.273);
piece(body, skin, 0, 0.607, 0, 0.14, 0.15, 0.14, true);
piece(body, skin, 0, 0.756, -0.018, 0.27, 0.325, 0.274, true);
piece(body, black, 0, 0.811, 0.016, 0.297, 0.278, 0.289, true);
piece(body, black, 0, 0.764, 0.075, 0.25, 0.187, 0.179, true);
piece(body, navy, 0, 0.87, -0.005, 0.319, 0.184, 0.324, true);
piece(body, navy, 0, 0.852, -0.165, 0.315, 0.031, 0.175, true);
piece(body, white, 0, 0.831, 0.163, 0.078, 0.019, 0.009);
piece(body, rust, 0, 0.311, 0.181, 0.322, 0.419, 0.165);
piece(body, 0x984425, 0, 0.256, 0.267, 0.26, 0.165, 0.052);
piece(body, white, 0, 0.417, 0.268, 0.093, 0.041, 0.012);
for (let i of [-1, 1]) {
  piece(body, skin, i * 0.133, 0.753, 0, 0.04, 0.073, 0.045, true);
  piece(body, black, i * 0.049, 0.75, -0.144, 0.02, 0.022, 0.018, true);
  piece(body, navy, i * 0.151, 0.522, 0.035, 0.05, 0.15, 0.284);
  let leg = joint(body, 0.091 * i, 0, 0),
    shin = joint(leg, 0, -0.414, 0),
    arm = joint(body, 0.245 * i, 0.5, 0),
    hand = joint(arm, 0, -0.29, 0);
  piece(leg, navy, 0, -0.193, 0, 0.158, 0.463, 0.184);
  piece(shin, navy, 0, -0.18, 0, 0.141, 0.41, 0.146);
  piece(shin, white, 0, -0.397, -0.048, 0.148, 0.12, 0.267);
  piece(shin, 0x434752, 0, -0.445, -0.048, 0.151, 0.036, 0.27);
  piece(arm, blue, 0, -0.119, 0, 0.136, 0.361, 0.158);
  piece(arm, white, 0, -0.119, 0, 0.14, 0.054, 0.161);
  piece(hand, blue, 0, -0.109, 0, 0.114, 0.28, 0.135);
  piece(hand, skin, 0, -0.27, 0, 0.096, 0.155, 0.11, true);
  limbs.push({ leg, shin, arm, hand, i });
}
const shadowCanvas = document.createElement("canvas");
shadowCanvas.width = shadowCanvas.height = 128;
const sx = shadowCanvas.getContext("2d"),
  grad = sx.createRadialGradient(64, 64, 0, 64, 64, 64);
grad.addColorStop(0, "#0009");
grad.addColorStop(1, "#0000");
sx.fillStyle = grad;
sx.fillRect(0, 0, 128, 128);
const blob = new T.Mesh(
  new T.PlaneGeometry(1.3, 0.86),
  new T.MeshBasicMaterial({
    map: new T.CanvasTexture(shadowCanvas),
    transparent: true,
    depthWrite: false,
  }),
);
blob.rotation.x = -pi / 2;
blob.position.y = 0.025;
player.add(blob);
let [border, ...walls] = polys;
function inside(p, x, z) {
  let hit = false;
  for (let i = 0, j = p.length - 1; i < p.length; j = i++) {
    let [a, b] = p[i],
      [c, d] = p[j];
    if (b > z != d > z && x < ((c - a) * (z - b)) / (d - b) + a) hit = !hit;
  }
  return hit;
}
if (!sha) walls.push(
  [
    [244, 57],
    [251, 57],
    [251, 68],
    [244, 68],
  ],
  [
    [251, 37],
    [255, 37],
    [255, 46],
    [251, 46],
  ],
);
let bounds = walls.map((p) => {
  let x = p.map((a) => a[0]),
    z = p.map((a) => a[1]);
  return [Math.min(...x), Math.max(...x), Math.min(...z), Math.max(...z)];
});
function blocked(x, z) {
  return walls.some((p, i) => {
    let [a, b, c, d] = bounds[i];
    return x >= a && x <= b && z >= c && z <= d && inside(p, x, z);
  });
}
function ok(x, z) {
  return (
    !circles.some(
      ([a, b, r]) => (a - x) ** 2 + (b - z) ** 2 < (r + 0.2) ** 2,
    ) &&
    inside(border, x, z) &&
    !blocked(x, z) &&
    !blocked(x + 0.32, z) &&
    !blocked(x - 0.32, z) &&
    !blocked(x, z + 0.32) &&
    !blocked(x, z - 0.32)
  );
}
const P = player.position,
  keys = {},
  dest = [
    ["西门", -251, 191, pi / 2 - 0.041],
    ["东门", 237, 47, 1.8],
    ["图书馆", -34, 18, 1.13],
    ["时光广场", -49, 43, pi / 2],
    ["学生10号公寓", -84, -143, -0.75],
    ["教一楼", -12, 130, 0.67],
    ["教三楼", -135, 209, pi],
    ["未来学习大楼", -46, 176, pi / 2],
    ["科研楼", 53, -91, 0.92],
    ["体育馆", 183, 41, pi],
    ["田径场", 193, 301, -0.3],
    ["学生公寓", -192, 27, 0.29],
    ["南区教学楼", -51, 367, -2.1],
  ];
function jump([n, x, z, t]) {
  for (let d = 0; d < 70; d++) {
    let a = Array.from({ length: 16 }, (_, i) => [
      x + d * Math.cos((i * pi) / 8),
      z + d * Math.sin((i * pi) / 8),
    ]).find(([u, v]) => ok(u, v));
    if (a) {
      P.set(a[0], 0, a[1]);
      break;
    }
  }
  gaze = null;
  theta = t;
  player.rotation.y = -t;
  pitch =
    n === "音乐喷泉"
      ? 0.21
      : ["主楼台阶", "体育馆侧梯", "综合食堂"].includes(n)
        ? 0.18
        : n === "科学会堂"
          ? -0.16
          : n === "体育馆"
            ? -0.33
            : n === "学生3号公寓"
              ? -0.35
              : n === "时光广场"
                ? -0.31
                : [
                      "科研楼",
                      "教三楼",
                      "未来学习大楼",
                      "图书馆",
                      "学生10号公寓",
                    ].includes(n)
                  ? -0.108
                  : 0.045;
  if (sha) pitch = n === "景观湖" ? .13 : ["鸿雁路","田径场"].includes(n) ? 0.02 : -0.145;
  zoom = sha && n === "景观湖" ? 6 : 4;
  setOver(false);
  $("menu").hidden = true;
}
const nozzleData = window.jetData;
const count = 100,
  waterGeo = new T.BufferGeometry(),
  drop = new Float32Array(nozzleData.length * count * 3);
waterGeo.setAttribute("position", new T.BufferAttribute(drop, 3));
const spray = new T.Points(
  waterGeo,
  new T.PointsMaterial({
    size: 0.076,
    color: 0xd7f7ff,
    transparent: true,
    opacity: 0.61,
    depthWrite: false,
    blending: T.AdditiveBlending,
  }),
);
spray.frustumCulled = false;
scene.add(spray);
const prefs = $("prefs");
let running = false,
  amount = 2,
  life;
function applySettings(opt) {
  finish.realism.value = +(opt.real === true);
  prefs.querySelector(
    "input[value=" + (opt.real ? "real" : "classic") + "]",
  ).checked = true;
  canvas.style.filter = opt.real ? "none" : "";
  const address = new URL(location.href);
  if (address.searchParams.has("style") && /^https?:$/.test(address.protocol)) {
    address.searchParams.set("style", opt.real ? "real" : "classic");
    history.replaceState(null, "", address);
  }
  sh.radius = opt.real ? 2.05 : 1.55;
  running = opt.water === true;
  high = opt.high === true;
  amount = [0, 1, 2, 3].includes(opt.amount) ? opt.amount : 2;
  $("water").checked = running;
  $("quality").checked = high;
  prefs.querySelector('input[value="' + amount + '"]').checked = true;
  resize();
  try {
    localStorage.setItem(
      "bupt.options.v6",
      JSON.stringify({
        water: running,
        high,
        amount,
        real: !!finish.realism.value,
      }),
    );
  } catch {}
}
let saved;
try {
  saved = JSON.parse(localStorage.getItem("bupt.options.v6"));
} catch {}
const styleParam = new URLSearchParams(location.search).get("style");
applySettings({
  ...saved,
  real: styleParam ? styleParam === "real" : saved?.real === true,
});
$("settings").onclick = () => {
  $("menu").hidden = $("climate").hidden = true;
  for (const k in keys) keys[k] = false;
  prefs.showModal();
};
$("done").onclick = $("close").onclick = () => prefs.close();
$("reset").onclick = () => applySettings({});
prefs.onchange = (event) => {
  if (event.target.id === "musicVolume") return;
  applySettings({
    water: $("water").checked,
    real: prefs.querySelector("input[value=real]").checked,
    high: $("quality").checked,
    amount: Number(prefs.querySelector("input[name=density]:checked").value),
  });
};
prefs.addEventListener("click", (e) => {
  if (e.target !== prefs) return;
  const b = prefs.getBoundingClientRect();
  if (
    e.clientX < b.left ||
    e.clientX > b.right ||
    e.clientY < b.top ||
    e.clientY > b.bottom
  )
    prefs.close();
});
function jets(t) {
  spray.visible = running && !over && (sha ? wx.mode.value !== 2 && Math.hypot(P.x - 203, P.z - 85) < 225 : Math.hypot(P.x + 15.7, P.z - 180.3) < 210);
  if (!spray.visible) return;
  let time = t * 0.001,
    k = 0;
  for (let [x, z, i, j] of nozzleData) {
    const r = Math.hypot(i, j);
    for (let q = 0; q < count; q++) {
      const age =
        ((((q / count + time * 0.4 + i * j * 0.71) % 1) + 1) % 1) * 2.5;
      const wave = 0.5 + 0.5 * Math.sin((time - age) * 2.35 - r * 1.38);
      const speed = sha ? 4.8 + wave * 1.12 : Math.sqrt(
        19.62 * (0.65 + wave * (r < 1.5 ? 6.4 : r < 3.1 ? 3.54 : 1.56)),
      );
      const h = age * (speed - 4.905 * age),
        a = q * 2.399 + i + j;
      drop[k++] = x + Math.cos(a) * age * (sha ? 2.93 : 0.106);
      drop[k++] = h >= 0 ? 0.24 + h : -8;
      drop[k++] = z + Math.sin(a) * age * (sha ? 2.93 : 0.106);
    }
  }
  waterGeo.attributes.position.needsUpdate = true;
}
const records = window.locationData;
const quick = sha?.quick || {
  科学会堂: [89, 133, Math.PI],
  红楼商业街: [51, -104, -1.68],
  综合食堂: [-158, -111, 1.56],
  物美: [0, -106, -2.08],
  体育馆侧梯: [135.5, 65, Math.PI],
  主楼台阶: [3, 176, 1.57],
  学苑风味餐厅: [63, -69, -1.82],
  音乐喷泉: [-34, 181, 1.52],
  体育馆: [94, 103, 1.54],
  麦当劳: [-56, -86, 1.45],
  时光广场: [-42, 36, -1.22],
  学生3号公寓: [-184, -48, Math.PI],
  教四楼: [-143, 138, 0],
  北邮科技大厦: [-223, -142, -0.36],
  图书馆: [-34, 18, 1.13],
  教三楼: [-135, 209, Math.PI],
  西门: [-251, 191, 1.53],
  未来学习大楼: [-41, 172, 1.68],
  东门: [237, 47, 1.8],
  科研楼: [53, -91, 0.92],
  校训石: [-155, 185, 1.5],
  体育场: [172, 303, 0.3],
};
function viewpoint([, name, x, z]) {
  if (quick[name]) return quick[name];
  let best,
    score = Infinity;
  for (let a = 0; a < 32; a++) {
    const t = (a * Math.PI) / 16;
    for (let d = 8; d <= 70; d += 3) {
      let X = x - d * Math.sin(t),
        Z = z + d * Math.cos(t);
      if (!ok(X, Z) || !ok(X - 3 * Math.sin(t), Z + 3 * Math.cos(t))) continue;
      let hidden = 0;
      for (let u = 1; u < d - 1; u += 1.5)
        if (blocked(x - u * Math.sin(t), z + u * Math.cos(t))) hidden++;
      let rank = hidden * 6 + Math.abs(d - 16) + a * 0.001;
      if (rank < score) {
        score = rank;
        best = [X, Z, t];
      }
      if (hidden === 0 && d >= 16) break;
    }
  }
  return best || [x, z, 0];
}
const search = document.createElement("input");
search.placeholder = "查找地点或楼号";
search.type = "search";
$("menu").append(search);
const norm = (s) =>
  s
    .replace(/学院风味餐厅|矮子食堂|矮食堂|红楼/g, "学苑风味餐厅")
    .replace(/学生(\d+)号公寓/g, "学$1")
    .replace(
      /二十九|十三|十二|十一|十|一|二|三|四|五|六|七|八|九/g,
      (a) =>
        ({
          二十九: 29,
          十三: 13,
          十二: 12,
          十一: 11,
          十: 10,
          一: 1,
          二: 2,
          三: 3,
          四: 4,
          五: 5,
          六: 6,
          七: 7,
          八: 8,
          九: 9,
        })[a],
    )
    .toLowerCase();
search.oninput = () => {
  for (let b of $("menu").querySelectorAll("button"))
    b.hidden =
      !norm(b.textContent).includes(norm(search.value.trim())) &&
      !b.textContent.includes(search.value.trim());
};
let chosen = null;
records.forEach((row, i) => {
  const [group, name, x, z, kind, source, note] = row;
  const b = document.createElement("button");
  b.innerHTML =
    "<strong>" +
    String(i + 1).padStart(2, "0") +
    "</strong>" +
    name +
    "<span>" +
    group +
    " · " +
    kind +
    "</span>";
  b.title = note;
  b.onclick = () => {
    chosen = row;
    jump([name, ...viewpoint(row)]);
    $("evidence").textContent = name + "　" + kind + "｜" + note;
    $("evidence").hidden = false;
    search.blur();
  };
  $("menu").append(b);
});

$("go").onclick = () => ($("menu").hidden = !$("menu").hidden);
$("bird").onclick = () => setOver(!over);
let surroundings = [];
function setOver(o) {
  over = o;
  $("forward").hidden = o;
  for (const m of surroundings) m.visible = !o;
  $("bird").textContent = o ? "步行 M" : "全景 M";
  player.visible = !o;
  let a = o ? (sha ? 630 : 490) : 73;
  Object.assign(sh.camera, { left: -a, right: a, top: a, bottom: -a });
  sh.camera.updateProjectionMatrix();
  scene.fog.density = o ? 0.00025 : 0.0028;
  cam.near = o ? 18 : 0.12;
  cam.updateProjectionMatrix();
}
const modes = [
  [
    "晴天",
    "#71b9f1",
    0xd1e4ff,
    0xffd7b9,
    1.49,
    0xffe6c9,
    3.03,
    0xe5f0f6,
    0.0028,
  ],
  [
    "雨天",
    "#537787",
    0xbcd4eb,
    0xa4b2c0,
    1.59,
    0xc5dcfa,
    0.51,
    0x91a9bb,
    0.008,
  ],
  [
    "雪天",
    "#e0edf3",
    0xe3f3ff,
    0xd8e2f3,
    1.85,
    0xfff3e2,
    1.12,
    0xdee9ef,
    0.0065,
  ],
  [
    "傍晚",
    "#f8966b",
    0xf4c8e3,
    0xec9583,
    0.89,
    0xff9c58,
    3.26,
    0xf2ac92,
    0.004,
  ],
  [
    "银河夜",
    "#4f5198",
    0x91afff,
    0xa1a0d9,
    0.49,
    0x92b7ff,
    0.52,
    0x243866,
    0.0047,
  ],
];
if (sha) modes.push(["晨光","#ffd3a0",0xffe9df,0xffdec0,1.21,0xffc17f,3.42,0xf6ddcc,.0037]);
let gaze = null;
function lookSky() {
  if (over) setOver(false);
  if (gaze === null) {
    gaze = pitch;
    pitch = -0.87;
  } else {
    pitch = gaze;
    gaze = null;
  }
}
function weather(i, save = true) {
  const [name, swatch, h, g, a, l, b, f] = modes[i];
  wx.mode.value = i;
  wx.evening.value = +(i === 3);
  hemi.color.set(h);
  hemi.groundColor.set(g);
  hemi.intensity = a;
  light.color.set(l);
  light.intensity = b;
  scene.fog.color.set(f);
  night = i === 3;
  $("sun").innerHTML =
    '<i style="background:' + swatch + '"></i>' + name + " ▾";
  $("climate").hidden = true;
  Array.from($("climate").querySelectorAll("button")).forEach((e, k) =>
    e.setAttribute("aria-pressed", k === i),
  );
  try {
    if (save) localStorage.setItem(sha ? "bupt.shahe.weather" : "bupt.weather", i);
  } catch {}
}
$("sun").onclick = () => {
  $("menu").hidden = true;
  $("climate").hidden = !$("climate").hidden;
};
modes.forEach(([name, col], i) => {
  let b = document.createElement("button");
  b.innerHTML =
    '<i style="background:' +
    col +
    '"></i>' +
    name +
    "<small>" +
    (i + 1) +
    "</small>";
  b.onclick = () => weather(i);
  $("climate").appendChild(b);
});
let initial = 0;
try {
  initial = Number(localStorage.getItem(sha ? "bupt.shahe.weather" : "bupt.weather")) || 0;
} catch {}
// A shared scene sets the opening shot without changing the saved weather.
const scenes = new Map(sha ? Object.entries(sha.scenes) : [
  ["gate", ["西门", 3]],
  ["street", ["红楼商业街", 0]],
  ["snow", ["教三楼", 2]],
  ["night", ["时光广场", 4]],
]);
const opening = scenes.get(new URLSearchParams(location.search).get("scene"));
weather(opening ? opening[1] : modes[initial] ? initial : 0, false);
document.addEventListener("pointerdown", (e) => {
  if (!e.target.closest("#climate,#sun")) $("climate").hidden = true;
});
function atmosphere(t) {
  const i = wx.mode.value;
  const real = finish.realism.value;
  hemi.intensity = modes[i][4] * (real ? [1.12, 1.08, 1.05, 1.08, 1.08, 1.03][i] : 1);
  light.intensity = modes[i][6] * (real ? [0.91, 0.75, 0.83, 0.87, 1, 0.91][i] : 1);
  wx.clockW.value = t * 0.001;
  scene.fog.density = over ? 0.00025 : modes[i][8];
  rain.visible = !over && i === 1;
  flakes.visible = !over && i === 2;
  stars.visible = !over && i === 4;
  lamps.visible = i >= 3;
}

window.onkeydown = (e) => {
  if (prefs.open) return;
  if (e.target === search) {
    if (e.code === "Escape") $("menu").hidden = true;
    return;
  }
  keys[e.code] = true;
  if (e.repeat) return;
  if (e.code == "Escape") $("climate").hidden = true;
  if (/^[1-6]$/.test(e.key) && modes[+e.key-1]) weather(+e.key - 1);
  if (e.code === "KeyR")
    applySettings({
      water: running,
      high,
      amount,
      real: !finish.realism.value,
    });
  if (e.code === "KeyG") lookSky();
  if (e.code == "KeyM") setOver(!over);
  if (e.code == "KeyH") $("hud").hidden = !$("hud").hidden;
  if (e.code == "Escape") $("menu").hidden = true;
};
window.onkeyup = (e) => (keys[e.code] = false);
const forward = $("forward");
forward.onpointerdown = (e) => {
  forward.setPointerCapture(e.pointerId);
  keys.forward = true;
};
forward.onlostpointercapture = () => (keys.forward = false);
window.onblur = () => Object.keys(keys).forEach((k) => (keys[k] = false));
canvas.onpointerdown = (e) => {
  canvas.setPointerCapture(e.pointerId);
  $("menu").hidden = true;
};
canvas.onpointermove = (e) => {
  if (!canvas.hasPointerCapture(e.pointerId)) return;
  if (over) {
    oy += e.movementX * 0.007;
  } else {
    theta += e.movementX * 0.005;
    gaze = null;
    pitch = T.MathUtils.clamp(pitch + e.movementY * 0.004, -1.46, 1.21);
  }
};
canvas.onwheel = (e) => {
  if (over) oz = T.MathUtils.clamp(oz + e.deltaY * 0.7, 190, 1510);
  else zoom = T.MathUtils.clamp(zoom + e.deltaY * 0.005, 1.3, 11);
};
let ctx = $("mini").getContext("2d"),
  last = 0;
const roads = sha?.roads || [
  [
    [-214, 68],
    [-181, 67],
    [-145, 65],
    [-107, 64],
    [-65, 62],
    [-54, 62],
    [-50, 62],
    [-29, 61],
    [-12, 61],
    [-2, 61],
    [9, 60],
    [62, 58],
    [64, 58],
    [182, 53],
    [206, 52],
    [227, 51],
    [248, 51],
    [249, 51],
    [250, 51],
    [253, 51],
    [262, 51],
    [270, 51],
  ],
  [
    [-243, 192],
    [-238, 191],
    [-231, 191],
    [-228, 190],
    [-210, 187],
  ],
  [
    [-72, -105],
    [-48, -105],
    [-37, -106],
    [-27, -106],
    [-22, -106],
    [-18, -106],
    [-11, -106],
    [44, -108],
    [55, -108],
  ],
  [
    [59, -12],
    [86, -13],
    [151, -15],
    [153, -15],
    [203, -16],
    [204, 7],
    [206, 32],
    [206, 52],
  ],
  [
    [3, 500],
    [3, 512],
    [3, 517],
    [3, 523],
    [3, 525],
    [3, 533],
    [4, 541],
  ],
  [
    [-57, 346],
    [-95, 347],
    [-135, 347],
    [-134, 364],
    [-134, 374],
    [-133, 409],
    [-132, 435],
    [-131, 464],
    [-131, 482],
    [-131, 486],
    [-92, 486],
    [-89, 486],
    [-64, 486],
    [-58, 486],
    [-51, 486],
  ],
  [
    [111, 486],
    [132, 485],
    [159, 485],
    [159, 475],
    [159, 463],
    [132, 464],
    [110, 464],
  ],
  [
    [-216, -182],
    [-154, -184],
  ],
  [
    [-153, -147],
    [-152, -111],
    [-151, -101],
    [-151, -91],
  ],
  [
    [-151, -101],
    [-116, -102],
    [-114, -102],
    [-72, -102],
  ],
  [
    [-151, -91],
    [-149, -59],
    [-148, -42],
    [-148, -17],
    [-146, 11],
    [-146, 36],
    [-145, 65],
  ],
  [
    [52, -168],
    [7, -167],
    [-11, -167],
    [-13, -167],
    [-27, -168],
    [-38, -169],
    [-60, -169],
    [-75, -169],
  ],
  [
    [-203, 467],
    [-167, 465],
    [-131, 464],
  ],
  [
    [-204, 411],
    [-167, 410],
    [-140, 409],
    [-133, 409],
  ],
  [
    [-204, 376],
    [-134, 374],
  ],
  [
    [-52, 444],
    [-32, 443],
    [-10, 443],
    [11, 442],
    [34, 441],
    [61, 441],
  ],
  [
    [61, 441],
    [72, 441],
    [98, 441],
    [105, 441],
    [156, 440],
  ],
  [
    [-57, 346],
    [-40, 347],
    [4, 347],
    [58, 348],
    [119, 348],
    [138, 350],
    [251, 350],
  ],
  [
    [-203, 304],
    [-114, 301],
    [-58, 299],
    [59, 296],
    [87, 295],
    [109, 295],
    [117, 294],
  ],
  [
    [-203, 304],
    [-204, 284],
    [-204, 281],
    [-204, 277],
    [-206, 244],
    [-209, 203],
    [-210, 187],
    [-211, 151],
    [-212, 132],
    [-212, 130],
    [-213, 105],
    [-214, 73],
    [-214, 68],
    [-215, 38],
    [-215, 12],
    [-216, -15],
    [-217, -38],
    [-218, -58],
    [-219, -88],
    [-219, -114],
  ],
  [
    [-206, 244],
    [-138, 242],
    [-136, 242],
    [-77, 240],
    [-60, 240],
    [6, 240],
    [12, 240],
    [57, 239],
    [60, 239],
    [64, 238],
    [116, 237],
  ],
  [
    [115, 137],
    [178, 136],
    [209, 136],
    [209, 152],
    [249, 150],
  ],
  [
    [57, 239],
    [59, 296],
  ],
  [
    [-212, 130],
    [-210, 130],
    [-141, 127],
    [-71, 126],
    [-63, 126],
    [10, 125],
    [63, 124],
  ],
  [
    [54, -225],
    [54, -200],
    [54, -184],
    [53, -175],
    [53, -173],
    [52, -168],
    [55, -108],
    [56, -88],
    [57, -65],
    [57, -52],
    [58, -48],
    [59, -15],
    [59, -12],
    [60, 11],
    [60, 26],
    [62, 58],
    [63, 124],
  ],
  [
    [117, -184],
    [145, -185],
    [173, -185],
    [193, -185],
    [236, -188],
  ],
  [
    [117, -184],
    [116, -201],
    [115, -232],
    [234, -237],
  ],
  [
    [234, -237],
    [236, -188],
    [238, -144],
    [241, -69],
    [243, -18],
  ],
  [
    [62, 134],
    [64, 238],
  ],
  [
    [-157, -224],
    [-135, -224],
    [-79, -227],
  ],
  [
    [-157, -224],
    [-155, -201],
    [-155, -197],
    [-155, -188],
    [-154, -184],
    [-154, -182],
    [-153, -165],
    [-153, -147],
  ],
  [
    [-79, -227],
    [-78, -194],
    [-78, -185],
    [-76, -177],
    [-75, -169],
    [-74, -149],
    [-74, -147],
    [-74, -144],
  ],
  [
    [-69, -48],
    [-69, -43],
    [-68, -19],
    [-68, -16],
    [-68, -8],
    [-67, 7],
    [-66, 28],
    [-66, 33],
    [-66, 49],
    [-65, 62],
  ],
  [
    [-65, 62],
    [-64, 92],
    [-64, 101],
    [-63, 126],
  ],
  [
    [-62, 182],
    [-61, 220],
    [-60, 240],
    [-59, 266],
    [-58, 291],
    [-58, 299],
    [-58, 320],
    [-58, 327],
    [-58, 328],
    [-58, 333],
    [-57, 346],
  ],
  [
    [-57, 346],
    [-54, 388],
    [-52, 444],
    [-51, 486],
  ],
  [
    [-51, 486],
    [-18, 486],
    [-10, 486],
    [3, 486],
    [7, 486],
    [36, 486],
    [63, 486],
    [75, 486],
  ],
  [
    [3, 500],
    [3, 486],
  ],
  [
    [-54, 388],
    [-36, 388],
    [7, 387],
    [59, 387],
  ],
  [
    [-206, 349],
    [-174, 348],
    [-143, 347],
    [-135, 347],
  ],
  [
    [138, 350],
    [138, 377],
    [241, 375],
    [243, 459],
    [243, 465],
  ],
  [
    [58, 348],
    [59, 387],
    [60, 404],
    [61, 441],
    [63, 473],
    [63, 486],
  ],
  [
    [114, 134],
    [115, 137],
    [115, 186],
    [116, 220],
    [116, 237],
    [116, 254],
    [117, 286],
    [117, 294],
  ],
  [
    [60, 404],
    [126, 402],
  ],
  [
    [145, -185],
    [146, -132],
    [148, -89],
    [150, -25],
  ],
  [
    [193, -185],
    [196, -142],
    [197, -123],
    [201, -69],
    [202, -44],
    [202, -40],
    [203, -16],
  ],
  [
    [201, -69],
    [222, -69],
    [241, -69],
  ],
  [
    [203, -16],
    [243, -18],
  ],
  [
    [196, -142],
    [219, -143],
    [238, -144],
  ],
  [
    [-211, -144],
    [-190, -145],
    [-180, -146],
    [-153, -147],
    [-115, -148],
    [-74, -149],
  ],
  [
    [-53, -103],
    [-48, -103],
    [-45, -103],
    [-45, -79],
    [-37, -79],
    [-36, -49],
    [-43, -49],
    [-51, -48],
    [-52, -75],
    [-53, -103],
  ],
  [
    [7, -167],
    [8, -140],
  ],
  [
    [-13, -167],
    [-15, -216],
  ],
  [
    [56, -88],
    [74, -88],
    [77, -88],
    [90, -88],
    [133, -89],
    [148, -89],
  ],
  [
    [110, 464],
    [110, 475],
    [111, 486],
  ],
  [
    [75, 486],
    [90, 486],
    [104, 486],
    [111, 486],
  ],
  [
    [110, 475],
    [159, 475],
  ],
  [
    [253, 58],
    [271, 520],
    [270, 522],
    [267, 526],
    [3, 525],
    [-82, 525],
    [-214, 526],
    [-221, 523],
    [-227, 516],
    [-228, 484],
  ],
  [
    [62, 134],
    [89, 134],
    [114, 134],
  ],
  [
    [63, 129],
    [69, 128],
  ],
  [
    [-62, 182],
    [-52, 182],
  ],
  [
    [-79, -227],
    [-79, -230],
    [-79, -233],
    [-79, -236],
  ],
  [
    [249, 150],
    [250, 146],
    [247, 70],
    [242, 68],
    [242, 57],
    [248, 51],
  ],
  [
    [-69, -48],
    [-53, -48],
    [-51, -48],
    [-43, -49],
    [-36, -49],
    [-31, -49],
    [-7, -49],
    [-3, -50],
    [12, -50],
    [21, -50],
    [57, -52],
  ],
  [
    [-72, -102],
    [-72, -95],
    [-71, -75],
    [-70, -60],
    [-69, -48],
  ],
  [
    [-216, -15],
    [-185, -16],
    [-148, -17],
    [-111, -18],
    [-68, -19],
  ],
  [
    [-215, 12],
    [-146, 11],
    [-140, 10],
    [-88, 8],
    [-67, 7],
  ],
  [
    [-215, 38],
    [-146, 36],
    [-140, 36],
    [-125, 35],
    [-79, 34],
    [-66, 33],
  ],
  [
    [-218, -58],
    [-186, -58],
    [-149, -59],
    [-112, -60],
    [-70, -60],
  ],
  [
    [-112, -60],
    [-112, -42],
    [-111, -18],
  ],
  [
    [-112, -42],
    [-109, -40],
    [-106, -40],
    [-100, -43],
    [-96, -46],
    [-91, -46],
    [-82, -42],
    [-69, -43],
  ],
  [
    [-112, -42],
    [-120, -42],
    [-127, -39],
    [-132, -38],
    [-140, -42],
    [-148, -42],
  ],
  [
    [-186, -58],
    [-186, -41],
    [-185, -16],
  ],
  [
    [-186, -41],
    [-181, -40],
    [-177, -40],
    [-172, -39],
    [-163, -40],
    [-159, -42],
    [-148, -42],
  ],
  [
    [-186, -41],
    [-191, -39],
    [-196, -36],
    [-203, -36],
    [-207, -36],
    [-217, -38],
  ],
  [
    [-71, -75],
    [-52, -75],
  ],
  [
    [-64, 92],
    [-11, 90],
  ],
  [
    [-196, 179],
    [-196, 187],
    [-196, 192],
    [-153, 191],
    [-148, 191],
    [-146, 192],
    [-144, 194],
    [-143, 196],
    [-143, 214],
    [-142, 231],
    [-139, 231],
    [-135, 231],
    [-135, 214],
    [-136, 196],
    [-134, 193],
    [-132, 190],
    [-130, 189],
    [-127, 189],
    [-84, 188],
    [-78, 188],
    [-78, 182],
    [-78, 174],
    [-84, 174],
    [-128, 174],
    [-129, 174],
    [-132, 174],
    [-134, 172],
    [-136, 170],
    [-136, 151],
    [-137, 131],
    [-141, 131],
    [-147, 131],
    [-147, 151],
    [-146, 170],
    [-147, 172],
    [-148, 174],
    [-152, 175],
    [-154, 175],
    [-194, 176],
    [-197, 177],
    [-196, 179],
  ],
  [
    [-63, 126],
    [-62, 182],
  ],
  [
    [60, 26],
    [56, 26],
  ],
  [
    [-210, 187],
    [-196, 187],
  ],
  [
    [-78, 182],
    [-62, 182],
  ],
  [
    [178, 136],
    [179, 162],
    [179, 164],
    [179, 166],
  ],
  [
    [114, 134],
    [114, 130],
  ],
  [
    [206, 52],
    [206, 57],
  ],
  [
    [-154, -182],
    [-78, -185],
  ],
  [
    [-38, -169],
    [-38, -151],
    [-37, -106],
  ],
  [
    [-11, 90],
    [-12, 61],
  ],
  [
    [63, 124],
    [63, 129],
    [62, 134],
  ],
  [
    [96, 84],
    [91, 81],
    [90, 77],
    [87, 74],
    [83, 73],
    [68, 63],
    [64, 58],
  ],
  [
    [253, 58],
    [262, 58],
    [270, 58],
    [281, 58],
  ],
  [
    [253, 58],
    [253, 51],
    [252, 36],
  ],
  [
    [244, -198],
    [241, -244],
    [239, -246],
    [-70, -233],
  ],
  [
    [252, 12],
    [261, 11],
    [269, 11],
    [278, 11],
  ],
  [
    [252, -16],
    [276, -17],
  ],
  [
    [250, -42],
    [252, -16],
  ],
  [
    [-196, 187],
    [-153, 185],
    [-140, 184],
    [-129, 184],
    [-105, 182],
    [-104, 188],
    [-93, 188],
    [-93, 182],
    [-81, 182],
    [-78, 182],
  ],
  [
    [-105, 182],
    [-105, 176],
    [-93, 175],
    [-93, 182],
  ],
  [
    [-219, -88],
    [-151, -91],
  ],
  [
    [54, -225],
    [53, -230],
    [7, -229],
  ],
  [
    [46, -185],
    [53, -175],
  ],
  [
    [45, -197],
    [46, -189],
    [46, -185],
  ],
  [
    [45, -197],
    [50, -198],
    [54, -200],
  ],
  [
    [56, 26],
    [53, 26],
    [48, 27],
    [48, 50],
  ],
  [
    [53, 26],
    [51, -12],
    [49, -13],
    [43, -14],
    [42, -36],
  ],
  [
    [49, -13],
    [51, -15],
    [59, -15],
  ],
  [
    [-11, -167],
    [-10, -138],
  ],
  [
    [-206, 349],
    [-204, 376],
    [-204, 388],
    [-204, 397],
    [-204, 411],
    [-203, 456],
    [-203, 467],
    [-202, 499],
    [-167, 499],
    [-153, 499],
    [-130, 499],
    [-131, 486],
  ],
  [
    [114, 130],
    [106, 112],
    [106, 93],
    [106, 85],
    [105, 69],
    [206, 66],
    [206, 59],
  ],
  [
    [69, 128],
    [79, 119],
    [79, 94],
    [106, 93],
  ],
  [
    [9, 60],
    [11, 93],
  ],
  [
    [-151, -101],
    [-161, -101],
  ],
  [
    [-145, -111],
    [-152, -111],
  ],
  [
    [-141, 127],
    [-141, 131],
    [-141, 150],
    [-140, 184],
  ],
  [
    [-140, 184],
    [-140, 184],
    [-143, 214],
    [-139, 231],
  ],
  [
    [-140, 10],
    [-126, 16],
    [-107, 23],
    [-79, 34],
  ],
  [
    [-88, 8],
    [-107, 23],
    [-125, 35],
  ],
  [
    [-126, 16],
    [-140, 25],
  ],
  [
    [-140, 10],
    [-140, 25],
    [-140, 36],
  ],
  [
    [-71, 126],
    [-79, 133],
    [-90, 148],
    [-104, 154],
    [-116, 157],
    [-124, 164],
    [-127, 169],
    [-128, 174],
  ],
  [
    [-143, 214],
    [-135, 214],
    [-123, 212],
    [-111, 211],
    [-107, 210],
    [-101, 212],
    [-90, 216],
    [-84, 230],
    [-83, 233],
    [-77, 240],
  ],
  [
    [-210, 130],
    [-205, 135],
    [-180, 155],
    [-190, 166],
    [-194, 176],
  ],
  [
    [-180, 155],
    [-170, 157],
    [-166, 158],
    [-160, 163],
    [-154, 175],
    [-153, 185],
    [-153, 191],
  ],
  [
    [-170, 157],
    [-147, 151],
    [-141, 150],
    [-136, 151],
  ],
  [
    [-136, 151],
    [-118, 152],
    [-104, 154],
  ],
  [
    [-104, 154],
    [-94, 159],
    [-84, 174],
    [-81, 182],
    [-84, 188],
  ],
  [
    [-84, 188],
    [-90, 205],
    [-101, 212],
  ],
  [
    [-128, 174],
    [-129, 184],
    [-127, 189],
    [-122, 201],
    [-111, 211],
  ],
  [
    [-153, 191],
    [-159, 208],
    [-159, 213],
    [-143, 214],
  ],
  [
    [-202, 227],
    [-187, 213],
    [-173, 216],
    [-159, 213],
  ],
  [
    [-196, 192],
    [-192, 205],
    [-187, 208],
    [-187, 213],
  ],
  [
    [96, 84],
    [106, 85],
  ],
  [
    [-212, 132],
    [-223, 133],
    [-223, 138],
  ],
  [
    [-196, 187],
    [-196, 192],
  ],
  [
    [-194, 176],
    [-196, 187],
  ],
  [
    [252, 36],
    [252, 12],
    [251, 0],
    [250, -42],
    [244, -181],
  ],
  [
    [244, -181],
    [244, -188],
    [244, -198],
  ],
  [
    [236, -188],
    [244, -188],
    [255, -189],
    [262, -189],
  ],
  [
    [252, -16],
    [251, 0],
  ],
  [
    [-60, -39],
    [-59, -15],
    [-45, -16],
    [-45, -39],
    [-60, -39],
  ],
  [
    [-31, -49],
    [-31, -42],
    [-30, -9],
  ],
  [
    [-31, 26],
    [-30, 51],
    [-29, 61],
  ],
  [
    [-54, 62],
    [-55, 52],
    [-55, 49],
    [-55, 48],
    [-53, 42],
    [-50, 37],
    [-47, 33],
    [-44, 30],
    [-40, 27],
    [-37, 26],
    [-31, 26],
  ],
  [
    [-55, 49],
    [-62, 49],
    [-66, 49],
  ],
  [
    [-66, 28],
    [-64, 28],
    [-59, 28],
    [-55, 28],
    [-52, 29],
    [-50, 30],
    [-47, 33],
  ],
  [
    [206, 57],
    [206, 59],
  ],
  [
    [126, 199],
    [132, 199],
  ],
  [
    [132, 199],
    [131, 203],
  ],
  [
    [121, 186],
    [138, 186],
  ],
  [
    [121, 186],
    [115, 186],
  ],
  [
    [121, 186],
    [126, 199],
  ],
  [
    [53, -173],
    [118, -175],
  ],
  [
    [-55, 52],
    [-30, 51],
  ],
  [
    [-48, -105],
    [-48, -103],
    [-48, -88],
    [-47, -77],
    [-47, -76],
    [-45, -71],
    [-44, -59],
    [-43, -49],
  ],
  [
    [-52, -75],
    [-47, -77],
  ],
  [
    [-74, -144],
    [-72, -105],
    [-72, -102],
  ],
  [
    [-161, -101],
    [-212, -100],
  ],
  [
    [14, -210],
    [15, -188],
    [46, -189],
    [50, -189],
    [50, -198],
    [49, -211],
    [14, -210],
  ],
  [
    [-163, -230],
    [-162, -213],
  ],
  [
    [-251, -230],
    [-248, -227],
    [-246, -223],
    [-238, -219],
    [-229, -219],
    [-221, -224],
    [-219, -227],
    [-218, -228],
    [-216, -231],
  ],
  [
    [-219, -227],
    [-214, -221],
    [-212, -219],
    [-168, -221],
  ],
  [
    [-173, 216],
    [-163, 231],
  ],
  [
    [-186, -66],
    [-186, -58],
  ],
  [
    [-111, -65],
    [-112, -60],
  ],
  [
    [-185, -12],
    [-185, -16],
  ],
  [
    [-110, -14],
    [-111, -18],
  ],
  [
    [-181, 57],
    [-181, 67],
  ],
  [
    [-107, 55],
    [-107, 64],
  ],
  [
    [-142, 115],
    [-141, 127],
  ],
  [
    [-1, 74],
    [-2, 61],
  ],
  [
    [-50, 74],
    [-50, 62],
  ],
  [
    [-36, -59],
    [-44, -59],
  ],
  [
    [-44, -88],
    [-48, -88],
  ],
  [
    [-189, -130],
    [-190, -145],
  ],
  [
    [-180, -151],
    [-180, -146],
  ],
  [
    [-170, -200],
    [-155, -201],
  ],
  [
    [-162, -165],
    [-153, -165],
  ],
  [
    [-84, -194],
    [-78, -194],
  ],
  [
    [-60, -175],
    [-60, -169],
  ],
  [
    [-68, -227],
    [-79, -227],
  ],
  [
    [-220, -183],
    [-216, -182],
  ],
  [
    [-219, -114],
    [-228, -113],
  ],
  [
    [-216, -15],
    [-225, -14],
  ],
  [
    [14, -197],
    [45, -197],
  ],
  [
    [184, -122],
    [197, -123],
  ],
  [
    [219, -157],
    [219, -143],
  ],
  [
    [173, -216],
    [173, -185],
  ],
  [
    [87, -214],
    [88, -201],
    [116, -201],
  ],
  [
    [222, -86],
    [222, -69],
  ],
  [
    [224, -44],
    [202, -44],
  ],
  [
    [185, -40],
    [202, -44],
  ],
  [
    [227, 27],
    [227, 31],
    [206, 32],
  ],
  [
    [184, 72],
    [182, 53],
  ],
  [
    [-136, 251],
    [-136, 242],
  ],
  [
    [-219, 286],
    [-220, 283],
    [-204, 281],
  ],
  [
    [-65, -147],
    [-74, -147],
  ],
  [
    [-24, -119],
    [-22, -106],
  ],
  [
    [-115, -99],
    [-114, -102],
  ],
  [
    [-221, 67],
    [-214, 68],
  ],
  [
    [-227, 75],
    [-227, 72],
    [-214, 73],
  ],
  [
    [-227, 152],
    [-211, 151],
  ],
  [
    [-224, 203],
    [-209, 203],
  ],
  [
    [-144, 337],
    [-143, 347],
  ],
  [
    [-144, 364],
    [-134, 364],
  ],
  [
    [-140, 394],
    [-140, 409],
  ],
  [
    [-139, 435],
    [-132, 435],
  ],
  [
    [-138, 483],
    [-131, 482],
  ],
  [
    [-64, 480],
    [-64, 486],
  ],
  [
    [-71, 442],
    [-52, 444],
  ],
  [
    [-94, 341],
    [-95, 347],
  ],
  [
    [-53, 320],
    [-58, 320],
  ],
  [
    [-61, 333],
    [-58, 333],
  ],
  [
    [-40, 329],
    [-40, 347],
  ],
  [
    [-36, 372],
    [-36, 388],
  ],
  [
    [-33, 436],
    [-32, 443],
  ],
  [
    [-18, 483],
    [-18, 486],
  ],
  [
    [-211, 456],
    [-203, 456],
  ],
  [
    [-212, 397],
    [-204, 397],
  ],
  [
    [-211, 389],
    [-204, 388],
  ],
  [
    [-89, 511],
    [-89, 486],
  ],
  [
    [-9, 510],
    [-10, 486],
  ],
  [
    [7, 509],
    [7, 486],
  ],
  [
    [104, 488],
    [104, 486],
  ],
  [
    [76, 474],
    [63, 473],
  ],
  [
    [105, 447],
    [105, 441],
  ],
  [
    [73, 431],
    [72, 441],
  ],
  [
    [89, 147],
    [89, 134],
  ],
  [
    [9, 149],
    [-52, 182],
  ],
  [
    [124, 158],
    [138, 186],
  ],
  [
    [179, 162],
    [182, 166],
  ],
  [
    [120, 252],
    [116, 237],
  ],
  [
    [6, 252],
    [6, 240],
  ],
  [
    [86, 289],
    [87, 295],
  ],
  [
    [60, 242],
    [60, 239],
  ],
  [
    [62, 326],
    [58, 348],
  ],
  [
    [-21, -98],
    [-18, -106],
  ],
  [
    [50, -65],
    [57, -65],
  ],
  [
    [70, -50],
    [58, -48],
  ],
  [
    [77, -100],
    [77, -88],
  ],
  [
    [-122, 221],
    [-123, 212],
  ],
  [
    [-44, 220],
    [-61, 220],
  ],
  [
    [246, 459],
    [243, 459],
  ],
  [
    [103, 219],
    [116, 220],
  ],
  [
    [-175, 153],
    [-180, 155],
  ],
  [
    [-26, -216],
    [-15, -216],
  ],
  [
    [-18, 7],
    [-30, -9],
  ],
  [
    [-18, 7],
    [-31, 26],
  ],
  [
    [90, -88],
    [90, -121],
    [111, -122],
  ],
  [
    [90, -121],
    [90, -135],
  ],
  [
    [-145, 65],
    [-144, 95],
  ],
  [
    [-251, 191],
    [-225, 191],
    [-210, 187],
    [-54, 180],
  ],
];
function minimap() {
  let x = over ? (sha ? 0 : 5) : P.x,
    z = over ? (sha ? 0 : 140) : P.z,
    f = over ? (sha ? 0.31 : 0.36) : 1.37;
  ctx.setTransform(1, 0, 0, 1, 0, 0);
  ctx.fillStyle = "#192f40";
  ctx.fillRect(0, 0, 340, 340);
  ctx.save();
  ctx.translate(170, 170);
  ctx.scale(f, f);
  ctx.translate(-x, -z);
  polys.forEach((p, i) => {
    ctx.beginPath();
    p.forEach(([u, v]) => ctx.lineTo(u, v));
    ctx.closePath();
    ctx.fillStyle = i ? (sha && i <= sha.waterCount ? "#3988a2" : "#668394") : "#27465a";
    ctx.fill();
    if (!i) {
      ctx.save();
      ctx.clip();
      ctx.lineJoin = "round";
      for (let a of roads) {
        ctx.beginPath();
        a.forEach(([x, z]) => ctx.lineTo(x, z));
        ctx.strokeStyle = "#466474";
        ctx.lineWidth = 3;
        ctx.stroke();
      }
      ctx.lineWidth = 10;
      ctx.strokeStyle = "#779caa";
      ctx.stroke();
      ctx.restore();
    }
  });
  ctx.fillStyle = "#578b77";
  ctx.beginPath();
  if (sha) ctx.ellipse(-214,-235,46,84,0,0,2*pi);
  else ctx.ellipse(189, 252, 49, 82, 0, 0, pi * 2);
  ctx.fill();
  ctx.restore();
  ctx.fillStyle = "white";
  ctx.textAlign = "center";
  ctx.font = "bold 19px Arial";
  ctx.fillText("N", 170, 25);
  ctx.font = "18px Microsoft YaHei";
  names
    .filter(([n]) => sha ||
      [
        "学生10号公寓",
        "图书馆",
        "教一楼",
        "教三楼",
        "科研楼",
        "北邮体育馆",
        "教四楼",
        "教二楼",
        "学生活动中心",
        "未来学习大楼",
        "南区教学楼",
      ].includes(n),
    )
    .forEach(([n, u, v]) => {
      if (!over && Math.hypot(x - u, z - v) < 100)
        ctx.fillText(n, 170 + (u - x) * f, 175 + (v - z) * f);
    });
  ctx.save();
  ctx.translate(170 + (P.x - x) * f, 170 + (P.z - z) * f);
  ctx.rotate(theta);
  ctx.fillStyle = "#f9dca2";
  ctx.beginPath();
  ctx.moveTo(0, -19);
  ctx.lineTo(12, 13);
  ctx.lineTo(0, 8);
  ctx.lineTo(-12, 13);
  ctx.closePath();
  ctx.fill();
  ctx.restore();
  let nearest = chosen
    ? [chosen[1], Math.round(Math.hypot(chosen[2] - P.x, chosen[3] - P.z))]
    : names
        .map(([n, u, v]) => [n, Math.round(Math.hypot(u - P.x, v - P.z))])
        .sort((a, b) => a[1] - b[1])[0];
  $("hint").textContent = over
    ? "拖动旋转 · 滚轮缩放"
    : nearest[0] + "　" + nearest[1] + " m";
}
const floors = new Map();
function catalog(o) {
  let a = o.geometry.attributes.position.array,
    idx = o.geometry.index.array;
  for (let i = 0; i < idx.length; i += 3) {
    let u = idx[i] * 3,
      v = idx[i + 1] * 3,
      w = idx[i + 2] * 3,
      h = a[u + 1];
    if (
      h < 0.02 ||
      h >
        (sha ? (/^(图书馆|公共教学楼|教学实验综合楼|学生活动中心)/.test(o.name) ? 5.45 : .54)
          : o.name.startsWith("WalkSteps")
          ? 5
          : o.name.includes("未来学习大楼")
            ? 1.9
            : 0.49) ||
      h !== a[v + 1] ||
      h !== a[w + 1]
    )
      continue;
    let x = a[u],
      z = a[u + 2],
      b = a[v],
      c = a[v + 2],
      d = a[w],
      e = a[w + 2],
      tri = [x, z, b, c, d, e, h];
    if (sha && h > .55) {
      // Only use stairs and terraces, excluding window ledges, rails and canopies.
      const dx=x-149, dy=-z+30, run=dy*.87758-dx*.47943;
      const entry = Math.abs(dx*.87758+dy*.47943)<12.1 && run>=-.2 && run<15;
      const lab = x>=201.8 && x<=216.2 && Math.min(Math.abs(z-16.5),Math.abs(z+46.5))<8.6;
      const lib = (x>=250.9 && x<=271.1 && z<=-102.9 && z>=-122) ||
        (x>=279.9 && z>=-175.1 && Math.hypot(x-280,z+175)<61) ||
        (x>201.8 && x<220 && Math.abs(z+166)<5.1);
      if (!(entry || lab || lib || (x>87 && x<95 && z<-128 && z>-147))) continue;
      if (Math.abs((b-x)*(e-z)-(c-z)*(d-x)) < .12) continue;
    }
    if (Math.abs((b - x) * (e - z) - (c - z) * (d - x)) < 1e-7) continue;
    for (
      let j = Math.floor(Math.min(x, b, d) / 12);
      j <= Math.floor(Math.max(x, b, d) / 12);
      j++
    )
      for (
        let k = Math.floor(Math.min(z, c, e) / 12);
        k <= Math.floor(Math.max(z, c, e) / 12);
        k++
      ) {
        let key = j * 1000 + k;
        if (!floors.has(key)) floors.set(key, []);
        floors.get(key).push(tri);
      }
  }
}
function floorAt(x, z) {
  let y = 0.08;
  for (let [a, b, c, d, e, f, h] of floors.get(
    Math.floor(x / 12) * 1000 + Math.floor(z / 12),
  ) || []) {
    if (h <= y) continue;
    let u = (c - a) * (z - b) - (d - b) * (x - a),
      v = (e - c) * (z - d) - (f - d) * (x - c),
      w = (a - e) * (z - f) - (b - f) * (x - e);
    if ((u >= 0 && v >= 0 && w >= 0) || (u <= 0 && v <= 0 && w <= 0)) y = h;
  }
  return y;
}
function occlusionMap() {
  const can = document.createElement("canvas");
  can.width = 1536;
  can.height = 2304;
  const c = can.getContext("2d");
  c.fillStyle = "#fff";
  c.fillRect(0, 0, 1536, 2304);
  c.setTransform(sha ? 1.45 : 2.5, 0, 0, 2.5, 768, 800);
  for (let [x, z, r] of circles) {
    const g = c.createRadialGradient(x, z, 0.1, x, z, r * 6 + 1.5);
    g.addColorStop(0, "#000a");
    g.addColorStop(0.33, "#0005");
    g.addColorStop(1, "#0000");
    c.fillStyle = g;
    c.fillRect(x - r * 6 - 2, z - r * 6 - 2, r * 12 + 4, r * 12 + 4);
  }
  c.beginPath();
  for (let p of walls) {
    p.forEach(([x, z], i) => (i ? c.lineTo(x, z) : c.moveTo(x, z)));
    c.closePath();
  }
  c.fillStyle = "#606060";
  c.shadowColor = "#000a";
  c.shadowBlur = 14;
  c.fill();
  c.shadowBlur = 4;
  c.shadowColor = "#0007";
  c.fill();
  const map = new T.CanvasTexture(can);
  map.flipY = false;
  return map;
}
function grainMap() {
  const bytes = new Uint8Array(512 * 512);
  let seed = 93;
  for (let i = 0; i < bytes.length; i++) {
    seed = (seed * 16807) % 2147483647;
    bytes[i] = seed % 256;
  }
  const t = new T.DataTexture(bytes, 512, 512, T.RedFormat);
  t.wrapS = t.wrapT = T.RepeatWrapping;
  t.generateMipmaps = true;
  t.minFilter = T.LinearMipMapLinearFilter;
  t.magFilter = T.LinearFilter;
  t.anisotropy = 4;
  t.needsUpdate = true;
  return t;
}
const grain = grainMap(),
  occ = occlusionMap();
function polish(m) {
  m.onBeforeCompile = (s) => {
    Object.assign(s.uniforms, finish);
    s.uniforms.mode = wx.mode;
    s.uniforms.clockW = wx.clockW;
    s.uniforms.pools = { value: pools };
    s.uniforms.sand = { value: grain };
    s.uniforms.aoGround = { value: occ };
    s.uniforms.dusk = sky.material.uniforms.evening;
    s.vertexShader =
      "attribute float _surface; varying float kindW; varying vec3 posW; varying vec3 norW;\n" +
      s.vertexShader.replace(
        "#include <worldpos_vertex>",
        "#include <worldpos_vertex>\nkindW=_surface;posW=(modelMatrix*vec4(transformed,1.)).xyz; norW=normalize(mat3(modelMatrix)*objectNormal);",
      );
    s.fragmentShader =
      panorama +
      `varying float kindW; varying vec3 posW;
 varying vec3 norW;
 uniform sampler2D sand;
 uniform sampler2D aoGround;
 uniform float dusk,mode,clockW;uniform sampler2D pools;
 float grainAt(vec2 p){return texture2D(sand,p/512.).r-.5;}
 float pavement(vec2 p,float seam){
  vec2 edge=abs(fract(p+.5)-.5),aa=max(fwidth(p),vec2(.00001));
  vec2 mask=vec2(1.)-smoothstep(vec2(seam)-aa*.5,vec2(seam)+aa*.5,edge);
  return max(mask.x,mask.y)*(1.-smoothstep(.07,.55,max(aa.x,aa.y)));
 }
 ` +
      s.fragmentShader
        .replace(
          "#include <color_fragment>",
          `#include <color_fragment>
 vec3 base=diffuseColor.rgb;
 vec3 Nw=normalize(norW);
 float hgt=posW.y;
 float farFade=1.-smoothstep(60.,210.,length(posW-cameraPosition));
 bool wall=abs(Nw.y)<.08;
 bool windowPane=wall&&base.b>base.r*1.19&&base.b>base.g*1.065&&base.r<.175&&base.g>.038&&base.b<.51;
 if(realism>.5)windowPane=abs(kindW-1.)<.1;
 bool green=base.g>base.r*1.05&&base.g>base.b*1.3;
 vec2 uv=wall?vec2(dot(posW.xz,vec2(-Nw.z,Nw.x)),hgt):posW.xz;
 float fine=grainAt(uv*74.)*(1.-smoothstep(8.,25.,length(cameraPosition-posW))),medium=grainAt(uv*9.2),stone=grainAt(uv*1.7),macro=grainAt(uv*.17);
 float variation=fine*.36+medium*.075+stone*.05+macro*.075;
 if(green){
    diffuseColor.rgb*=vec3(.76,.91,.70);
    variation+=medium*.34+fine*.58+stone*.3+macro*.36;
    if(hgt>.5)diffuseColor.rgb*=.75+smoothstep(1.,10.,hgt)*.50;
 }else if(wall&&!windowPane&&base.r>.18){
    bool brick=base.r>base.g*1.42;
    vec2 tile=uv/(brick?vec2(.31,.105):vec2(1.35,.52));
    if(brick)tile.x+=mod(floor(tile.y),2.)*.5;
    float trim=pavement(tile,brick?.036:.007);
    float masonry=grainAt(floor(tile)+.5);
    variation+=masonry*(brick?.26:.065)*farFade+trim*(brick?.36:-.23);
 }else if(!wall&&hgt<.32&&base.r>.15&&base.g>.15&&base.b>.1){
    if(base.r>.38){vec2 tile=uv/vec2(.92,.58);variation+=grainAt(floor(tile)+.5)*.13*farFade-.45*pavement(tile,.011);}
    else {variation+=fine*.35+medium*.18+stone*.11;diffuseColor.rgb*=vec3(.74,.79,.83);}
 }
 if(realism>.5){
  vec3 detail=texture2D(tiles,uv*.255).rgb-.5;
  vec3 broad=texture2D(tiles,uv.yx*.071).rgb-.5;
  if(abs(kindW-3.)<.1||green){
    variation+=detail.b*1.48+broad.b*.64;
    diffuseColor.rgb*=vec3(.84,.82,.73);
  }else if(abs(kindW-2.)<.1){
    variation+=detail.g*1.25+broad.r*.55;
    diffuseColor.rgb*=vec3(.71,.75,.79);
  }else if(!windowPane){
    variation+=detail.r*(wall?.36:.72)+broad.r*.27;
    if(wall)diffuseColor.rgb*=.78+.22*smoothstep(.1,1.1,hgt+detail.r*.55);
  }
 }
 diffuseColor.rgb*=max(.28,1.+variation);
 if(hgt<.6)diffuseColor.rgb*=texture2D(aoGround,(posW.xz*vec2(${sha ? "1.45" : "2.5"},2.5)+vec2(768.,800.))/vec2(1536.,2304.)).r;
 if(mode==2.){
 float cover=smoothstep(.24,.85,Nw.y+medium*.36+stone*.24+macro*.23);
 float depth=(green||hgt>.52)?.97:clamp(.55+macro*.72+medium*.2,.15,.98);
 diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.82,.91,1.)*(.95+.08*medium+.08*stone),cover*depth);
 }
 if(wall)diffuseColor.rgb*=.68+.32*smoothstep(.15,2.5,hgt);
 `,
        )
        .replace(
          "#include <opaque_fragment>",
          `
 if(abs(kindW-8.)<.1 && mode!=2.){
    vec3 eye=normalize(posW-cameraPosition);
    vec2 drift=vec2(clockW*.36,clockW*.08);
    float ripple=grainAt(posW.xz*vec2(2.,14.)+drift*6.)+grainAt(posW.xz*4.-drift);
    vec3 reflected=reflect(eye,normalize(vec3(.056*ripple,1.,.096*ripple)));
    vec3 waterSky=panoramaAt(reflected,mode);
    outgoingLight=mix(outgoingLight,waterSky,.24+.53*pow(1.-abs(eye.y),3.));
    if(mode==4.) outgoingLight+=vec3(.24,.108,.032)*pow(max(0.,sin(posW.x*1.4+ripple*2.)),8.)*.55;
 }
 if(windowPane){
  vec3 eye=normalize(posW-cameraPosition);
  vec3 ref=reflect(eye,Nw);
  float fres=pow(1.-abs(dot(eye,Nw)),3.);
  vec2 env=ref.xz/max(.16,ref.y+.12);
  float cl=grainAt(env*2.)*.56+grainAt(env*5.)*.27+grainAt(env*12.)*.17;
  vec3 skyTint=mix(vec3(.5,.69,.84),vec3(.11,.32,.54),smoothstep(.0,.68,ref.y));
  skyTint=mix(skyTint,mix(vec3(.99,.52,.23),vec3(.22,.22,.43),smoothstep(.0,.7,ref.y)),dusk);
  skyTint+=smoothstep(.05,.31,cl)*.29;
  if(mode==4.)skyTint*=vec3(.043,.067,.14);
 if(mode==1.||mode==2.)skyTint=mix(skyTint,vec3(.29,.36,.43),.73);
 float horizon=smoothstep(.015,.09,ref.y-.12-.09*grainAt(ref.xz*22.0)-.06*grainAt(ref.xz*70.));
  if(realism>.5)skyTint=panoramaAt(ref,mode);
  vec3 mirror=mix(vec3(.034,.069,.062)*(1.+cl),skyTint,horizon);
  float room=grainAt(floor(uv/vec2(3.3,3.5))+.5);
  float lit=step(.139,room)*(.55+room)*(.85+.15*cos(hgt*1.86))*(.91+.09*sin(uv.x*10.));
  if(realism>.5){
    float shade=step(.35+room*.55,fract(hgt/3.45));
    float blinds=shade*(.7+.3*sin(hgt*64.)*farFade);
    outgoingLight=outgoingLight*(.41+.33*blinds)+vec3(.022,.028,.031)*blinds;
    mirror*=.88+.21*room;
    lit*=.78+.17*shade;
  }
  outgoingLight=mix(outgoingLight,mirror,(realism>.5?.48:.29)+fres*.41)+lit*(mode==4.?1.12:dusk*.66)*vec3(.91,.534,.19)*(.36+.64*farFade);
 }
 if(realism>.5){
    vec3 v=normalize(posW-cameraPosition);
    if(abs(kindW-6.)<.1)outgoingLight=mix(outgoingLight,panoramaAt(reflect(v,Nw),mode),.23);
    if(mode>=3.&&abs(kindW-5.)<.1)outgoingLight+=vec3(1.,.62,.26);
    if(mode==1.&&Nw.y>.55&&!green)outgoingLight+=panoramaAt(reflect(v,Nw),mode)*(.12+.52*pow(1.-abs(dot(v,Nw)),2.));
    outgoingLight*=mix(vec3(.88,.94,1.01),vec3(1.04,1.,.94),smoothstep(.03,.55,outgoingLight.g));
 }
 if(mode==1.&&Nw.y>.55){
  float wet=clamp(.44+macro*.8+stone*.25,0.,1.);
  vec3 eyeW=normalize(cameraPosition-posW);
  float sheen=pow(1.-abs(dot(eyeW,Nw)),3.);
  outgoingLight*=.55;
  vec2 grid=posW.xz*1.86;
  float seed=grainAt(floor(grid)+.5)+.5;
  float age=fract(clockW*1.62+seed*13.);
  float ring=abs(length(fract(grid)-.5)-age*.45);
  float splash=(1.-smoothstep(.008,.042,ring))*(1.-age)*step(.61,seed)*(1.-smoothstep(4.,18.,distance(posW,cameraPosition)));
  outgoingLight+=vec3(.27,.37,.49)*(sheen*(.18+.46*wet)+splash*.38)*(.8+medium*.5);
 }
 if(mode>=3.){
  if(${sha ? "false" : "true"}&&abs(posW.x+231.)<5.&&abs(posW.z-191.)<16.&&hgt<11.){
   float uplight=.14+.31*exp(-abs(hgt-7.6)*1.1);
   outgoingLight+=base*vec3(1.,.65,.32)*uplight;
   if(hgt>6.7&&hgt<8.6&&base.r>.96&&base.b<.32)outgoingLight+=vec3(.88,.56,.18);
  }
  float beam=texture2D(pools,(posW.xz*vec2(${sha ? "1.45" : "2.5"},2.5)+vec2(768.,800.))/vec2(1536.,2304.)).r;
  outgoingLight+=(.11+base)*vec3(1.,.55,.18)*beam*(1.-smoothstep(1.,6.,hgt))*(mode==4.?1.3:.52);
  if(hgt>5.37&&hgt<5.45&&base.r>.94&&base.g>.73&&base.b<.6)outgoingLight+=vec3(1.,.74,.38);
 }

 outgoingLight=pow(max(vec3(0.),outgoingLight),vec3(1.065));
 outgoingLight=outgoingLight/(1.+max(vec3(.0),outgoingLight-.76)*.58);
 #include <opaque_fragment>`,
        );
  };
}

let foliage;
const buildings = [];
function detail() {
  foliage(wx.mode.value, over);
  const opening =
    (1 - T.MathUtils.smoothstep(Math.hypot(P.x + 231, P.z - 191), 7, 17)) *
    3.63;
  for (const o of buildings) {
    if (o.name === "GateRight" || o.name === "GateLeft") {
      const offset = (o.name === "GateRight" ? 1 : -1) * opening;
      o.position.set(0.039 * offset, 0, 0.99924 * offset);
    }
    const d = o.geometry.boundingBox.distanceToPoint(cam.position);
    const lod = o.userData.lods;
    o.geometry.setDrawRange(
      0,
      over
        ? lod[1]
        : d > 340
          ? lod[2]
          : d > 135
            ? lod[1]
            : d > 55
              ? lod[0]
              : Infinity,
    );
  }
}
let prev = performance.now();
function frame(t) {
  let dt = Math.min(0.065, (t - prev) * 0.001);
  prev = t;
  let f = +!!(keys.KeyW || keys.forward) - +!!keys.KeyS,
    side = +!!keys.KeyD - +!!keys.KeyA,
    ang = theta + Math.atan2(side, f),
    run = keys.ShiftLeft || keys.ShiftRight,
    walk = (f || side) && !over;
  if (walk) {
    if (chosen && Math.hypot(P.x - chosen[2], P.z - chosen[3]) > 90)
      chosen = null;
    $("evidence").hidden = true;
    let step = ((run ? 6 : 2.75) * dt) / 2;
    for (let j = 0; j < 2; j++) {
      let x = P.x + step * Math.sin(ang),
        z = P.z - step * Math.cos(ang);
      if (ok(x, P.z) && Math.abs(floorAt(x, P.z) - floorAt(P.x, P.z)) < 0.255)
        P.x = x;
      if (ok(P.x, z) && Math.abs(floorAt(P.x, z) - floorAt(P.x, P.z)) < 0.255)
        P.z = z;
    }
    let d = -ang - player.rotation.y;
    player.rotation.y +=
      Math.atan2(Math.sin(d), Math.cos(d)) * Math.min(1, dt * 15);
    phase += dt * (run ? 12 : 8.4);
  }
  blend = T.MathUtils.lerp(blend, walk ? 1 : 0, dt * 12);
  body.position.y =
    0.89 +
    blend * 0.052 * Math.abs(Math.cos(phase)) +
    0.005 * Math.sin(t * 0.002);
  body.rotation.x = blend * (run ? -0.15 : -0.04);
  for (let { i, leg, shin, arm, hand } of limbs) {
    let a = i * Math.sin(phase) * blend;
    leg.rotation.x = a * (run ? 0.81 : 0.52) + 0.09 * blend;
    shin.rotation.x =
      -0.09 - Math.max(0, i * Math.cos(phase)) * blend * (run ? 1.1 : 0.55);
    arm.rotation.x = -a * (run ? 0.83 : 0.46);
    hand.rotation.x = 0.18 + blend * (run ? 1.05 : 0.21);
  }
  P.y = floorAt(P.x, P.z) + 0.012;
  if (over) {
    cam.position.set(
      (sha ? 0 : 5) + Math.sin(oy) * oz * 0.51,
      oz * 0.86,
      (sha ? 0 : 140) + Math.cos(oy) * oz * 0.51,
    );
    cam.lookAt(sha ? 0 : 5, 0, sha ? 0 : 140);
    light.target.position.set(0, 0, sha ? 0 : 140);
  } else {
    let dir = new V(
        -Math.sin(theta) * Math.cos(pitch),
        Math.sin(pitch),
        Math.cos(theta) * Math.cos(pitch),
      ),
      dist = zoom;
    for (let i = 0.44; i < zoom; i += 0.25)
      if (blocked(P.x + i * dir.x, P.z + i * dir.z)) {
        dist = Math.max(0.29, i - 0.26);
        break;
      }
    cam.position
      .copy(P)
      .add(new V(0, 1.42, 0))
      .addScaledVector(dir, dist);
    cam.position.y = Math.max(0.55 + P.y, cam.position.y);
    cam.lookAt(P.x, 1.42 + P.y, P.z);
    player.visible = dist > 1;
    if (pitch < -0.205) {
      const k = T.MathUtils.smoothstep(-pitch, 0.205, 0.72);
      cam.position.lerp(new V(P.x, P.y + 1.66, P.z), k);
      cam.lookAt(
        new V(P.x, 1.42 + P.y, P.z).lerp(
          cam.position.clone().addScaledVector(dir, -1),
          k,
        ),
      );
      if (k > 0.81) player.visible = false;
    }
    light.target.position.set(Math.round(P.x), 0, Math.round(P.z));
  }
  light.position
    .copy(light.target.position)
    .add(
      new V(wx.mode.value===5 ? 0.91 : -0.69, night || wx.mode.value===5 ? 0.27 : 0.87, 0.82).normalize().multiplyScalar(940),
    );
  sky.position.copy(cam.position);
  if (t - last > 75) {
    minimap();
    last = t;
  }
  life.update(dt, amount, wx.mode.value === 1, over);
  atmosphere(t);
  jets(t);
  detail();
  r.render(scene, cam);
  requestAnimationFrame(frame);
}
async function start() {
  let buf = window.campusBytes;
  delete window.campusBytes;
  if (!buf) {
    const asset = $("asset");
    const raw = atob(asset.textContent);
    asset.remove();
    const data = new Uint8Array(raw.length);
    for (let i = 0; i < data.length; i++) data[i] = raw.charCodeAt(i);
    buf = await new Response(
      new Blob([data]).stream().pipeThrough(new DecompressionStream("gzip")),
    ).arrayBuffer();
  }
  const g = await new GLTFLoader().parseAsync(buf, "");
  foliage = grove(scene, cam);
  scene.add(g.scene);
  g.scene.traverse((o) => {
    if (o.isMesh) {
      o.castShadow = o.receiveShadow = true;
      buildings.push(o);
      o.geometry.computeBoundingBox();
      addLamps(o);
      polish(o.material);
      if (o.name.startsWith("Surroundings")) surroundings.push(o);
      else if (!o.name.startsWith("Gate")) catalog(o);
    }
  });
  life = campusLife(scene, window.routes, floorAt, P, cam);
  if (opening) {
    const [name] = opening;
    chosen = records.find((row) => row[1] === name);
    jump([name, ...quick[name]]);
    if (name === "西门") {
      pitch = -0.071;
      zoom = sha ? 8 : 6.5;
    }
  } else jump(sha ? ["西门", ...quick["西门"]] : dest[0]);
  $("loading").remove();
  requestAnimationFrame(frame);
}
start().catch((err) => {
  console.error(err);
  $("loading").textContent = "校园载入失败 · " + err.message;
});
