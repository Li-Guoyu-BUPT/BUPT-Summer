// Same player on the landing page, every walk scene and the portable edition.
(() => {
  const el = (id) => document.getElementById(id);
  const chip = el("trackChip");
  const toggle = el("musicToggle");
  const volume = el("musicVolume");
  const storage = "bupt.qing.v1";
  const resume = storage + ".resume";
  const defaults = { enabled: true, level: 35 };
  const track = el("qing") || new Audio();
  if (!track.id) {
    track.id = "qing";
    track.preload = "none";
    track.src = "https://music.163.com/song/media/outer/url?id=1358003715.mp3";
    document.body.append(track);
  }
  track.loop = true;
  let saved;
  try {
    saved = JSON.parse(localStorage.getItem(storage));
  } catch {}
  let enabled = saved?.enabled !== false;
  let level =
    Number.isInteger(saved?.level) && saved.level >= 0 && saved.level <= 100
      ? saved.level
      : defaults.level;
  let state = "idle",
    request = 0;
  function save() {
    try {
      localStorage.setItem(storage, JSON.stringify({ enabled, level }));
    } catch {}
  }
  function show(next) {
    state = next;
    const playing = next === "playing";
    const action =
      playing || next === "loading"
        ? "暂停"
        : next === "error"
          ? "重试"
          : "播放";
    const label = action + "《清》 · 花粥 (B)";
    chip.title = label;
    chip.setAttribute("aria-label", label);
    chip.setAttribute("aria-pressed", String(playing));
    chip.dataset.state = state;
    if (!toggle) return;
    toggle.textContent = action;
    toggle.setAttribute("aria-label", label);
    el("musicStatus").textContent = !enabled
      ? "已暂停"
      : !level
        ? "已静音"
        : {
            error: "音乐暂不可用，请检查网络",
            blocked: "移动或按键后自动播放",
            playing: "单曲循环",
            loading: "正在载入音乐…",
            idle: "已暂停",
          }[next];
    volume.value = level;
    el("musicValue").textContent = level + "%";
  }
  function stop() {
    ++request;
    track.pause();
    show("idle");
  }
  function start() {
    track.volume = level / 100;
    if (!enabled || !level || document.hidden) return stop();
    if (state === "loading" || !track.paused) return;
    const id = ++request;
    if (track.error) track.load();
    show("loading");
    track
      .play()
      .then(() => {
        if (id === request) show("playing");
      })
      .catch((error) => {
        if (id === request)
          show(error.name === "NotAllowedError" ? "blocked" : "error");
      });
  }
  function flip() {
    enabled = state !== "playing" && state !== "loading";
    if (enabled && !level) level = defaults.level;
    save();
    start();
  }
  chip.onclick = flip;
  if (toggle) {
    toggle.onclick = flip;
    volume.oninput = () => {
      level = Number(volume.value);
      enabled = level > 0;
      save();
      start();
      show(state);
    };
    el("reset").addEventListener("click", () => {
      enabled = true;
      level = defaults.level;
      save();
      start();
      show(state);
    });
  }
  track.addEventListener("error", () => {
    if (enabled && level) show("error");
  });
  track.addEventListener("pause", () => {
    if (track.paused && state === "playing") show("idle");
  });

  // Retry only within an actual user gesture if audible autoplay was denied.
  function unlock(e) {
    if (
      state !== "blocked" ||
      e.target.closest?.("#trackChip,#soundPanel,#reset,.launch a,nav a:not(#guide)")
    )
      return;
    start();
  }
  document.addEventListener(
    "keydown",
    (e) => {
      if (e.repeat || e.ctrlKey || e.metaKey || e.altKey || e.isComposing)
        return;
      if (e.code === "KeyB" && !e.target.closest?.("input,dialog")) flip();
      else unlock(e);
    },
    true,
  );
  for (const type of ["pointerdown", "pointerup", "touchend", "click"]) {
    document.addEventListener(type, unlock, { capture: true, passive: true });
  }
  document.addEventListener("visibilitychange", () => {
    if (document.hidden) stop();
    else start();
  });
  window.addEventListener("online", () => {
    if (state === "error") start();
  });
  // Pass the playback position across a same-tab home / walk navigation.
  window.addEventListener("pagehide", () => {
    try {
      sessionStorage.setItem(
        resume,
        JSON.stringify({ at: track.currentTime, time: Date.now() }),
      );
    } catch {}
    stop();
  });
  function restore() {
    try {
      const point = JSON.parse(sessionStorage.getItem(resume));
      sessionStorage.removeItem(resume);
      if (enabled && level && point?.at > 0 && Date.now() - point.time < 30000)
        track.currentTime = point.at;
    } catch {}
    start();
  }
  window.addEventListener("pageshow", (e) => {
    if (!e.persisted) return;
    try {
      const opt = JSON.parse(localStorage.getItem(storage));
      if (opt) {
        enabled = opt.enabled;
        level = opt.level;
      }
    } catch {}
    restore();
  });
  restore();
})();
