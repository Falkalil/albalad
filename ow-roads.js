/* ow-roads.js — turns road centre lines into a drivable graph of right-hand lanes.
 * No dependencies. Works as a classic <script> (window.OW) and in Node (require).
 * Ground coordinates are (x, y) in metres, y north; a three.js scene shows them at (x, 0, -y).
 * roads: [[kind, name, width, [x0,y0,x1,y1,...]], ...]  (the shape of WORLD.r)
 */
(function (root) {
  const OW = root.OW || (root.OW = {});
  const PARKED = 2.3, HALF = 0.93; // kerb-side strip taken by parked cars; half a car's width

  function lanePath(pts, off) { // offset to the right of travel, mitred at bends
    const n = pts.length, out = [];
    for (let i = 0; i < n; i++) {
      const a = pts[Math.max(0, i - 1)], b = pts[i], c = pts[Math.min(n - 1, i + 1)];
      let ux = b[0] - a[0], uy = b[1] - a[1], vx = c[0] - b[0], vy = c[1] - b[1];
      if (i === 0) { ux = vx; uy = vy } if (i === n - 1) { vx = ux; vy = uy }
      const lu = Math.hypot(ux, uy) || 1, lv = Math.hypot(vx, vy) || 1;
      ux /= lu; uy /= lu; vx /= lv; vy /= lv;
      let nx = uy + vy, ny = -(ux + vx); const l = Math.hypot(nx, ny);
      if (l < 1e-6) { nx = uy; ny = -ux } else { nx /= l; ny /= l }
      const k = Math.min(2, 1 / Math.max(0.5, nx * uy - ny * ux));
      out.push([b[0] + nx * off * k, b[1] + ny * off * k]);
    }
    return out;
  }

  function round(pts) { // turn sharp corners of a street into short curves
    const out = [pts[0]];
    for (let i = 1; i + 1 < pts.length; i++) {
      const a = pts[i - 1], b = pts[i], c = pts[i + 1], la = Math.hypot(b[0] - a[0], b[1] - a[1]), lc = Math.hypot(c[0] - b[0], c[1] - b[1]);
      const t = Math.atan2(c[1] - b[1], c[0] - b[0]) - Math.atan2(b[1] - a[1], b[0] - a[0]), k = Math.min(7, la * 0.45, lc * 0.45);
      if (Math.abs(Math.atan2(Math.sin(t), Math.cos(t))) < 0.2 || k < 0.5) { out.push(b); continue }
      const p = [b[0] + (a[0] - b[0]) * k / la, b[1] + (a[1] - b[1]) * k / la], q = [b[0] + (c[0] - b[0]) * k / lc, b[1] + (c[1] - b[1]) * k / lc];
      for (let j = 0; j <= 6; j++) { const u = j / 6, v = 1 - u; out.push([v * v * p[0] + 2 * u * v * b[0] + u * u * q[0], v * v * p[1] + 2 * u * v * b[1] + u * u * q[1]]) }
    }
    out.push(pts[pts.length - 1]); return out;
  }

  /** A polyline with arc length. at(s) -> writes x, y and a (heading angle, 0 = +x, counter-clockwise). */
  class Path {
    constructor(pts) {
      this.p = pts.filter((q, i) => !i || Math.hypot(q[0] - pts[i - 1][0], q[1] - pts[i - 1][1]) > 1e-4);
      this.s = [0];
      for (let i = 1; i < this.p.length; i++) this.s.push(this.s[i - 1] + Math.hypot(this.p[i][0] - this.p[i - 1][0], this.p[i][1] - this.p[i - 1][1]));
      this.length = this.s[this.s.length - 1];
    }
    at(d, out = {}) {
      const S = this.s, p = this.p; let lo = 1, hi = S.length - 1;
      while (lo < hi) { const m = (lo + hi) >> 1; if (S[m] < d) lo = m + 1; else hi = m }
      const a = p[lo - 1], b = p[lo], t = Math.max(0, Math.min(1, (d - S[lo - 1]) / (S[lo] - S[lo - 1] || 1)));
      out.x = a[0] + (b[0] - a[0]) * t; out.y = a[1] + (b[1] - a[1]) * t; out.a = Math.atan2(b[1] - a[1], b[0] - a[0]);
      return out;
    }
    slice(d0, d1) {
      const q = this.at(d0), e = this.at(d1), r = [[q.x, q.y]];
      for (let i = 0; i < this.p.length; i++) if (this.s[i] > d0 + 1e-3 && this.s[i] < d1 - 1e-3) r.push(this.p[i]);
      r.push([e.x, e.y]); return new Path(r);
    }
  }

  function curve(p, q) { // smooth link from the end pose p to the start pose q
    const d = Math.hypot(q.x - p.x, q.y - p.y), k = Math.max(2.2, d * 0.45), pts = [];
    const ax = p.x + Math.cos(p.a) * k, ay = p.y + Math.sin(p.a) * k, bx = q.x - Math.cos(q.a) * k, by = q.y - Math.sin(q.a) * k;
    for (let i = 0; i <= 12; i++) {
      const t = i / 12, u = 1 - t, c0 = u * u * u, c1 = 3 * u * u * t, c2 = 3 * u * t * t, c3 = t * t * t;
      pts.push([c0 * p.x + c1 * ax + c2 * bx + c3 * q.x, c0 * p.y + c1 * ay + c2 * by + c3 * q.y]);
    }
    return new Path(pts);
  }

  /** opts.kinds   road classes cars may use
   *  opts.parked  classes with cars parked at the kerb (their lanes move towards the centre)
   *  opts.speed   metres per second for each class
   *  opts.blocked (x, y) => boolean; an edge that a car cannot pass is dropped
   *  opts.bounds  {x0, x1, y0, y1}; edges outside are dropped */
  function buildRoads(roads, opts = {}) {
    const kinds = opts.kinds || ['primary', 'secondary', 'tertiary', 'r'], parked = opts.parked || ['primary', 'secondary', 'tertiary'],
      speed = Object.assign({ primary: 11, secondary: 9, tertiary: 8, r: 5 }, opts.speed), snap = opts.snap || 1.5, B = opts.bounds;
    const use = [], inB = q => !B || (q.x > B.x0 + 3 && q.x < B.x1 - 3 && q.y > B.y0 + 3 && q.y < B.y1 - 3);
    for (const r of roads) {
      if (!kinds.includes(r[0])) continue; const p = []; for (let i = 0; i < r[3].length; i += 2) p.push([r[3][i], r[3][i + 1]]);
      const base = new Path(p); let from = -1; // keep only the runs inside the bounds
      for (let d = 0; ; d += 1) { const e = Math.min(d, base.length), ok = inB(base.at(e)), end = e === base.length; if (ok && from < 0) from = e; if (from >= 0 && (!ok || end)) { const to = ok ? e : e - 1; if (to - from > 8) use.push({ kind: r[0], name: r[1], w: r[2], p: base.slice(from, to).p, cuts: [] }); from = -1 } if (end) break }
    }
    // 1. cut every road where it meets another one
    for (const A of use) for (const C of use) for (let i = 0; i + 1 < A.p.length; i++) for (let j = 0; j + 1 < C.p.length; j++) {
      if (A === C) continue;
      const [ax, ay] = A.p[i], [bx, by] = A.p[i + 1], [cx, cy] = C.p[j], [dx, dy] = C.p[j + 1];
      const rx = bx - ax, ry = by - ay, sx = dx - cx, sy = dy - cy, den = rx * sy - ry * sx;
      if (Math.abs(den) > 1e-9) { const t = ((cx - ax) * sy - (cy - ay) * sx) / den, u = ((cx - ax) * ry - (cy - ay) * rx) / den; if (t >= 0 && t <= 1 && u >= 0 && u <= 1) A.cuts.push([i, t]) }
      for (const [x, y] of [[cx, cy], [dx, dy]]) { const t = ((x - ax) * rx + (y - ay) * ry) / (rx * rx + ry * ry || 1); if (t >= 0 && t <= 1 && Math.hypot(ax + rx * t - x, ay + ry * t - y) < snap) A.cuts.push([i, t]) }
    }
    const nodes = [], edges = [], lanes = [];
    const node = (x, y) => { for (const n of nodes) if (Math.hypot(n.x - x, n.y - y) < (opts.join || 7)) return n; const n = { id: nodes.length, x, y, out: [], in: [], r: 0, held: null }; nodes.push(n); return n };
    const clear = path => { // a car-wide sweep
      const q = {};
      for (let d = 0; d <= path.length; d += 1) {
        path.at(Math.min(d, path.length), q);
        if (B && (q.x < B.x0 || q.x > B.x1 || q.y < B.y0 || q.y > B.y1)) return false;
        if (opts.blocked) for (const k of [-HALF, 0, HALF]) if (opts.blocked(q.x + Math.sin(q.a) * k, q.y - Math.cos(q.a) * k)) return false;
      }
      return true;
    };
    for (const A of use) {
      const base = new Path(A.p), at = [0, base.length];
      for (const [i, t] of A.cuts) at.push(base.s[i] + ((base.s[i + 1] ?? base.length) - base.s[i]) * t);
      at.sort((a, b) => a - b);
      const cut = at.filter((d, i) => !i || d - at[i - 1] > 0.01);
      let prev = cut[0];
      for (const d of cut.slice(1)) {
        const last = d === cut[cut.length - 1];
        if (d - prev < snap && !last) continue;
        const seg = base.slice(prev, d), s = seg.at(0), e = seg.at(seg.length), a = node(s.x, s.y), b = node(e.x, e.y);
        prev = d; if (a === b && seg.length < 30) continue;
        // maps often hold the same street twice, once with its name: keep one
        const mid = seg.at(seg.length / 2), same = edges.find(o => ((o.a === a && o.b === b) || (o.a === b && o.b === a)) && Math.hypot(o.mx - mid.x, o.my - mid.y) < 3);
        if (same) { same.name = same.name || A.name; continue }
        edges.push({ mx: mid.x, my: mid.y, a, b, kind: A.kind, name: A.name, w: A.w, p: seg.p });
      }
    }
    for (const e of edges) { e.a.r = Math.max(e.a.r, e.w / 2); e.b.r = Math.max(e.b.r, e.w / 2) }
    let dropped = 0;
    for (const e of edges) {
      const mild = round(e.p), wish = Math.max(HALF + 0.07, parked.includes(e.kind) ? Math.min(e.w / 4, Math.max(1.2, e.w / 2 - PARKED - HALF - 0.4)) : e.w / 4); let made = null;
      // houses often lean over a mapped street, so try again nearer the centre line before giving up
      for (const off of [wish, (wish + 1.15) / 2, 1.15, 1.05]) {
        const m = [];
        for (const [a, b, pts] of [[e.a, e.b, mild], [e.b, e.a, [...mild].reverse()]]) {
          const full = new Path(lanePath(pts, off)), away = (n, q) => Math.hypot(n.x - q[0], n.y - q[1]), t0 = Math.min(a.r + 1.5 + away(a, pts[0]), full.length * 0.4), t1 = Math.min(b.r + 1.5 + away(b, pts[pts.length - 1]), full.length * 0.4);
          m.push({ from: a, to: b, edge: e, v: speed[e.kind] || 7, path: full.slice(t0, full.length - t1), cars: [], next: [] });
        }
        if (m.every(l => clear(l.path))) { made = m; break }
      }
      if (!made) { dropped++; continue }
      for (const l of made) { l.id = lanes.length; lanes.push(l); l.from.out.push(l); l.to.in.push(l) }
    }
    // where streets meet at a sharp angle, pull the stop lines back until the waiting cars stand clear of each other
    const ends = l => [[l, 0, 1], [l, 1, -1]], near = (A, B) => {
      const pt = ([l, e, d], k) => l.path.at(e ? l.path.length - k : k);
      for (let i = -2.4; i <= 6; i += 1.2) for (let j = -2.4; j <= 6; j += 1.2) { const p = pt(A, Math.max(0, i)), q = pt(B, Math.max(0, j)), pi = Math.min(0, i) * A[2], qj = Math.min(0, j) * B[2]; if (Math.hypot(p.x + Math.cos(p.a) * pi - q.x - Math.cos(q.a) * qj, p.y + Math.sin(p.a) * pi - q.y - Math.sin(q.a) * qj) < 2.15) return true }
      return false;
    };
    for (let round = 0; round < 14; round++) {
      const cut = new Set();
      for (const n of nodes) { const E = [...n.out.map(l => ends(l)[0]), ...n.in.map(l => ends(l)[1])]; for (let i = 0; i < E.length; i++) for (let j = i + 1; j < E.length; j++) if (E[i][0].edge !== E[j][0].edge && near(E[i], E[j])) for (const e of [E[i], E[j]]) if (e[0].path.length > 16) cut.add(e[0].id * 2 + e[1]) }
      if (!cut.size) break;
      for (const l of lanes) { const s = cut.has(l.id * 2) ? 1 : 0, e = cut.has(l.id * 2 + 1) ? 1 : 0; if (s || e) l.path = l.path.slice(s, l.path.length - e) }
    }
    // 2. links through each junction; a U-turn only where there is no other way on
    for (const l of lanes) {
      const end = l.path.at(l.path.length), link = n => ({ lane: n, path: curve(end, n.path.at(0)) });
      const go = l.to.out.filter(n => n.edge !== l.edge).map(link).filter(k => clear(k.path));
      l.next = go.length ? go : l.to.out.filter(n => n.edge === l.edge).map(link);
    }
    // 3. drop scraps of road that are not joined to a useful stretch
    const group = new Map(), keep = [];
    for (const l of lanes) { if (group.has(l)) continue; const q = [l], g = [l]; group.set(l, g); while (q.length) { const k = q.pop(); for (const n of [...k.from.out, ...k.from.in, ...k.to.out, ...k.to.in]) if (!group.has(n)) { group.set(n, g); g.push(n); q.push(n) } } if (g.reduce((s, l) => s + l.path.length, 0) > (opts.minMetres || 160)) keep.push(...g) }
    keep.forEach((l, i) => { l.id = i });
    return { nodes, lanes: keep, dropped, total: edges.length, metres: keep.reduce((s, l) => s + l.path.length, 0) };
  }

  /** Nearest lane to a point: { lane, s, d }. Used for respawns and "put me on the road". */
  function nearestLane(g, x, y) {
    let b = null; const q = {};
    for (const l of g.lanes) for (let s = 0; s <= l.path.length; s += 3) { l.path.at(s, q); const d = Math.hypot(q.x - x, q.y - y); if (!b || d < b.d) b = { lane: l, s, d } }
    return b;
  }
  Object.assign(OW, { buildRoads, nearestLane, Path, CAR: { length: 4.9, width: 1.86 } });
  if (typeof module !== 'undefined') module.exports = OW;
})(typeof window !== 'undefined' ? window : globalThis);
