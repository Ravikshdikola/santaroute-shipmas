"use strict";

(() => {
  const hero = document.getElementById("hero");
  const stage = document.getElementById("route-stage");
  const canvas = document.getElementById("route-scene");
  const toggle = document.getElementById("scene-toggle");
  const context = canvas?.getContext("2d");
  if (!hero || !stage || !context || !toggle) return;

  const motion = matchMedia("(prefers-reduced-motion: reduce)");
  const scene = { width: 560, height: 300 };
  const stations = [
    { x: 57, y: 228, period: "morning", color: "#ffce90" },
    { x: 192, y: 143, period: "lunch", color: "#a5f5c9" },
    { x: 346, y: 184, period: "afternoon", color: "#ffc2af" },
    { x: 506, y: 85, period: "evening", color: "#c6d5ff" },
  ];
  const groupColors = { solo: "#ffe6b2", friends: "#a4f5cc", couple: "#ffadd1", family: "#bdd4ff" };
  const particles = Array.from({ length: 32 }, (_, index) => ({
    x: 24 + (index * 117) % 520,
    y: 14 + (index * 73) % 268,
    radius: 0.65 + (index % 4) * 0.36,
    phase: index * 0.83,
  }));

  function segment(start, end) {
    const path = new Path2D();
    const midpoint = (start.x + end.x) / 2;
    path.moveTo(start.x, start.y);
    path.bezierCurveTo(midpoint, start.y, midpoint, end.y, end.x, end.y);
    return path;
  }

  const segments = stations.slice(1).map((end, index) => segment(stations[index], end));
  const route = new Path2D();
  for (const path of segments) route.addPath(path);

  let width = 0;
  let height = 0;
  let pixelRatio = 1;
  let visible = false;
  let paused = false;
  let frame = 0;
  let previousFrame = 0;
  let elapsed = 0.8;
  let progress = 0.07;
  let activeIndex = 0;
  let jumpFrom = 0;
  let jumpStarted = -1;
  const parallax = { x: 0, y: 0, targetX: 0, targetY: 0 };

  function dot(x, y, radius, color) {
    context.fillStyle = color;
    context.beginPath();
    context.arc(x, y, radius, 0, Math.PI * 2);
    context.fill();
  }

  function drawStation(station, index, time) {
    const { x, y, color } = station;
    const active = index === activeIndex;
    const pulse = 0.5 + 0.5 * Math.sin(time * 3 - index);
    const lift = y - (active ? 34 : 21) - pulse * 4;
    const size = active ? 12 : 7;

    context.shadowColor = color;
    context.shadowBlur = active ? 20 : 10;
    context.globalAlpha = active ? 1 : 0.82;
    dot(x, y, active ? 5.6 : 3.8, color);
    context.shadowBlur = 0;
    context.lineWidth = 1.15;
    context.strokeStyle = color;
    context.beginPath();
    context.moveTo(x, y - 5);
    context.lineTo(x, lift + size);
    context.stroke();

    context.save();
    context.translate(x, lift);
    context.rotate(Math.PI / 4);
    context.fillStyle = "#142f32";
    context.fillRect(-size / 2 - 3, -size / 2 - 3, size + 6, size + 6);
    context.strokeRect(-size / 2 - 3, -size / 2 - 3, size + 6, size + 6);
    context.fillStyle = color;
    context.fillRect(-size / 2 + 1, -size / 2 + 1, size - 2, size - 2);
    context.restore();

    if (active) {
      context.globalAlpha = 0.35 + pulse * 0.25;
      context.beginPath();
      context.ellipse(x, y, 16 + pulse * 4, 7 + pulse * 3, 0, 0, Math.PI * 2);
      context.stroke();
    }
    context.globalAlpha = 1;
  }

  function pointAt(position) {
    const distance = Math.max(0, Math.min(0.99999, position)) * (stations.length - 1);
    const index = Math.floor(distance);
    const fraction = distance - index;
    const start = stations[index];
    const end = stations[index + 1];
    const progressX = fraction ** 3 + 1.5 * (1 - fraction) * fraction;
    const progressY = fraction ** 2 * (3 - 2 * fraction);
    return [start.x + (end.x - start.x) * progressX, start.y + (end.y - start.y) * progressY];
  }

  function drawRoute(time, groupColor) {
    context.strokeStyle = "#071c25";
    context.lineWidth = 8;
    context.globalAlpha = 0.78;
    context.stroke(route);
    context.strokeStyle = groupColor;
    context.lineWidth = 2.4;
    context.globalAlpha = 0.85;
    context.stroke(route);

    context.lineWidth = 1.3;
    context.strokeStyle = "#fffaf2";
    context.setLineDash([2, 13]);
    context.lineDashOffset = -time * 29;
    context.stroke(route);
    context.setLineDash([]);

    const jumpProgress = (elapsed - jumpStarted) / 0.8;
    const jumping = jumpStarted >= 0 && jumpProgress < 1;
    for (const [index, offset] of [0, .033, .067].entries()) {
      const fraction = Math.max(0, jumpProgress - offset * 2.1);
      const target = activeIndex / (stations.length - 1);
      const position = jumping ? jumpFrom + (target - jumpFrom) * (1 - (1 - fraction) ** 2) : (progress + 1 - offset) % 1;
      const [x, y] = pointAt(position);
      context.globalAlpha = (jumping ? 1 : Math.min(1, position * 15, (1 - position) * 15)) / (1 + index * .55);
      context.shadowBlur = 15;
      context.shadowColor = groupColor;
      dot(x, y, 4.1 - index, "#fffae7");
      context.shadowBlur = 0;
    }
    context.globalAlpha = 1;
  }

  function draw() {
    context.resetTransform();
    context.clearRect(0, 0, canvas.width, canvas.height);
    const scale = Math.min(width / scene.width, height / scene.height);
    if (!scale) return;
    const time = motion.matches ? 0.8 : elapsed;
    const offsetX = (width - scene.width * scale) / 2;
    const offsetY = (height - scene.height * scale) / 2;
    context.setTransform(scale * pixelRatio, 0, 0, scale * pixelRatio,
      (offsetX + parallax.x) * pixelRatio, (offsetY + parallax.y) * pixelRatio);
    context.lineCap = "round";
    context.lineJoin = "round";
    const groupColor = groupColors[stage.dataset.party] || groupColors.solo;
    for (const particle of particles) {
      context.globalAlpha = 0.38 + 0.25 * Math.sin(time * 2 + particle.phase);
      dot(particle.x, particle.y - (time * 5 + particle.phase) % 23, particle.radius, groupColor);
    }
    context.globalAlpha = 1;
    drawRoute(time, groupColor);
    stations.forEach((station, index) => drawStation(station, index, time));
  }

  function animate(timestamp) {
    const delta = previousFrame ? Math.min((timestamp - previousFrame) / 1000, 0.05) : 0;
    previousFrame = timestamp;
    elapsed += delta;
    const speed = hero.dataset.activity === "working" ? 0.36 : 0.12;
    progress = (progress + delta * speed) % 1;
    parallax.x += (parallax.targetX - parallax.x) * 0.08;
    parallax.y += (parallax.targetY - parallax.y) * 0.08;
    draw();
    frame = requestAnimationFrame(animate);
  }

  function syncAnimation() {
    toggle.hidden = motion.matches;
    const running = visible && !paused && !motion.matches && !document.hidden;
    if (running && !frame) {
      previousFrame = 0;
      frame = requestAnimationFrame(animate);
    } else if (!running) {
      if (frame) cancelAnimationFrame(frame);
      frame = 0;
      parallax.x = 0;
      parallax.y = 0;
      draw();
    }
  }

  new ResizeObserver(([entry]) => {
    ({ width, height } = entry.contentRect);
    pixelRatio = Math.min(devicePixelRatio || 1, 2);
    canvas.width = Math.round(width * pixelRatio);
    canvas.height = Math.round(height * pixelRatio);
    draw();
  }).observe(canvas);
  new IntersectionObserver(([entry]) => {
    visible = entry.isIntersecting;
    syncAnimation();
  }).observe(stage);
  new MutationObserver(() => {
    const index = stations.findIndex(({ period }) => period === stage.dataset.period);
    if (index >= 0 && index !== activeIndex) {
      jumpFrom = activeIndex / (stations.length - 1);
      activeIndex = index;
      jumpStarted = frame ? elapsed : -1;
    }
    draw();
  }).observe(stage, { attributes: true, attributeFilter: ["data-period", "data-party"] });

  motion.addEventListener("change", syncAnimation);
  document.addEventListener("visibilitychange", syncAnimation);
  toggle.addEventListener("click", () => {
    paused = !paused;
    toggle.setAttribute("aria-pressed", String(paused));
    syncAnimation();
  });
  stage.addEventListener("pointermove", (event) => {
    if (motion.matches || event.pointerType !== "mouse") return;
    const bounds = stage.getBoundingClientRect();
    parallax.targetX = ((event.clientX - bounds.left) / bounds.width - 0.5) * 18;
    parallax.targetY = ((event.clientY - bounds.top) / bounds.height - 0.5) * 12;
  });
  stage.addEventListener("pointerleave", () => { parallax.targetX = 0; parallax.targetY = 0; });
})();
