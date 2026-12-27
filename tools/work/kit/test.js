/* node test.js [path/to/world.js]  — checks the kit; with world.js it also checks the real streets. */
const fs = require('fs'), path = require('path'), assert = require('assert');
for (const f of ['ow-roads', 'ow-drive', 'ow-traffic', 'ow-missions']) require(path.join(__dirname, f + '.js'));
const OW = globalThis.OW; let seed = 7; const rnd = () => (seed = seed * 16807 % 2147483647) / 2147483647;
const boxes = (l) => (x, y) => l.some(b => { const c = Math.cos(b.a), s = Math.sin(b.a), u = (x - b.x) * c + (y - b.y) * s, v = (y - b.y) * c - (x - b.x) * s; return Math.abs(u) < b.L / 2 && Math.abs(v) < b.W / 2 });
const overlap = (p, q) => { const cr = c => { const k = Math.cos(c.a), s = Math.sin(c.a); return [[1, 1], [1, -1], [-1, -1], [-1, 1]].map(([u, v]) => [c.x + u * 2.3 * k - v * .85 * s, c.y + u * 2.3 * s + v * .85 * k]) }, A = cr(p), B = cr(q); for (const a of [p.a, p.a + Math.PI / 2, q.a, q.a + Math.PI / 2]) { const f = P => P.map(v => v[0] * Math.cos(a) + v[1] * Math.sin(a)), m = f(A), n = f(B); if (Math.max(...m) < Math.min(...n) || Math.max(...n) < Math.min(...m)) return false } return true };

// how deep a wall reaches into the car body, in metres from its edge
const sunk = (d, blocked) => { const c = Math.cos(d.a), s = Math.sin(d.a); let m = 0; for (let u = -2.4; u <= 2.4; u += .2) for (let v = -.9; v <= .9; v += .15) if (blocked(d.x + u * c - v * s, d.y + u * s + v * c)) m = Math.max(m, Math.min(2.45 - Math.abs(u), .93 - Math.abs(v))); return m }, core = (d, b) => sunk(d, b) < .4;
// driving
{ const d = new OW.Drive({ x: 0, y: 0, a: 0 }); let t = 0; while (d.vf < 14 && t < 20) { d.step({ gas: 1 }, 1 / 60); t += 1 / 60 } assert(t > 2 && t < 6, '0-50 km/h ' + t);
  const y0 = d.y; for (let i = 0; i < 30; i++) d.step({ gas: 1, steer: 1 }, 1 / 60); assert(d.y < y0 && d.a < 0, 'right steer turns right');
  while (d.vf > 0) d.step({ brake: 1 }, 1 / 60); for (let i = 0; i < 120; i++) d.step({ brake: 1 }, 1 / 60); assert(d.vf < -1, 'reverses') }
{ const wall = boxes([{ x: 30, y: 0, a: .3, L: 1, W: 60 }]), d = new OW.Drive({ x: 0, y: 0, a: 0, blocked: wall }); let hit = 0; for (let i = 0; i < 900; i++) { d.step({ gas: 1, steer: rnd() * 2 - 1 }, 1 / 60); hit = Math.max(hit, d.hit); assert(core(d, wall), 'in wall at step ' + i) } assert(hit > 1, 'reports the impact'); assert(d.exit(), 'driver can get out') }
{ const run = hz => { const d = new OW.Drive({ x: 0, y: 0 }), f = new OW.FixedStep(); for (let i = 0; i < hz * 5; i++) f.run(1 / hz, h => d.step({ gas: 1, steer: .3 }, h)); return d }, a = run(60), b = run(24); assert(Math.hypot(a.x - b.x, a.y - b.y) < 1.5, 'same on slow phones') }
console.log('driving ok');

// missions
{ const log = [], M = new OW.Missions([{ id: 'a', reward: 10, steps: [{ do: 'enter' }, { do: 'go', x: 10, y: 0, r: 3, by: 'car', time: 5, maxHits: 1 }, { do: 'leave' }, { do: 'visit', r: 2, points: [{ id: 1, x: 20, y: 0 }, { id: 2, x: 30, y: 0 }] }, { do: 'talk', who: 'saleh' }] }, { id: 'b', after: ['a'], steps: [{ do: 'wait', seconds: 1 }] }], e => log.push(e)); const c = { x: 0, y: 0 };
  assert.deepStrictEqual(M.open().map(m => m.id), ['a']); assert(!M.start('b')); M.start('a'); M.step(.1, c); c.driving = true; M.step(.1, c); assert.deepStrictEqual(M.target(c), { x: 10, y: 0 }); for (let i = 0; i < 60; i++) M.step(.1, c); assert(log.includes('fail') && !M.now, 'time limit');
  M.start('a'); M.step(.1, c); for (const h of [9, 0, 9, 0]) M.step(.1, { ...c, hit: h }); assert(!M.now, 'too many bumps');
  M.start('a'); M.step(.1, c); c.x = 10; M.step(.1, c); c.driving = false; M.step(.1, c); c.x = 20; M.step(.1, c); assert(M.target(c).id === 2); c.x = 30; M.step(.1, c); M.step(.1, { ...c, talk: 'saleh' }); assert(M.done.has('a') && M.points === 10 && M.open()[0].id === 'b');
  const N = new OW.Missions(M.list); N.load(JSON.parse(JSON.stringify(M.save()))); assert(N.done.has('a') && N.points === 10); N.load({ done: ['gone'] }); assert(N.done.size === 0) }
console.log('missions ok');

function drive(name, g, blocked, opt, secs, person) {
  const T = new OW.Traffic(g, Object.assign({ rnd }, opt)); let [px, py] = opt.at, hitP = 0, hitC = 0, wall = 0, jump = 0, dist = 0, worst = 0, big = 0; const old = new Map(), seen = new Set(), S = 1 / 30;
  for (let i = 0; i < secs / S; i++) {
    const pp = person ? person(i * S) : null, P = pp ? [pp] : []; T.step(S, px, py, P);
    for (const c of T.cars) { const o = old.get(c.id); if (o) { const m = Math.hypot(c.x - o.x, c.y - o.y); dist += m; if (m > 14 * S + .25) jump++; big = Math.max(big, Math.abs(Math.atan2(Math.sin(c.a - o.a), Math.cos(c.a - o.a)))) } old.set(c.id, { x: c.x, y: c.y, a: c.a }); worst = Math.max(worst, c.wait); seen.add(c.lane.edge.name || c.lane.edge.kind); if (blocked && i % 5 === 0 && blocked(c.x, c.y)) wall++;
      if (pp && !pp.moving) { const f = Math.cos(c.a), s = Math.sin(c.a), dx = pp.x - c.x, dy = pp.y - c.y; if (Math.abs(dx * f + dy * s) < 2.45 && Math.abs(dy * f - dx * s) < .93) hitP++ } }
    if (i % 5 === 0) for (let a = 0; a < T.cars.length; a++) for (let b = a + 1; b < T.cars.length; b++) if (Math.hypot(T.cars[a].x - T.cars[b].x, T.cars[a].y - T.cars[b].y) < 5.2 && overlap(T.cars[a], T.cars[b])) hitC++;
  }
  const r = { name, cars: T.cars.length, lanes: g.lanes.length, droppedEdges: g.dropped + '/' + g.total, km: +(dist / 1000).toFixed(1), overlaps: hitC, inWall: wall, jumps: jump, longestWait: +worst.toFixed(1), maxTurnPerStep: +big.toFixed(2), hitPerson: hitP, streets: seen.size }; console.log(r); return r;
}
// a small made-up town: 4 x 4 grid
{ const R = []; for (let i = 0; i < 4; i++) { R.push(['secondary', 'h' + i, 11, [0, i * 80, 240, i * 80]], ['r', 'v' + i, 6, [i * 80, 0, i * 80, 240]]) }
  const g = OW.buildRoads(R); assert(g.nodes.length === 16 && g.lanes.length === 48, `grid ${g.nodes.length} ${g.lanes.length}`);
  const r = drive('grid', g, null, { count: 18, near: 60, far: 300, gone: 400, at: [120, 120] }, 300); assert(!r.overlaps && !r.jumps && r.km > 10 && r.longestWait < 25);
  const l = g.lanes.find(l => l.edge.name === 'h1'), q = l.path.at(l.path.length / 2), r2 = drive('person in the road', g, null, { count: 12, near: 60, far: 300, gone: 400, at: [120, 120] }, 60, t => ({ x: q.x, y: q.y, r: .4, moving: t < 4 })); assert(!r2.hitPerson) }
if (process.argv[2]) {
  const W = new Function(fs.readFileSync(process.argv[2], 'utf8') + ';return WORLD')(), H = new Map(), add = p => { for (let a = Math.floor(Math.min(...p.filter((_, i) => !(i % 2))) / 14); a <= Math.floor(Math.max(...p.filter((_, i) => !(i % 2))) / 14); a++) for (let b = Math.floor(Math.min(...p.filter((_, i) => i % 2)) / 14); b <= Math.floor(Math.max(...p.filter((_, i) => i % 2)) / 14); b++) { const k = a * 4096 + b; (H.get(k) || H.set(k, []).get(k)).push(p) } };
  const inside = (p, x, y) => { let r = false; for (let i = 0, j = p.length - 2; i < p.length; j = i, i += 2) if ((p[i + 1] > y) !== (p[j + 1] > y) && x < (p[j] - p[i]) * (y - p[i + 1]) / (p[j + 1] - p[i + 1]) + p[i]) r = !r; return r };
  for (const b of W.b) add(b[0]); add(W.cem);
  // cars parked at both kerbs, in the same strip the game uses
  for (const r of W.r) if (['primary', 'secondary', 'tertiary'].includes(r[0])) { const q = r[3]; for (let i = 0; i + 3 < q.length; i += 2) { const dx = q[i + 2] - q[i], dy = q[i + 3] - q[i + 1], L = Math.hypot(dx, dy), ux = dx / L, uy = dy / L; for (let d = 14; d < L - 14; d += 17) for (const s of [-1, 1]) { const o = (r[2] / 2 - 1.3) * s, x = q[i] + ux * d - uy * o, y = q[i + 1] + uy * d + ux * o; add([[-1, -1], [1, -1], [1, 1], [-1, 1]].flatMap(([u, v]) => [x + u * 2.475 * ux - v * .975 * uy, y + u * 2.475 * uy + v * .975 * ux])) } } }
  const blocked = (x, y) => (H.get(Math.floor(x / 14) * 4096 + Math.floor(y / 14)) || []).some(p => inside(p, x, y)), bounds = { x0: -618, x1: 562, y0: -518, y1: 470 };
  const t0 = Date.now(), g = OW.buildRoads(W.r, { blocked, bounds }); console.log('build ms', Date.now() - t0, 'lane km', (g.metres / 1000).toFixed(1));
  for (const at of [[-9, -147], [-400, -112], [500, 0]]) { const t = Date.now(), r = drive('Al-Balad ' + at, g, blocked, { at }, 400); console.log('ms per step', ((Date.now() - t) / 12000).toFixed(3)); assert(!r.inWall && !r.jumps && r.overlaps <= 3 && r.km > 3, 'traffic at ' + at) }
  const s = OW.nearestLane(g, -9, -147), q = s.lane.path.at(s.s), d = new OW.Drive({ x: q.x, y: q.y, a: q.a, blocked, bounds }); let c = {}, back = 0, still = 0, deep = 0, rescued = 0;
  for (let i = 0; i < 60 * 600; i++) { // a careless driver: turns at random, backs out when stuck
    if (i % 40 === 0) c = { gas: 1, steer: rnd() * 2 - 1, hand: rnd() < .08 }; still = !back && d.speed < .5 ? still + 1 : 0; if (still > 30) back = 80;
    if (back > 0) { back--; d.step({ brake: 1, steer: back % 80 < 40 ? 1 : -1 }, 1 / 60) } else d.step(c, 1 / 60); if (d.stuck) { const n = OW.nearestLane(g, d.x, d.y), p = n.lane.path.at(n.s); d.place(p.x, p.y, p.a); rescued++; assert(d.free(d.x, d.y, d.a), 'rescued into a wall') } deep = Math.max(deep, sunk(d, blocked)); assert(deep < .5, 'car inside a wall, depth ' + deep) }
  assert(d.odo > 800, 'car gets stuck for good: ' + d.odo); console.log('random driving, metres', Math.round(d.odo), 'deepest overlap with a wall, m', deep.toFixed(2), 'put back on the road', rescued);
}
console.log('all ok');
