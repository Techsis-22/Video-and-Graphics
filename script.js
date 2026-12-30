// Starting one video pauses the others.
const films = [...document.querySelectorAll('video[controls]')];
films.forEach(v => v.addEventListener('play', () => films.forEach(o => o !== v && o.pause())));

// Scene strips: a scene plays the video from there, and the strip follows the video.
films.forEach(v => {
  const scenes = [...document.querySelectorAll(`[data-video="${v.id}"]`)];
  const mark = () => {
    const now = scenes.filter(s => v.currentTime >= s.dataset.at - .05).pop();
    scenes.forEach(s => s === now ? s.setAttribute('aria-current', 'true') : s.removeAttribute('aria-current'));
  };
  if (scenes.length) ['timeupdate', 'seeked'].forEach(t => v.addEventListener(t, mark));
  scenes.forEach(s => s.addEventListener('click', () => {
    const go = () => { v.currentTime = +s.dataset.at; v.play().catch(() => {}); };
    if (v.readyState) go(); else { v.addEventListener('loadedmetadata', go, { once: true }); v.preload = 'auto'; v.load(); }
    const r = v.getBoundingClientRect();
    if (r.bottom < 200 || r.top < -r.height / 3) v.scrollIntoView({ block: 'center' });
  }));
});
