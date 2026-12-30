// The silent wall at the top: plays only when on screen, and never if the visitor asked for less motion.
const wall = document.getElementById('wall'), still = document.getElementById('still');
const wide = matchMedia('(min-width: 62.01rem)');
const pick = () => { wall.src = wide.matches ? 'video/wall-tall.mp4' : 'video/wall.mp4'; };
pick(); wide.addEventListener('change', () => { pick(); run(); });
let wanted = !matchMedia('(prefers-reduced-motion: reduce)').matches && !(navigator.connection && navigator.connection.saveData), seen = false;
const run = () => {
  wanted && seen ? wall.play().catch(() => { wanted = false; run(); }) : wall.pause();
  still.textContent = wanted ? 'Pause' : 'Play';
  still.setAttribute('aria-label', (wanted ? 'Pause' : 'Play') + ' the moving pictures');
};
still.hidden = false;
still.addEventListener('click', () => { wanted = !wanted; run(); });
new IntersectionObserver(l => { seen = l[0].isIntersecting; run(); }).observe(wall);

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
