"use strict";

const renderRouteWalk = (() => {
  const panel = document.getElementById("route-walk");
  const walker = document.getElementById("route-walk-santa");
  const markers = document.getElementById("route-walk-stops");
  const toggle = document.getElementById("route-walk-toggle");
  const label = document.getElementById("route-walk-toggle-label");
  const title = document.getElementById("route-walk-title");
  const time = document.getElementById("route-walk-time");
  const venue = document.getElementById("route-walk-venue");
  const reduceMotion = matchMedia("(prefers-reduced-motion: reduce)");
  const dwell = 600;
  const travel = 1450;
  const leg = dwell + travel;

  let stops = [];
  let buttons = [];
  let rows = [];
  let selected = -1;
  let words;
  let frame = 0;
  let lastTick;
  let elapsed = 0;
  let end = 0;

  function syncToggle() {
    const state = frame ? "pause" : elapsed >= end ? "replay" : "play";
    toggle.dataset.state = state;
    label.textContent = { pause: words.pauseWalk, replay: words.replayWalk, play: words.playWalk }[state];
    toggle.hidden = panel.hidden || reduceMotion.matches;
  }

  function select(index) {
    if (selected === index) return;
    buttons[selected]?.removeAttribute("aria-current");
    rows[selected]?.removeAttribute("data-walk-current");
    buttons[index].setAttribute("aria-current", "step");
    rows[index]?.setAttribute("data-walk-current", "");
    time.textContent = stops[index].time;
    time.dateTime = stops[index].time;
    venue.textContent = stops[index].name;
    selected = index;
  }

  function draw(animate) {
    const index = Math.floor(elapsed / leg);
    const fraction = Math.max(0, (elapsed % leg - dwell) / travel);
    const position = (index + fraction) / (stops.length - 1) * 100;
    panel.style.setProperty("--walk-progress", `${position}%`);
    walker.toggleAttribute("data-walking", animate && fraction > 0 && elapsed < end);
    select(index);
  }

  function pause() {
    cancelAnimationFrame(frame);
    frame = 0;
    lastTick = undefined;
    walker.removeAttribute("data-walking");
    if (words) syncToggle();
  }

  function tick(now) {
    // Avoid skipping stops if the tab was hidden or a frame was delayed.
    if (lastTick !== undefined) elapsed = Math.min(end, elapsed + Math.min(now - lastTick, 64));
    lastTick = now;
    draw(true);
    if (elapsed < end) frame = requestAnimationFrame(tick);
    else pause();
  }

  function play() {
    if (reduceMotion.matches || panel.hidden) return;
    if (elapsed >= end) elapsed = 0;
    lastTick = undefined;
    draw(false);
    frame = requestAnimationFrame(tick);
    syncToggle();
  }

  toggle.addEventListener("click", () => {
    if (frame) pause();
    else play();
  });
  reduceMotion.addEventListener("change", pause);

  return (routeStops, translations, autoplay) => {
    const priorIndex = autoplay ? 0 : Math.max(0, Math.min(selected, routeStops.length - 1));
    pause();
    panel.hidden = routeStops.length < 2;
    if (panel.hidden) {
      markers.replaceChildren();
      selected = -1;
      return;
    }
    stops = routeStops;
    words = translations;
    rows = document.getElementById("stops").children;
    title.textContent = words.routeWalk;
    markers.setAttribute("aria-label", words.routeStops);
    markers.style.setProperty("--walk-segments", stops.length - 1);
    elapsed = priorIndex * leg;
    end = (stops.length - 1) * leg;
    selected = -1;
    buttons = stops.map((stop, index) => {
      const button = document.createElement("button");
      button.type = "button";
      button.className = "route-walk-marker";
      button.dataset.period = stop.period || "";
      button.style.left = `${index / (stops.length - 1) * 100}%`;
      button.setAttribute("aria-label", `${stop.time} · ${stop.name}`);
      button.title = stop.name;
      button.addEventListener("click", () => {
        pause();
        elapsed = index * leg;
        draw(false);
        syncToggle();
      });
      return button;
    });
    markers.replaceChildren(...buttons);
    draw(false);
    syncToggle();
    if (autoplay) play();
  };
})();
