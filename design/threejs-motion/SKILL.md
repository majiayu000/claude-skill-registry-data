---
name: threejs-motion
description: three.js 로 웹 페이지에 3D · 움직임(배경 장면 · 떠다니는 물체 · 마우스에 반응하는 효과)을 넣을 때의 뼈대와 규율. 랜딩 · 소개 · 데모 페이지에 「three.js 로」 · 「3D 애니메이션」 · 「WebGL」을 부탁받았을 때. frontend-design 과 같이 쓴다 — 무엇을 보여 줄지는 디자인이 정하고, 이 스킬은 그것을 가볍고 안전하게 움직이게 한다.
---

# three.js 로 움직임 넣기

## 0. 디자인 먼저 (frontend-design 과 짝)

`frontend-design` 을 먼저 읽고 **대표 요소 하나**를 정한다. three.js 는 그 하나를 맡는다.
- 장면은 주제의 세계에서 고른다(빵집이면 밀밭 · 밀가루 · 반죽, 카페면 김 · 원두). 아무 주제에나 붙는 「떠다니는 구 · 입자 은하」는 쓰지 않는다.
- 색은 디자인에서 정한 hex 를 그대로 재질에 쓴다(`new THREE.Color('#1B2140')` — 색 공간 변환은 three 가 한다).
- 3D 는 첫 화면 한 곳에만. 아래 구역까지 장면을 늘어놓지 않는다. 글이 주인공인 구역에서는 움직임을 멈추거나 뺀다.

## 1. 불러오기 — 바깥 주소 없이

저장소에 `vendor/three.module.js` 가 있으면 그것을 쓴다. CDN 은 쓰지 않는다.
**importmap 으로 `'three'` 라는 이름을 로컬 파일에 잇는다** — 그러면 다른 three.js 스킬(`threejs-*`)과 공식 예제의
`import … from 'three'` 를 고치지 않고 그대로 쓸 수 있다. 그 스킬들에 나오는 jsdelivr · unpkg 주소는 쓰지 않는다.

```html
<canvas id="scene" aria-hidden="true"></canvas>
<script type="importmap">
  { "imports": { "three": "./vendor/three.module.js" } }
</script>
<script type="module">
  import * as THREE from 'three';
</script>
```

- importmap 은 **모듈 스크립트보다 먼저** 와야 한다. `'three/addons/…'`(OrbitControls 등)는 `vendor/` 에 그 파일이 실제로 있을 때만 importmap 에 한 줄 더 잇는다.

- `three.module.js` 는 같은 폴더의 `three.core.js` 를 스스로 부른다. 두 파일을 고치거나 옮기지 않는다.
- **three 파일을 열어 읽지 않는다**(1MB 넘음 · 걸음만 버린다). 아래 이름들은 모두 `THREE.` 으로 바로 쓸 수 있다:
  `Scene PerspectiveCamera OrthographicCamera WebGLRenderer Color Fog FogExp2 Group Mesh InstancedMesh Points
  BufferGeometry BufferAttribute PlaneGeometry BoxGeometry SphereGeometry CylinderGeometry ConeGeometry CapsuleGeometry
  MeshBasicMaterial MeshLambertMaterial MeshStandardMaterial PointsMaterial ShaderMaterial
  AmbientLight HemisphereLight DirectionalLight PointLight Object3D Matrix4 Vector2 Vector3 Quaternion Euler MathUtils
  CanvasTexture SRGBColorSpace DoubleSide AdditiveBlending`
- `examples/jsm/…`(OrbitControls · GLTFLoader · 후처리)는 vendor 에 없으면 쓰지 않는다. 없는 것을 import 하면 페이지 전체가 멈춘다.
- **`file://` 로 열면 모듈 import 가 막힌다**(브라우저 보안). 확인은 그 폴더에서 `python -m http.server 8000` 으로 띄워 `http://localhost:8000` 에서 한다. 사람에게 줄 답에도 이 한 줄을 적는다.

## 2. 뼈대 (이대로 시작해서 장면만 바꾼다)

```js
const canvas = document.getElementById('scene');
const reduce = matchMedia('(prefers-reduced-motion: reduce)');
let renderer;
try {
  renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true });
} catch (e) {
  document.documentElement.classList.add('no-webgl');   // CSS 로 정지 그림 · 그라데이션을 대신 보인다
  throw e;
}
renderer.setPixelRatio(Math.min(devicePixelRatio, 2));   // 휴대폰 고해상도에서 4배 그리기를 막는다

const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(45, 1, 0.1, 200);

function resize() {
  const w = canvas.clientWidth, h = canvas.clientHeight;
  renderer.setSize(w, h, false);
  camera.aspect = w / h;
  camera.updateProjectionMatrix();
}
addEventListener('resize', resize);
resize();

const pointer = new THREE.Vector2();
addEventListener('pointermove', (e) => {
  pointer.set(e.clientX / innerWidth * 2 - 1, -(e.clientY / innerHeight) * 2 + 1);
}, { passive: true });

let start = performance.now();
function frame(now) {
  const t = (now - start) / 1000;
  update(t);                     // 장면마다 여기만 쓴다
  renderer.render(scene, camera);
}
function play() { reduce.matches ? renderer.setAnimationLoop(null) : renderer.setAnimationLoop(frame); }
reduce.addEventListener('change', () => { play(); frame(performance.now()); });
document.addEventListener('visibilitychange', () => {
  document.hidden ? renderer.setAnimationLoop(null) : play();
});

// … 여기에 장면(3절의 물체 · 빛 · 카메라 위치 · update 함수)을 만든다 …

// ★ 반드시 **맨 끝**에서 시작한다. 장면을 만들기 전에 부르면 `const` 로 만든 물체를 아직 못 써서
//   「Cannot access … before initialization」으로 페이지 전체가 멈춘다.
play();
frame(performance.now());        // 움직임 줄이기면 이 한 장이 정지 그림이 된다
```

CSS: 캔버스는 첫 화면 뒤에 깔고 글을 가리지 않게 한다.

```css
#scene { position: absolute; inset: 0; width: 100%; height: 100%; display: block; pointer-events: none; }
.hero { position: relative; min-height: 100svh; overflow: hidden; }
.hero > :not(#scene) { position: relative; }   /* 제목이 캔버스 위로 */
```

## 3. 많은 물체는 InstancedMesh 하나로

같은 모양 수백~수천 개(풀 · 이삭 · 별 · 빵 부스러기)는 `Mesh` 를 개수만큼 만들지 않는다 — 그리기 호출이 개수만큼 늘어 느려진다.

```js
const COUNT = innerWidth < 700 ? 1500 : 4000;          // 휴대폰은 줄인다
const geo = new THREE.CylinderGeometry(0.01, 0.015, 1, 4, 4);
geo.translate(0, 0.5, 0);                                // 밑동을 원점에 — 흔들림이 뿌리에서 시작
const mat = new THREE.MeshLambertMaterial({ color: '#E3B04B' });
const field = new THREE.InstancedMesh(geo, mat, COUNT);
const base = [], m = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler();
for (let i = 0; i < COUNT; i++) {
  base.push({ x: (Math.random() - .5) * 40, z: -Math.random() * 30, h: 0.6 + Math.random() * 0.6, p: Math.random() * 6.28 });
}
scene.add(field);

function update(t) {
  const wind = 0.25 + pointer.x * 0.15;                  // 마우스로 바람 방향이 살짝 바뀐다
  for (let i = 0; i < COUNT; i++) {
    const b = base[i];
    e.set(Math.sin(t * 1.3 + b.p + b.x * 0.3) * 0.12 + wind * 0.3, 0, Math.cos(t + b.p) * 0.05);
    q.setFromEuler(e);
    m.compose(new THREE.Vector3(b.x, 0, b.z), q, new THREE.Vector3(1, b.h, 1));
    field.setMatrixAt(i, m);
  }
  field.instanceMatrix.needsUpdate = true;
}
```

- 1만 개를 넘기면 매 프레임 행렬 계산이 무거워진다 — 그때는 `ShaderMaterial`(정점 셰이더에서 흔들기)로 옮긴다. 4천 개까지는 위 방법으로 충분하다.
- 위치 · 크기 벡터는 반복문 밖에서 하나씩 만들어 재사용하면 더 가볍다(위 예시는 읽기 쉽게 썼다).

## 4. 분위기는 싸게

- 하늘 그라데이션은 three 로 그리지 않는다 — 캔버스 뒤 CSS `linear-gradient` 가 싸고 선명하다(`alpha: true` 렌더러).
- 깊이감은 `scene.fog = new THREE.Fog('#1B2140', 8, 35)` 한 줄. 그림자(`shadowMap`)는 켜지 않는다.
- 빛은 `HemisphereLight` 하나 + `DirectionalLight` 하나면 된다. `MeshStandardMaterial` 보다 `MeshLambertMaterial` 이 가볍다.
- 글자는 three 로 만들지 않는다(무겁고 접근성이 없다) — 제목은 HTML 로 캔버스 위에 둔다.

## 5. 지킬 것

- **움직임 줄이기 설정**이면 애니메이션을 돌리지 않고 한 장만 그린다(뼈대에 들어 있음).
- **탭이 숨으면 멈춘다**(배터리 · 다른 탭 속도).
- **WebGL 이 없으면** 페이지는 그대로 읽혀야 한다 — 캔버스 없이도 제목 · 본문 · 연락처가 다 보이는지 확인한다.
- 캔버스는 `aria-hidden="true"` · `pointer-events: none`(장식이다 — 버튼 · 링크 클릭을 가로채지 않는다).
- 첫 화면 아래 구역은 three 없이 HTML · CSS 만. 스크롤에 맞춰 3D 를 계속 그리지 않는다.

## 6. 더 깊이 필요하면 (골라 읽기)

이 스킬로 모자랄 때만 하나씩 `skill_read` 로 연다(각 20~30KB — 한꺼번에 열지 않는다). 예시의 import 는 위 importmap 덕에 그대로 쓴다.
- 셰이더로 수만 개를 흔들기 · 물결 · 빛나는 효과 → `threejs-shaders`
- 느리다 · 휴대폰에서 끊긴다 → `threejs-performance`
- 마우스 · 터치로 물체 고르기, 드래그 → `threejs-interaction`
- 재질 · 빛 · 색감 → `threejs-materials` · `threejs-lighting`
- 블룸 같은 후처리 → `threejs-postprocessing`(addons 파일이 vendor 에 있어야 한다)
- 모델(.glb) 불러오기 → `threejs-loaders`(GLTFLoader 파일이 vendor 에 있어야 한다)

## 7. 끝내기 전 확인

1. 그 폴더에서 `python -m http.server 8000` → 브라우저로 `http://localhost:8000/` 을 연다(file:// 아님).
2. 콘솔 오류 0 인지 본다 — 특히 `Failed to resolve module specifier` · `does not provide an export named` 는 import 경로 · 이름 실수다.
3. 화면을 찍어 본다: 장면이 보이고, 제목이 장면 위에 읽히고, 휴대폰 폭(375px)에서도 글이 가려지지 않는가.
4. 확인 명령(check)이 따로 있으면 그것이 끝 판정이다. 위 1~3 은 그 전에 사람이 볼 화면을 지키는 것이다.
