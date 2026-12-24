// ---------- photo slideshow (built before captions so it sits underneath) ----------
const PHOTOS = [
  { f:'1541', t:0,     d:3600, in:'zoom',  kb:'in' },
  { f:'1535', t:3600,  d:2000, in:'whip',  kb:'out', pos:'50% 40%' },
  { f:'1542', t:5600,  d:2000, in:'flash', kb:'left', fit:'contain' },
  { f:'1550', t:9400,  d:1600, in:'zoom',  kb:'in' },
  { f:'1548', t:11000, d:1400, in:'whip',  kb:'right' },
  { f:'1549', t:12400, d:1400, in:'glitch',kb:'in' },
  { f:'1547', t:13800, d:1400, in:'flash', kb:'out' },
  { f:'1566', t:15200, d:1400, in:'whip',  kb:'left', pos:'40% 50%' },
  { f:'1567', t:16600, d:1600, in:'zoom',  kb:'in' },
  { f:'1554', t:18200, d:1300, in:'spin',  kb:'out', pos:'62% 50%' },
  { f:'1555', t:19500, d:1500, in:'whip',  kb:'right', pos:'55% 50%' },
  { f:'1551', t:21000, d:1400, in:'glitch',kb:'in' },
  { f:'1569', t:22400, d:1500, in:'zoom',  kb:'out', pos:'35% 50%' },
  { f:'1553', t:23900, d:1800, in:'up',    kb:'up' },
  { f:'1561', t:25700, d:1400, in:'whip',  kb:'in', pos:'55% 50%' },
  { f:'1568', t:27100, d:1500, in:'flash', kb:'out' },
  { f:'1562', t:28600, d:1600, in:'zoom',  kb:'in' },
  { f:'1545', t:30200, d:1400, in:'whip',  kb:'left' },
  { f:'1546', t:31600, d:1300, in:'glitch',kb:'in', pos:'60% 50%' },
  { f:'1544', t:32900, d:1400, in:'zoom',  kb:'out' },
  { f:'1557', t:34300, d:1400, in:'whip',  kb:'right' },
  { f:'1556', t:35700, d:1400, in:'flash', kb:'in', pos:'55% 50%' },
  { f:'1559', t:37100, d:1300, in:'glitch',kb:'out', pos:'60% 50%' },
  { f:'1558', t:38400, d:1300, in:'whip',  kb:'in' },
  { f:'1538', t:39700, d:1600, in:'zoom',  kb:'left', fit:'contain' },
  { f:'1539', t:43100, d:2200, in:'zoom',  kb:'out' },
  { f:'1536', t:45300, d:1800, in:'whip',  kb:'in' },
  { f:'1537', t:47100, d:1700, in:'flash', kb:'out' },
  { f:'1560', t:48800, d:2000, in:'glitch',kb:'right', fit:'contain' },
  // song part: slow polaroids
  { f:'1568', t:50800, d:3000, fit:'pol', rot:-4 },
  { f:'1562', t:53800, d:3000, fit:'pol', rot:3 },
  { f:'1543', t:56800, d:3000, fit:'pol', rot:-2 },
  { f:'1539', t:59800, d:3000, fit:'pol', rot:4 },
  { f:'1567', t:62800, d:3000, fit:'pol', rot:-3 },
  { f:'1557', t:65800, d:3000, fit:'pol', rot:2 },
  { f:'1536', t:68800, d:3000, fit:'pol', rot:-4 },
  { f:'1535', t:71800, d:3200, fit:'pol', rot:2 },
];
const PH = el('div', 'photos', stage);
PHOTOS.forEach((p, i) => {
  const nx = PHOTOS[i + 1], end = nx ? Math.max(p.t + p.d, nx.t) + (nx.fit === 'pol' ? 900 : 380) : p.t + p.d;
  const w = el('div', 'sw', PH); w.style.setProperty('--t0', p.t); w.style.setProperty('--d', end - p.t);
  const src = 'img/' + p.f + '.jpg';
  if (p.fit === 'pol') {
    const s = el('div', 'sl in-fade', w); s.style.setProperty('--t0', p.t);
    const bg = el('img', 'bgb', s); bg.src = src;
    const pl = el('div', 'pol', s); pl.style.setProperty('--t0', p.t); pl.style.setProperty('--d', p.d); pl.style.setProperty('--rot', p.rot + 'deg');
    const im = el('img', '', pl); im.src = src; el('div', 'lb', pl, 'Sharm el-Sheikh');
    const lk = el('div', 'leak', w); lk.style.setProperty('--t0', p.t);
    sfx(p, p.t, 'shimmer', .25);
    return;
  }
  const s = el('div', 'sl in-' + p.in + (p.fit === 'contain' ? ' contain' : ''), w); s.style.setProperty('--t0', p.t);
  if (p.fit === 'contain') { const bg = el('img', 'bgb', s); bg.src = src; }
  const k = el('div', 'kb', s); k.style.setProperty('--t0', p.t); k.style.setProperty('--d', end - p.t); k.style.setProperty('--kb', 'kb-' + (p.kb || 'in'));
  const im = el('img', 'ph', k); im.src = src; if (p.pos) im.style.objectPosition = p.pos;
  if (p.in === 'flash') { const f = el('div', 'wf', w); f.style.setProperty('--t0', p.t); }
  const S = { whip: [['whoosh', .55, -120]], zoom: [['whoosh', .45, -150], ['pop', .35, 0]], flash: [['swish', .5, -60], ['shimmer', .35, 0]],
    glitch: [['tick', .7, 0], ['tick', .6, 60], ['tick', .6, 130], ['tick', .5, 200]], spin: [['swish', .6, -80]], up: [['whoosh', .5, -100]] }[p.in] || [];
  if (p.t > 0) S.forEach(([ty, g, o]) => sfx(p, p.t + o, ty, g));
});
el('div', 'shade', stage); el('div', 'vig', stage);
