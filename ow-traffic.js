/* ow-traffic.js — cars that follow the lanes of ow-roads.js. They run on rails (no physics), so
 * they cannot leave the road; the work is keeping gaps, giving way and stopping for people.
 * The spawn ring, spacing and stopping rules follow Leonida (MIT, BridgeMind).
 */
(function (root) {
  const OW = root.OW || (root.OW = {});
  const LEN = 4.9, GAP = 2.2, DEC = 4, ACC = 2.2;

  // lanes that share a junction are already handled by its one-at-a-time rule
  const apart = (l, m) => l.from !== m.from && l.from !== m.to && l.to !== m.from && l.to !== m.to;

  // signals: a controller {n phases, off seconds}; a lane carries sig {c, p}. 2 green, 1 yellow, 0 red
  const GRN = 12, YEL = 2.5, RED = 1.5, sigState = (g, t) => { const T = GRN + YEL + RED, u = (t + g.c.off) % (g.c.n * T), k = Math.floor(u / T); if (k !== g.p) return 0; const v = u - k * T; return v < GRN ? 2 : v < GRN + YEL ? 1 : 0 };

  class Traffic {
    /** opts: count, near and far (spawn ring), gone (recycle distance), rnd, seen(x, y) => boolean */
    constructor(g, o = {}) {
      this.g = g; this.o = Object.assign({ count: 16, near: 70, far: 170, gone: 210, rnd: Math.random, seen: () => false, make: null }, o);
      this.cars = []; this.t = 0; this.id = 0; this.q = {}; this.first = true;
    }
    add(lane, s) {
      const c = { id: ++this.id, lane, link: null, s, v: lane.v * 0.7, k: 0.85 + this.o.rnd() * 0.3, next: null, hold: null, wait: 0, honk: 0, x: 0, y: 0, a: 0, spin: 0, brake: false };
      if (this.o.make) Object.assign(c, this.o.make(c)); lane.cars.push(c); this.cars.push(c); this.pose(c); return c;
    }
    drop(c) { for (const l of [c.lane, c.next && c.next.lane]) if (l) { const i = l.cars.indexOf(c); if (i >= 0) l.cars.splice(i, 1) } if (c.hold) c.hold.held = null; this.cars.splice(this.cars.indexOf(c), 1) }
    clearAll() { while (this.cars.length) this.drop(this.cars[0]) }
    pose(c) { // aim along the chord between the axles, so long cars turn naturally
      const q = this.q, p = c.link || c.lane.path; p.at(c.s, q); let a = q.a; const x = q.x, y = q.y;
      const f = c.s + 1.35, b = c.s - 1.35; if (f <= p.length && b >= 0) { p.at(f, q); const X = q.x, Y = q.y; p.at(b, q); a = Math.atan2(Y - q.y, X - q.x) }
      if (c.placed) { const d = Math.atan2(Math.sin(a - c.a), Math.cos(a - c.a)); a = c.a + d * 0.35 } c.placed = true; c.x = x; c.y = y; c.a = a;
    }
    refill(px, py, all) {
      const { near, far, count, seen, rnd } = this.o, q = this.q;
      for (let i = 0; i < (all ? count * 12 : 6) && this.cars.length < count; i++) {
        const l = this.g.lanes[rnd() * this.g.lanes.length | 0]; if (l.path.length < LEN * 2) continue;
        const s = LEN + rnd() * (l.path.length - LEN * 2); l.path.at(s, q); const d = Math.hypot(q.x - px, q.y - py);
        if (d > far || d < (all ? 25 : near) || (!all && seen(q.x, q.y))) continue;
        const { x, y } = q; if (this.cars.some(c => Math.hypot(c.x - x, c.y - y) < 14)) continue; this.add(l, s);
      }
    }
    /** px, py: the player. people: [{ x, y, r }] that cars must stop for, the player's own car included. */
    step(dt, px, py, people = []) {
      dt = Math.min(dt, 0.1); this.t += dt;
      for (let i = this.cars.length - 1; i >= 0; i--) { const c = this.cars[i]; if (Math.hypot(c.x - px, c.y - py) > this.o.gone || (c.wait > (c.lane.sig ? 75 : 20) && !this.o.seen(c.x, c.y))) this.drop(c) }
      this.refill(px, py, this.first); this.first = false;
      for (const c of this.cars) {
        const l = c.lane, path = c.link || l.path, left = path.length - c.s; let max = c.link ? Math.min(c.lane.v, c.sharp ? 4.2 : 6.5) : l.v * c.k, stop = Infinity;
        c.why = ''; c.facing = false;
        // nose to nose with the player's car: back off, then give it a moment to pass
        if (c.back > 0) {
          c.back -= dt; c.v = 0; c.brake = true; const ca = Math.cos(c.a), sa = Math.sin(c.a);
          const behind = this.cars.filter(o => { if (o === c) return false; const dx = o.x - c.x, dy = o.y - c.y, f = -(dx * ca + dy * sa); return f > 0 && f < LEN + 1.5 && Math.abs(dy * ca - dx * sa) < 1.7 });
          // the queue behind backs up as well, and a car that had just entered the junction leaves it again
          for (const o of behind) if (!(o.back > 0)) o.back = Math.max(3.6, c.back);
          if (c.back > 3 && !behind.length) {
            c.s -= 2.4 * dt;
            if (c.s < 0 && c.link) { c.link = null; c.s = Math.max(0, l.path.length + c.s); if (c.hold) { c.hold.held = null; c.hold = null } }
            c.s = Math.max(0, c.s);
          } this.pose(c); continue;
        }
        // the car in front, on this lane or just inside the next one
        for (const o of l.cars) if (o !== c && o.lane === l && !o.link && !c.link && o.s > c.s) { const g = o.s - c.s - LEN - GAP; if (g < stop) { stop = g; c.why = 'car' } }
        const n = c.next && c.next.lane; if (n) for (const o of n.cars) if (o !== c && !o.link && o.lane === n) { const g = (c.link ? left : left + c.next.path.length) + o.s - LEN - GAP; if (g < stop) { stop = g; c.why = 'car' } }
        // the junction: one car at a time, and only when the way out has room
        if (!c.link) {
          if (!c.next && left < 45) { c.next = l.next[this.o.rnd() * l.next.length | 0] || null; if (c.next) c.next.lane.cars.push(c) }
          const N = l.to, sb = l.sb || 0, go = !l.sig || sigState(l.sig, this.t) === 2;
          // only the front car may claim it, and whoever has waited longest goes first
          if (!go) c.ask = null;
          if (go && c.next && left < 14 + sb && !c.hold && !l.cars.some(o => o !== c && o.lane === l && !o.link && o.s > c.s)) {
            const room = !(c.wait < 6 && people.some(p => p.driver && Math.hypot(p.x - N.x, p.y - N.y) < N.r + 5)) && !c.next.lane.cars.some(o => o !== c && o.lane === c.next.lane && !o.link && o.s < LEN + GAP);
            c.ask = room ? N : null;
            if (room && !N.held && !this.cars.some(o => o !== c && o.ask === N && o.wait > c.wait + 1)) { N.held = c; c.hold = N; c.ask = null }
          }
          if (!c.hold && left - 0.6 - sb < stop) { stop = left - 0.6 - sb; c.why = go ? 'junction' : 'signal' }
          if (c.next && left < 16 + sb) max = Math.min(max, 6);
        }
        // people and the player's car, inside the strip ahead
        const cs = Math.cos(c.a), sn = Math.sin(c.a);
        for (const p of people) { const dx = p.x - c.x, dy = p.y - c.y, f = dx * cs + dy * sn, r = p.r || 0.4; if (f < 0 || f > 24) continue; if (Math.abs(dy * cs - dx * sn) < 1.15 + r) { const g = f - LEN / 2 - r - 1.2; if (g < stop) { stop = g; c.why = 'person'; c.facing = !!p.driver } } }
        // streets that pass very close without a junction: the newer car gives way, for a few seconds at most
        if (c.wait < 5) for (const o of this.cars) if (o.id < c.id && o.lane !== l && ((!c.link && c.s > 20 && left > 20) || apart(l, o.lane)) && Math.abs(o.x - c.x) < 16 && Math.abs(o.y - c.y) < 16) for (const k of [-1.7, 0, 1.7]) {
          const dx = o.x + Math.cos(o.a) * k - c.x, dy = o.y + Math.sin(o.a) * k - c.y, f = dx * cs + dy * sn; if (f < 0 || f > 14 || Math.abs(dy * cs - dx * sn) > 1.75) continue;
          const g = f - LEN / 2 - 1.6; if (g < stop) { stop = g; c.why = 'crossing' }
        }
        const want = Math.min(max, stop <= 0.05 ? 0 : Math.sqrt(2 * DEC * stop));
        c.brake = want < c.v - 0.2; c.v = want > c.v ? Math.min(want, c.v + ACC * dt) : Math.max(want, c.v - DEC * 2 * dt); if (stop <= 0.05 && c.v < 0.4) c.v = 0;
        c.wait = c.v < 0.2 ? c.wait + dt : 0; if (c.facing && c.why === 'person' && c.wait > 2.5) { c.back = 7; c.wait = 0 } c.honk -= dt; c.horn = c.why === 'person' && c.wait > 3 && c.honk < 0; if (c.horn) c.honk = 6;
        const m = Math.min(c.v * dt, Math.max(0, stop < 0 ? 0 : c.v * dt)); c.s += m; c.spin += m / 0.33;
        if (c.s >= path.length) {
          c.s -= path.length;
          if (c.link) { const old = c.lane; old.cars.splice(old.cars.indexOf(c), 1); c.lane = c.next.lane; c.link = null; c.next = null; if (c.hold) { c.hold.held = null; c.hold = null } }
          else if (c.next) { c.link = c.next.path; const p = l.path.at(l.path.length), q = c.next.lane.path.at(0); c.sharp = Math.abs(Math.atan2(Math.sin(q.a - p.a), Math.cos(q.a - p.a))) > 0.6 }
          else c.s = path.length;
        }
        this.pose(c);
      }
    }
    /** Give a traffic car to the player; returns the pose for new OW.Drive(...). */
    take(c) { const p = { x: c.x, y: c.y, a: c.a, type: c.type, paint: c.paint }; this.drop(c); return p }
    nearest(x, y, r = 3.5) { let b = null, d = r; for (const c of this.cars) { const e = Math.hypot(c.x - x, c.y - y); if (e < d) { d = e; b = c } } return b }
  }
  Object.assign(OW, { Traffic, sigState });
  if (typeof module !== 'undefined') module.exports = OW;
})(typeof window !== 'undefined' ? window : globalThis);
