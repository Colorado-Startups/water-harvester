import * as THREE from "./vendor/three.module.min.js";

const REPO_BASE = "https://github.com/Colorado-Startups/water-harvester/blob/main/02_challenges/";

const PALETTE = {
  navy: 0x001970,
  navyMid: 0x1e3385,
  ground: 0xf6f7fb,
  tealDeep: 0x006b72,
  vaporCyan: 0x14dfe0,
  waterSky: 0x38bdf8,
  solarGlow: 0xff5a36,
  solarDeep: 0xc43c1c,
  zeoliteGold: 0xf2b233,
  glassTint: 0xd9f2ff,
  gridMajor: 0xb0c4de,
  gridMinor: 0xd3e0ef,
};

const FORM_META = {
  pod: {
    label: "Aqua Pod · Track A Dry-Air Potable · 10% to 20% RH",
    clock: "Clock 1 to 2 · Sub-$500 Bench Rig Track",
    camRadius: 6.2,
    camElev: 0.36,
    camAzim: 0.72,
  },
  array: {
    label: "Aqua Array · 12 Cartridges + Isolated Brine Channel",
    clock: "Clock 2 · Palisade Orchard & Greenhouse Pilot",
    camRadius: 9.2,
    camElev: 0.34,
    camAzim: 0.76,
  },
  station: {
    label: "Aqua Station · Collector Bank + Dual ZLD Crystallizer Towers",
    clock: "Clock 3 Horizon · 2031 to 2046 Watershed Bank",
    camRadius: 11.4,
    camElev: 0.38,
    camAzim: 0.78,
  },
};

const SUBSYSTEMS = [
  {
    id: "collector",
    name: "Solar Collector & Desorber",
    tag: "CH-01",
    colorHex: "#FF5A36",
    clock: "Clock 1 (glazing) -> Clock 3 (rapid cycle)",
    body: "Tilted selective solar glazing heats the sorbent bed to 60 to 85 C (hydrogels/MOFs) or higher (zeolites). Every liter desorbed and condensed obeys the 0.63 kWh (2.26 MJ) latent-heat floor.",
    goal: "60 to 85 C solar swing",
    file: "CH-01_rapid_cycle_sorbent_beds.md",
  },
  {
    id: "sorbent",
    name: "Sorbent Bed Cartridge",
    tag: "CH-03",
    colorHex: "#F2B233",
    clock: "Clock 1 (zeolite 13X) -> Clock 3 (10x goal)",
    body: "Shared 600 x 400 x 65 mm tray holding food-safe aluminosilicate zeolites, UC Berkeley MOF-303, or UT Austin hygroscopic hydrogels capturing moisture from 10% to 20% RH desert air.",
    goal: "1 to 3 L/kg/day -> 10x",
    file: "CH-03_food_safe_zeolite_and_hydrogel_durability.md",
  },
  {
    id: "condenser",
    name: "Radiative Condenser & Heat Recovery",
    tag: "CH-02 / CH-05",
    colorHex: "#14DFE0",
    clock: "Clock 2 (dual-stage MIT model + sky cooling)",
    body: "Anodized dark-sky condenser fins radiate latent heat into the clear high-desert 8 to 13 um window while cascaded stages recycle condensation energy internally.",
    goal: "3 to 8 C below ambient",
    file: "CH-02_multistage_latent_heat_recovery.md",
  },
  {
    id: "brine",
    name: "ZLD Brine Desalination Channel",
    tag: "CH-04",
    colorHex: "#006B72",
    clock: "Track B · Isolated Runoff Cleanup (Clock 2/3)",
    body: "Physically separated from Track A potable drinking water on Aqua Array and Aqua Station. Evaporates salty Mancos Shale and Colorado River return runoff to recover dry mineral cakes.",
    goal: "Zero liquid discharge",
    file: "CH-04_zld_mancos_shale_desalination.md",
  },
  {
    id: "tank",
    name: "Potable Finish & Telemetry",
    tag: "CH-07 / CH-08",
    colorHex: "#38BDF8",
    clock: "Clock 1 to 2 · Sub-$500 Grand Junction Rig",
    body: "Food-grade distillate tank with calcite remineralization, UV-C LED polish, and open CSV telemetry logging liters/day, RH, temperature, and solar irradiance.",
    goal: "30 to 100 mg/L TDS",
    file: "CH-08_sub_500_bench_telemetry_rig.md",
  },
];

const canvas = document.getElementById("scene-canvas");
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true });
renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
renderer.outputColorSpace = THREE.SRGBColorSpace;

const scene = new THREE.Scene();
scene.background = new THREE.Color(PALETTE.ground);

const camera = new THREE.PerspectiveCamera(38, 16 / 9, 0.1, 100);

// Bright sunlit high-desert Colorado lighting (zero pure black shadows).
scene.add(new THREE.HemisphereLight(0xffffff, 0xcad8ec, 1.38));
const keyLight = new THREE.DirectionalLight(0xffffff, 1.48);
keyLight.position.set(9, 14, 10);
scene.add(keyLight);
const rimLight = new THREE.DirectionalLight(0xbbe8ff, 0.85);
rimLight.position.set(-8, 7, -9);
scene.add(rimLight);

const grid = new THREE.GridHelper(20, 20, PALETTE.gridMajor, PALETTE.gridMinor);
grid.position.y = -1.65;
scene.add(grid);

const rootGroup = new THREE.Group();
scene.add(rootGroup);

const raycaster = new THREE.Raycaster();
const pointer = new THREE.Vector2();

let currentForm = "pod";
let selectedSubsystem = "sorbent";
let explodeFactor = 0.18;
let pulsesOn = !window.matchMedia("(prefers-reduced-motion: reduce)").matches;
let animatedPulses = [];
let explodableParts = [];
let interactiveMeshes = [];

const orbit = {
  radius: FORM_META.pod.camRadius,
  azim: FORM_META.pod.camAzim,
  elev: FORM_META.pod.camElev,
  dragging: false,
  lastX: 0,
  lastY: 0,
  moved: false,
};

function updateCamera() {
  const x = orbit.radius * Math.cos(orbit.elev) * Math.sin(orbit.azim);
  const y = orbit.radius * Math.sin(orbit.elev);
  const z = orbit.radius * Math.cos(orbit.elev) * Math.cos(orbit.azim);
  camera.position.set(x, y, z);
  camera.lookAt(0, -0.05, 0);
}

function resizeRenderer() {
  const rect = canvas.parentElement.getBoundingClientRect();
  const w = Math.max(300, Math.floor(rect.width));
  const h = Math.max(380, Math.floor(rect.height));
  renderer.setSize(w, h, false);
  camera.aspect = w / h;
  camera.updateProjectionMatrix();
}

function disposeObject(obj) {
  if (obj.children && obj.children.length > 0) {
    for (let i = obj.children.length - 1; i >= 0; i--) {
      disposeObject(obj.children[i]);
    }
  }
  if (obj.geometry) obj.geometry.dispose();
  if (obj.material) {
    if (Array.isArray(obj.material)) obj.material.forEach((m) => m.dispose());
    else obj.material.dispose();
  }
}

function clearGroup(group) {
  while (group.children.length > 0) {
    const child = group.children[group.children.length - 1];
    group.remove(child);
    disposeObject(child);
  }
  animatedPulses = [];
  explodableParts = [];
  interactiveMeshes = [];
}

function tagPart(mesh, subsystemId, explodeVec, highlightEmissive = null) {
  mesh.userData.subsystemId = subsystemId;
  mesh.userData.basePos = mesh.position.clone();
  mesh.userData.explodeVec = explodeVec.clone();
  if (mesh.material && "emissive" in mesh.material) {
    mesh.userData.baseEmissiveHex = mesh.material.emissive.getHex();
    mesh.userData.baseEmissiveIntensity = mesh.material.emissiveIntensity;
    mesh.userData.highlightEmissiveHex =
      highlightEmissive !== null ? highlightEmissive : mesh.material.emissive.getHex() || PALETTE.vaporCyan;
  }
  explodableParts.push(mesh);
  interactiveMeshes.push(mesh);
  return mesh;
}

function makeNavyMat() {
  return new THREE.MeshStandardMaterial({
    color: PALETTE.navy,
    metalness: 0.62,
    roughness: 0.34,
  });
}

function makeTealMat() {
  return new THREE.MeshStandardMaterial({
    color: PALETTE.tealDeep,
    emissive: PALETTE.vaporCyan,
    emissiveIntensity: 0.14,
    metalness: 0.45,
    roughness: 0.32,
  });
}

function makeSolarGlassMat() {
  return new THREE.MeshPhysicalMaterial({
    color: PALETTE.glassTint,
    emissive: PALETTE.solarGlow,
    emissiveIntensity: 0.34,
    roughness: 0.14,
    metalness: 0.08,
    transparent: true,
    opacity: 0.82,
    clearcoat: 1.0,
  });
}

function makeSorbentMat() {
  return new THREE.MeshStandardMaterial({
    color: PALETTE.zeoliteGold,
    emissive: PALETTE.zeoliteGold,
    emissiveIntensity: 0.24,
    roughness: 0.56,
    metalness: 0.08,
  });
}

function makeTankMat() {
  return new THREE.MeshPhysicalMaterial({
    color: PALETTE.waterSky,
    emissive: PALETTE.vaporCyan,
    emissiveIntensity: 0.26,
    roughness: 0.18,
    metalness: 0.06,
    transparent: true,
    opacity: 0.88,
    clearcoat: 0.8,
  });
}

function addPulse(start, end, colorHex, speed, phase) {
  const geo = new THREE.SphereGeometry(0.068, 12, 12);
  const mat = new THREE.MeshBasicMaterial({ color: colorHex });
  const sphere = new THREE.Mesh(geo, mat);
  rootGroup.add(sphere);
  animatedPulses.push({ mesh: sphere, start, end, speed, phase });
}

function buildAquaPod() {
  // Base deck and four structural legs.
  const deck = new THREE.Mesh(new THREE.BoxGeometry(2.3, 0.14, 1.8), makeNavyMat());
  deck.position.set(0, -1.56, 0);
  rootGroup.add(tagPart(deck, "tank", new THREE.Vector3(0, -0.45, 0), PALETTE.waterSky));

  for (const sx of [-0.95, 0.95]) {
    for (const sz of [-0.72, 0.72]) {
      const leg = new THREE.Mesh(new THREE.BoxGeometry(0.12, 1.15, 0.12), makeNavyMat());
      leg.position.set(sx, -0.95, sz);
      rootGroup.add(tagPart(leg, "condenser", new THREE.Vector3(sx * 0.25, -0.25, sz * 0.25), PALETTE.vaporCyan));
    }
  }

  // Potable water storage tank with glowing fill level.
  const tank = new THREE.Mesh(new THREE.CylinderGeometry(0.54, 0.54, 0.92, 28), makeTankMat());
  tank.position.set(0, -1.0, 0.05);
  rootGroup.add(tagPart(tank, "tank", new THREE.Vector3(0, -0.5, 0.65), PALETTE.waterSky));

  const tankCap = new THREE.Mesh(new THREE.CylinderGeometry(0.57, 0.57, 0.08, 28), makeNavyMat());
  tankCap.position.set(0, -0.52, 0.05);
  rootGroup.add(tagPart(tankCap, "tank", new THREE.Vector3(0, -0.35, 0.65), PALETTE.waterSky));

  // Layered zeolite / MOF sorbent bed trays inside tilted frame.
  for (let i = 0; i < 2; i++) {
    const tray = new THREE.Mesh(new THREE.BoxGeometry(1.95, 0.14, 1.3), makeSorbentMat());
    tray.position.set(0, -0.02 + i * 0.3, -0.05);
    tray.rotation.x = 0.34;
    rootGroup.add(tagPart(tray, "sorbent", new THREE.Vector3(0, 0.25 + i * 0.38, 0.35), PALETTE.zeoliteGold));
  }

  // Tilted solar glass collector housing.
  const solarFrame = new THREE.Mesh(new THREE.BoxGeometry(2.2, 0.1, 1.55), makeNavyMat());
  solarFrame.position.set(0, 0.68, -0.1);
  solarFrame.rotation.x = 0.34;
  rootGroup.add(tagPart(solarFrame, "collector", new THREE.Vector3(0, 0.95, 0.2), PALETTE.solarGlow));

  const solarGlass = new THREE.Mesh(new THREE.BoxGeometry(2.02, 0.07, 1.38), makeSolarGlassMat());
  solarGlass.position.set(0, 0.74, -0.08);
  solarGlass.rotation.x = 0.34;
  rootGroup.add(tagPart(solarGlass, "collector", new THREE.Vector3(0, 1.18, 0.25), PALETTE.solarGlow));

  // Dark-sky radiative condenser fins on the rear side.
  for (let f = -4; f <= 4; f++) {
    const fin = new THREE.Mesh(new THREE.BoxGeometry(0.08, 1.18, 0.42), makeTealMat());
    fin.position.set(f * 0.23, -0.1, -0.92);
    rootGroup.add(tagPart(fin, "condenser", new THREE.Vector3(f * 0.05, 0.15, -0.95), PALETTE.vaporCyan));
  }

  const header = new THREE.Mesh(new THREE.BoxGeometry(2.08, 0.14, 0.2), makeNavyMat());
  header.position.set(0, 0.54, -0.9);
  rootGroup.add(tagPart(header, "condenser", new THREE.Vector3(0, 0.45, -0.95), PALETTE.vaporCyan));

  // Animated solar-to-sorbent-to-condenser-to-tank vapor pulses.
  addPulse(new THREE.Vector3(-0.6, 1.25, 0.45), new THREE.Vector3(-0.2, 0.2, 0.0), PALETTE.solarGlow, 0.45, 0.0);
  addPulse(new THREE.Vector3(0.55, 1.25, 0.45), new THREE.Vector3(0.2, 0.2, 0.0), PALETTE.solarGlow, 0.52, 0.4);
  addPulse(new THREE.Vector3(0, 0.28, -0.25), new THREE.Vector3(0, 0.35, -0.92), PALETTE.vaporCyan, 0.58, 0.2);
  addPulse(new THREE.Vector3(0, 0.35, -0.92), new THREE.Vector3(0, -0.95, 0.05), PALETTE.waterSky, 0.48, 0.65);
}

function buildAquaArray() {
  // Structural rack base supporting 3 modular AWH bays.
  const pad = new THREE.Mesh(new THREE.BoxGeometry(5.6, 0.14, 3.6), makeNavyMat());
  pad.position.set(0, -1.56, 0.2);
  rootGroup.add(tagPart(pad, "tank", new THREE.Vector3(0, -0.4, 0), PALETTE.waterSky));

  for (let b = -1; b <= 1; b++) {
    const x = b * 1.75;

    // Uprights
    for (const sx of [-0.68, 0.68]) {
      const post = new THREE.Mesh(new THREE.BoxGeometry(0.1, 2.2, 0.1), makeNavyMat());
      post.position.set(x + sx, -0.42, -0.55);
      rootGroup.add(tagPart(post, "condenser", new THREE.Vector3(b * 0.35, 0, -0.3), PALETTE.vaporCyan));
    }

    // Two stacked sorbent cartridge trays per bay.
    for (let t = 0; t < 2; t++) {
      const tray = new THREE.Mesh(new THREE.BoxGeometry(1.42, 0.14, 1.1), makeSorbentMat());
      tray.position.set(x, -0.38 + t * 0.48, -0.35);
      tray.rotation.x = 0.3;
      rootGroup.add(tagPart(tray, "sorbent", new THREE.Vector3(b * 0.35, 0.25 + t * 0.32, 0.35), PALETTE.zeoliteGold));
    }

    // Tilted solar collector hood per bay.
    const glass = new THREE.Mesh(new THREE.BoxGeometry(1.5, 0.08, 1.25), makeSolarGlassMat());
    glass.position.set(x, 0.65, -0.38);
    glass.rotation.x = 0.3;
    rootGroup.add(tagPart(glass, "collector", new THREE.Vector3(b * 0.35, 1.05, 0.25), PALETTE.solarGlow));

    // Condenser fin strip behind each bay.
    for (let f = -2; f <= 2; f++) {
      const fin = new THREE.Mesh(new THREE.BoxGeometry(0.08, 1.2, 0.36), makeTealMat());
      fin.position.set(x + f * 0.26, -0.15, -1.12);
      rootGroup.add(tagPart(fin, "condenser", new THREE.Vector3(b * 0.35, 0.1, -0.85), PALETTE.vaporCyan));
    }

    addPulse(new THREE.Vector3(x, 0.2, -0.4), new THREE.Vector3(x, 0.15, -1.1), PALETTE.vaporCyan, 0.55, (b + 1) * 0.28);
    addPulse(new THREE.Vector3(x, -0.5, -1.0), new THREE.Vector3(2.25, -0.95, 0.15), PALETTE.waterSky, 0.42, (b + 1) * 0.33);
  }

  // Potable header tank (Track A isolated).
  const potableTank = new THREE.Mesh(new THREE.CylinderGeometry(0.45, 0.45, 1.35, 24), makeTankMat());
  potableTank.position.set(2.35, -0.82, 0.15);
  rootGroup.add(tagPart(potableTank, "tank", new THREE.Vector3(0.95, 0, 0.2), PALETTE.waterSky));

  // Physically separated Track B solar interfacial brine desalination channel in front.
  const brineWalls = new THREE.Mesh(new THREE.BoxGeometry(5.1, 0.34, 1.15), makeNavyMat());
  brineWalls.position.set(0, -1.32, 1.35);
  rootGroup.add(tagPart(brineWalls, "brine", new THREE.Vector3(0, -0.15, 1.05), PALETTE.vaporCyan));

  const brineSurface = new THREE.Mesh(new THREE.BoxGeometry(4.86, 0.14, 0.92), makeTealMat());
  brineSurface.position.set(0, -1.16, 1.35);
  rootGroup.add(tagPart(brineSurface, "brine", new THREE.Vector3(0, 0.05, 1.05), PALETTE.vaporCyan));

  const brineCover = new THREE.Mesh(new THREE.BoxGeometry(4.92, 0.06, 0.98), makeSolarGlassMat());
  brineCover.position.set(0, -0.96, 1.35);
  brineCover.rotation.x = -0.14;
  rootGroup.add(tagPart(brineCover, "brine", new THREE.Vector3(0, 0.48, 1.18), PALETTE.solarGlow));

  addPulse(new THREE.Vector3(-2.1, -1.05, 1.35), new THREE.Vector3(2.1, -1.05, 1.35), PALETTE.vaporCyan, 0.34, 0.1);
}

function buildAquaStation() {
  // Watershed base pad.
  const pad = new THREE.Mesh(new THREE.BoxGeometry(7.8, 0.16, 5.2), makeNavyMat());
  pad.position.set(0, -1.56, 0);
  rootGroup.add(tagPart(pad, "condenser", new THREE.Vector3(0, -0.45, 0), PALETTE.vaporCyan));

  // Multi-row solar collector bank + sorbent decks.
  for (let row = 0; row < 2; row++) {
    for (let col = -1; col <= 1; col++) {
      const x = -1.6 + col * 1.45;
      const z = -1.35 + row * 1.42;

      const bed = new THREE.Mesh(new THREE.BoxGeometry(1.25, 0.18, 0.95), makeSorbentMat());
      bed.position.set(x, -0.78 + row * 0.1, z);
      bed.rotation.x = 0.28;
      rootGroup.add(tagPart(bed, "sorbent", new THREE.Vector3(col * 0.3, 0.25 + row * 0.2, z * 0.28), PALETTE.zeoliteGold));

      const glass = new THREE.Mesh(new THREE.BoxGeometry(1.32, 0.08, 1.02), makeSolarGlassMat());
      glass.position.set(x, -0.42 + row * 0.1, z);
      glass.rotation.x = 0.28;
      rootGroup.add(tagPart(glass, "collector", new THREE.Vector3(col * 0.3, 0.85 + row * 0.2, z * 0.28), PALETTE.solarGlow));
    }
  }

  // Rear radiative condenser wall.
  for (let f = -7; f <= 2; f++) {
    const fin = new THREE.Mesh(new THREE.BoxGeometry(0.1, 1.45, 0.38), makeTealMat());
    fin.position.set(f * 0.42 - 0.1, -0.75, -2.28);
    rootGroup.add(tagPart(fin, "condenser", new THREE.Vector3(0, 0.2, -1.0), PALETTE.vaporCyan));
  }

  // Dual-loop ZLD crystallizer towers (Track B mineral recovery).
  for (let t = 0; t < 2; t++) {
    const tz = -0.85 + t * 1.55;
    const tower = new THREE.Mesh(new THREE.CylinderGeometry(0.54, 0.62, 2.75, 28), makeTealMat());
    tower.position.set(1.75, -0.1, tz);
    rootGroup.add(tagPart(tower, "brine", new THREE.Vector3(0.65, 0.25, (t - 0.5) * 0.6), PALETTE.vaporCyan));

    const crown = new THREE.Mesh(new THREE.CylinderGeometry(0.42, 0.54, 0.32, 24), makeNavyMat());
    crown.position.set(1.75, 1.42, tz);
    rootGroup.add(tagPart(crown, "brine", new THREE.Vector3(0.65, 0.65, (t - 0.5) * 0.6), PALETTE.vaporCyan));

    addPulse(new THREE.Vector3(1.75, -1.2, tz), new THREE.Vector3(1.75, 1.35, tz), PALETTE.solarGlow, 0.38, t * 0.5);
  }

  // Isolated Track B evaporation basin in front of collector bank.
  const basin = new THREE.Mesh(new THREE.BoxGeometry(4.4, 0.28, 0.95), makeTealMat());
  basin.position.set(-1.55, -1.32, 1.75);
  rootGroup.add(tagPart(basin, "brine", new THREE.Vector3(-0.3, 0, 1.0), PALETTE.vaporCyan));

  // Elevated potable storage cisterns (Track A water bank).
  for (let c = 0; c < 2; c++) {
    const cz = -0.7 + c * 1.4;
    const legs = new THREE.Mesh(new THREE.BoxGeometry(0.95, 0.85, 0.95), makeNavyMat());
    legs.position.set(3.2, -1.06, cz);
    rootGroup.add(tagPart(legs, "tank", new THREE.Vector3(1.15, -0.2, (c - 0.5) * 0.45), PALETTE.waterSky));

    const cistern = new THREE.Mesh(new THREE.CylinderGeometry(0.56, 0.56, 1.45, 28), makeTankMat());
    cistern.position.set(3.2, 0.08, cz);
    rootGroup.add(tagPart(cistern, "tank", new THREE.Vector3(1.25, 0.42, (c - 0.5) * 0.45), PALETTE.waterSky));

    addPulse(new THREE.Vector3(-1.5, -0.5, -2.2), new THREE.Vector3(3.2, 0.2, cz), PALETTE.waterSky, 0.32, c * 0.45);
  }

  addPulse(new THREE.Vector3(-1.55, -1.15, 1.75), new THREE.Vector3(1.75, -0.95, 0.7), PALETTE.vaporCyan, 0.36, 0.2);
}

function applyExplode() {
  for (const part of explodableParts) {
    part.position.copy(part.userData.basePos).addScaledVector(part.userData.explodeVec, explodeFactor);
  }
}

function applyHighlight() {
  for (const mesh of interactiveMeshes) {
    const isHit = mesh.userData.subsystemId === selectedSubsystem;
    if (mesh.material && "emissive" in mesh.material && "baseEmissiveHex" in mesh.userData) {
      if (isHit) {
        mesh.material.emissive.setHex(mesh.userData.highlightEmissiveHex);
        mesh.material.emissiveIntensity = Math.max(mesh.userData.baseEmissiveIntensity + 0.36, 0.55);
      } else {
        mesh.material.emissive.setHex(mesh.userData.baseEmissiveHex);
        mesh.material.emissiveIntensity = mesh.userData.baseEmissiveIntensity;
      }
    }
  }
  document.querySelectorAll(".sub-btn").forEach((btn) => {
    const selected = btn.dataset.id === selectedSubsystem;
    btn.classList.toggle("selected", selected);
    btn.setAttribute("aria-pressed", String(selected));
  });
}

function showSubsystemDetail(id) {
  selectedSubsystem = id;
  const sub = SUBSYSTEMS.find((s) => s.id === id) || SUBSYSTEMS[0];
  document.getElementById("detail-clock").textContent = sub.clock;
  document.getElementById("detail-title").textContent = sub.name;
  document.getElementById("detail-body").textContent = sub.body;
  document.getElementById("detail-goal").textContent = sub.goal;
  document.getElementById("detail-challenge").textContent = sub.tag;
  document.getElementById("detail-link").href = `${REPO_BASE}${sub.file}`;
  applyHighlight();
}

function buildForm(formKey) {
  currentForm = formKey;
  clearGroup(rootGroup);
  if (formKey === "pod") buildAquaPod();
  else if (formKey === "array") buildAquaArray();
  else buildAquaStation();

  const meta = FORM_META[formKey];
  document.getElementById("form-badge").textContent = meta.label;
  document.getElementById("clock-badge").textContent = meta.clock;
  rootGroup.rotation.y = 0;
  orbit.radius = meta.camRadius;
  orbit.elev = meta.camElev;
  orbit.azim = meta.camAzim;
  updateCamera();
  applyExplode();
  applyHighlight();

  document.querySelectorAll(".tab").forEach((tab) => {
    const active = tab.dataset.form === formKey;
    tab.classList.toggle("active", active);
    tab.setAttribute("aria-selected", String(active));
  });
}

function populateSidebar() {
  const list = document.getElementById("subsystem-list");
  list.replaceChildren();
  for (const sub of SUBSYSTEMS) {
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = "sub-btn";
    btn.dataset.id = sub.id;
    btn.setAttribute("aria-pressed", String(sub.id === selectedSubsystem));

    const left = document.createElement("span");
    left.className = "sub-label";

    const dot = document.createElement("span");
    dot.className = "dot";
    dot.style.backgroundColor = sub.colorHex;
    left.appendChild(dot);
    left.appendChild(document.createTextNode(sub.name));

    const tag = document.createElement("span");
    tag.className = "tag";
    tag.textContent = sub.tag;

    btn.appendChild(left);
    btn.appendChild(tag);
    btn.addEventListener("click", () => showSubsystemDetail(sub.id));
    list.appendChild(btn);
  }
}

document.querySelectorAll(".tab").forEach((tab) => {
  tab.addEventListener("click", () => buildForm(tab.dataset.form));
});

const explodeRange = document.getElementById("explode-range");
const explodeValue = document.getElementById("explode-value");
explodeRange.addEventListener("input", () => {
  explodeFactor = Number(explodeRange.value) / 100;
  explodeValue.textContent = `${explodeRange.value}%`;
  applyExplode();
});

const togglePulsesBtn = document.getElementById("toggle-pulses");
function syncPulseBtn() {
  togglePulsesBtn.setAttribute("aria-pressed", String(pulsesOn));
  togglePulsesBtn.textContent = pulsesOn ? "Pulses: On" : "Pulses: Off";
}
togglePulsesBtn.addEventListener("click", () => {
  pulsesOn = !pulsesOn;
  syncPulseBtn();
});
syncPulseBtn();

const reducedMotionQuery = window.matchMedia("(prefers-reduced-motion: reduce)");
reducedMotionQuery.addEventListener("change", (ev) => {
  if (ev.matches) {
    pulsesOn = false;
    syncPulseBtn();
  }
});

document.getElementById("reset-camera").addEventListener("click", () => {
  const meta = FORM_META[currentForm];
  rootGroup.rotation.y = 0;
  orbit.radius = meta.camRadius;
  orbit.elev = meta.camElev;
  orbit.azim = meta.camAzim;
  updateCamera();
});

canvas.addEventListener("pointerdown", (e) => {
  orbit.dragging = true;
  orbit.moved = false;
  orbit.lastX = e.clientX;
  orbit.lastY = e.clientY;
  canvas.setPointerCapture(e.pointerId);
});

canvas.addEventListener("pointermove", (e) => {
  if (!orbit.dragging) return;
  const dx = e.clientX - orbit.lastX;
  const dy = e.clientY - orbit.lastY;
  if (Math.abs(dx) + Math.abs(dy) > 2) orbit.moved = true;
  orbit.azim -= dx * 0.008;
  orbit.elev = Math.max(-0.22, Math.min(1.25, orbit.elev + dy * 0.007));
  orbit.lastX = e.clientX;
  orbit.lastY = e.clientY;
  updateCamera();
});

canvas.addEventListener("pointercancel", () => {
  orbit.dragging = false;
});

canvas.addEventListener("pointerup", (e) => {
  orbit.dragging = false;
  if (!orbit.moved) {
    const rect = canvas.getBoundingClientRect();
    if (rect.width <= 0 || rect.height <= 0) return;
    pointer.x = ((e.clientX - rect.left) / rect.width) * 2 - 1;
    pointer.y = -((e.clientY - rect.top) / rect.height) * 2 + 1;
    raycaster.setFromCamera(pointer, camera);
    const hits = raycaster.intersectObjects(interactiveMeshes, false);
    if (hits.length > 0 && hits[0].object.userData.subsystemId) {
      showSubsystemDetail(hits[0].object.userData.subsystemId);
    }
  }
});

canvas.addEventListener(
  "wheel",
  (e) => {
    e.preventDefault();
    orbit.radius = Math.max(3.6, Math.min(18.0, orbit.radius + e.deltaY * 0.005));
    updateCamera();
  },
  { passive: false }
);

window.addEventListener("resize", resizeRenderer);

populateSidebar();
resizeRenderer();
buildForm("pod");
showSubsystemDetail("sorbent");

let lastTime = performance.now();
function animate(now) {
  requestAnimationFrame(animate);
  const dt = Math.max(0, Math.min(0.05, (now - lastTime) / 1000));
  lastTime = now;

  if (pulsesOn) {
    const tSec = now * 0.001;
    for (const p of animatedPulses) {
      p.mesh.visible = true;
      const u = (tSec * p.speed + p.phase) % 1.0;
      p.mesh.position.lerpVectors(p.start, p.end, u);
    }
    rootGroup.rotation.y += dt * 0.06;
  } else {
    for (const p of animatedPulses) {
      p.mesh.visible = false;
    }
  }
  renderer.render(scene, camera);
}
requestAnimationFrame(animate);
