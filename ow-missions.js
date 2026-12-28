/* ow-missions.js — a small mission runner: steps in order, timers, saving, retry.
 * The game passes a fresh ctx each frame: { x, y, driving, speed, hit, items:Set, talk:id|null }.
 * The step shapes follow the objective design of Leonida (MIT, BridgeMind).
 * mission: { id, title, giver:{x,y}, after:[ids], reward, steps:[...] }
 * steps:   { do:'go', x, y, r, text, by:'foot'|'car' }   { do:'enter', text }   { do:'leave', text }
 *          { do:'collect', items:[ids], text }           { do:'visit', points:[{id,x,y}], r, text }
 *          { do:'lose', text }  // done when the game sets ctx.lost (nobody is chasing any more); 'go' + hid:1 waits until ctx.hot is off
 *          { do:'talk', who, text, says:[lines] }        { do:'wait', seconds, text }
 *          any step may add: time (seconds allowed), maxHits (bumps allowed while driving)
 */
(function (root) {
  const OW = root.OW || (root.OW = {});
  class Missions {
    constructor(list, on = () => {}) { this.list = list; this.on = on; this.done = new Set(); this.points = 0; this.now = null }
    open() { return this.now ? [] : this.list.filter(m => !this.done.has(m.id) && (m.after || []).every(i => this.done.has(i))) }
    start(id) {
      const m = this.list.find(m => m.id === id); if (!m || this.now || !this.open().includes(m)) return false;
      this.now = { m, i: -1 }; this.on('start', m); this.next(); return true;
    }
    next() {
      const n = this.now; n.i++; n.t = 0; n.hits = 0; n.got = new Set(); n.was = false;
      if (n.i >= n.m.steps.length) { const first = !this.done.has(n.m.id); this.done.add(n.m.id); if (first) this.points += n.m.reward || 0; this.now = null; this.on('pass', n.m, first) } else this.on('step', n.m.steps[n.i], n.i);
    }
    fail(why) { const m = this.now && this.now.m; this.now = null; if (m) this.on('fail', m, why) }
    /** Where the map arrow points: { x, y } or null. */
    target(ctx) {
      const n = this.now; if (!n) return null; const s = n.m.steps[n.i];
      if (s.do === 'visit') { let b = null, d = 1e9; for (const p of s.points) { const e = Math.hypot(p.x - ctx.x, p.y - ctx.y); if (!n.got.has(p.id) && e < d) { d = e; b = p } } return b }
      return s.x == null ? null : { x: s.x, y: s.y };
    }
    text() { const n = this.now; if (!n) return ''; const s = n.m.steps[n.i], c = s.do === 'visit' ? s.points.length : s.do === 'collect' ? s.items.length : 0; return (s.text || '') + (c ? ` (${n.got.size}/${c})` : '') }
    left() { const n = this.now, s = n && n.m.steps[n.i]; return s && s.time ? Math.max(0, s.time - n.t) : null }
    step(dt, c) {
      const n = this.now; if (!n) return; const s = n.m.steps[n.i], near = (p, r) => Math.hypot(p.x - c.x, p.y - c.y) < r; n.t += dt;
      if (s.maxHits != null) { const h = (c.hit || 0) > 2; if (h && !n.was) n.hits++; n.was = h; if (n.hits > s.maxHits) return this.fail('hits') }
      let ok = false;
      switch (s.do) {
        case 'go': ok = near(s, s.r || 5) && !(s.hid && c.hot) && (!s.by || (s.by === 'car') === !!c.driving) && (!c.driving || (c.speed || 0) < 3); break;
        case 'enter': ok = !!c.driving; break;
        case 'leave': ok = !c.driving; break;
        case 'talk': ok = c.talk === s.who; break;
        case 'lose': ok = !!c.lost; break;
        case 'wait': ok = n.t >= s.seconds; break;
        case 'collect': for (const i of s.items) if (c.items && c.items.has(i)) n.got.add(i); ok = n.got.size === s.items.length; break;
        case 'visit': for (const p of s.points) if (!n.got.has(p.id) && near(p, s.r || 7)) { n.got.add(p.id); this.on('visit', p) } ok = n.got.size === s.points.length; break;
        default: throw new Error('unknown step: ' + s.do);
      }
      if (ok) return this.next(); if (s.time && n.t > s.time) this.fail('time');
    }
    save() { return { done: [...this.done], points: this.points } }
    load(d) { if (d && Array.isArray(d.done)) { const ids = new Set(this.list.map(m => m.id)); this.done = new Set(d.done.filter(i => ids.has(i))); this.points = +d.points || 0 } }
  }
  Object.assign(OW, { Missions });
  if (typeof module !== 'undefined') module.exports = OW;
})(typeof window !== 'undefined' ? window : globalThis);
