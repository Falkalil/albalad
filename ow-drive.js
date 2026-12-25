/* ow-drive.js — arcade handling for the car the player drives, with wall sliding.
 * No dependencies and no physics engine. The handling formula follows Leonida (MIT, BridgeMind).
 * a = heading angle: 0 faces +x, grows counter-clockwise; forward = (cos a, sin a).
 */
(function (root) {
  const OW = root.OW || (root.OW = {});
  const CARS = {
    sedan: { top: 22, accel: 5.5, brake: 11, reverse: 5, turn: 1.75, grip: 0.16, slide: 0.035, L: 4.9, W: 1.86 },
    suv: { top: 19, accel: 4.8, brake: 10, reverse: 5, turn: 1.5, grip: 0.18, slide: 0.05, L: 4.9, W: 1.95 }
  };
  const zero = (v, k) => v > 0 ? Math.max(0, v - k) : Math.min(0, v + k);

  class Drive {
    /** blocked(x, y) => boolean is the game's own wall test. */
    constructor(o) {
      this.type = o.type || 'sedan'; this.paint = o.paint; this.t = Object.assign({}, CARS[this.type], o.tune); this.blocked = o.blocked || (() => false); this.bounds = o.bounds;
      this.x = o.x; this.y = o.y; this.a = o.a || 0; this.vf = 0; this.vl = 0; this.w = 0; this.spin = 0; this.steer = 0; this.hit = 0; this.odo = 0; this.t0 = 0; this.px = o.x; this.py = o.y; this.stuck = false;
      const { L, W } = this.t, p = this.rim = [], n = Math.ceil(L / 0.3), m = Math.ceil(W / 0.3);
      for (let i = 0; i <= n; i++) for (const s of [-1, 1]) p.push([-L / 2 + L * i / n, s * W / 2, i === 0 ? -1 : i === n ? 1 : 0, s]); // point and its outward side
      for (let i = 1; i < m; i++) for (const s of [-1, 1]) p.push([s * L / 2, -W / 2 + W * i / m, s, 0]);
    }
    get speed() { return Math.hypot(this.vf, this.vl) }
    free(x, y, a) {
      const c = Math.cos(a), s = Math.sin(a), B = this.bounds;
      if (B && (x < B.x0 || x > B.x1 || y < B.y0 || y > B.y1)) return false;
      for (const [u, v] of this.rim) if (this.blocked(x + u * c - v * s, y + u * s + v * c)) return false;
      return true;
    }
    /** Can the car take this pose, coming with velocity (X, Y) and turn rate w? Only the edges that lead the
     *  motion are tested: something behind the motion is being left, and testing it would trap the car. */
    enter(x, y, a, X, Y, w) {
      const c = Math.cos(a), s = Math.sin(a), B = this.bounds;
      if (B && ((x < B.x0 && X < 0) || (x > B.x1 && X > 0) || (y < B.y0 && Y < 0) || (y > B.y1 && Y > 0))) return false;
      for (const [u, v, nu, nv] of this.rim) {
        const rx = u * c - v * s, ry = u * s + v * c, nx = nu * c - nv * s, ny = nu * s + nv * c;
        if ((X - w * ry) * nx + (Y + w * rx) * ny > 1e-3 && this.blocked(x + rx, y + ry)) return false;
      }
      return true;
    }
    /** c = { gas 0..1, brake 0..1, steer -1..1 (positive = right), hand: boolean } */
    step(c, dt) {
      dt = Math.min(dt, 0.05); const t = this.t; let v = this.vf; const sp = Math.abs(v), gas = c.gas || 0, br = c.brake || 0;
      if (gas > 0) v += v < -0.3 ? gas * t.brake * dt : gas * t.accel * (1 - 0.7 * Math.min(1, sp / t.top) ** 2) * dt;
      if (br > 0) v = v > 0.5 ? Math.max(0, v - br * t.brake * dt) : Math.max(-t.reverse, v - br * t.accel * 0.6 * dt);
      if (c.hand) v = zero(v, 6 * dt);
      v = zero(v, (0.0004 * v * v + (gas || br ? 0.4 : 1.6)) * dt); this.vf = Math.max(-t.reverse, Math.min(t.top, v));
      this.vl *= Math.pow(1 - (c.hand ? t.slide : t.grip), dt * 60);
      this.steer += ((c.steer || 0) - this.steer) * Math.min(1, dt * 9);
      const auth = Math.min(1, sp / 4) / (1 + sp / 16) * (c.hand ? 1.35 : 1), want = -this.steer * t.turn * auth * (this.vf < 0 ? -1 : 1);
      this.w += (want - this.w) * (1 - Math.exp(-9 * dt));
      // keep the world velocity while the nose turns: this is what makes the car slide
      const c0 = Math.cos(this.a), s0 = Math.sin(this.a); let X = c0 * this.vf + s0 * this.vl, Y = s0 * this.vf - c0 * this.vl, a = this.a + this.w * dt;
      this.hit = 0; const n = Math.max(1, Math.ceil(Math.hypot(X, Y) * dt / 0.2)), h = dt / n;
      if (!this.enter(this.x, this.y, a, 0, 0, this.w)) { // turning would clip something: give way sideways a little, as a real car body would
        let ok = false;
        if (sp > 0.05) for (const r of [0.05, 0.12]) for (let k = 0; k < 8 && !ok; k++) { const x = this.x + Math.cos(k * Math.PI / 4) * r, y = this.y + Math.sin(k * Math.PI / 4) * r; if (this.free(x, y, a)) { this.x = x; this.y = y; ok = true } }
        if (!ok) { a = this.a; this.w = 0 }
      }
      for (let i = 0; i < n; i++) {
        const x = this.x + X * h, y = this.y + Y * h;
        if (this.enter(x, y, a, X, Y, 0)) { this.x = x; this.y = y; continue }
        const v0 = Math.hypot(X, Y), alongX = Math.abs(X) > 1e-3 && this.enter(x, this.y, a, X, 0, 0), alongY = Math.abs(Y) > 1e-3 && this.enter(this.x, y, a, 0, Y, 0);
        this.hit = Math.max(this.hit, alongX ? Math.abs(Y) : alongY ? Math.abs(X) : v0);
        if (alongX && (!alongY || Math.abs(X) > Math.abs(Y))) { this.x = x; Y = 0; X *= 0.97 }
        else if (alongY) { this.y = y; X = 0; Y *= 0.97 }
        else { X = Y = 0; break }
      }
      this.a = Math.atan2(Math.sin(a), Math.cos(a));
      const c1 = Math.cos(this.a), s1 = Math.sin(this.a); this.vf = X * c1 + Y * s1; this.vl = X * s1 - Y * c1;
      this.spin += this.vf * dt / 0.33; this.odo += Math.hypot(X, Y) * dt;
      // wedged: the driver has been trying for a while without getting anywhere. Offer or do place(...).
      this.t0 += dt; if (Math.hypot(this.x - this.px, this.y - this.py) > 1.5 || !(gas || br)) { this.t0 = 0; this.px = this.x; this.py = this.y } this.stuck = this.t0 > 4;
      return this;
    }
    /** Put the car somewhere else, standing still, e.g. at a pose from OW.nearestLane. */
    place(x, y, a) { this.x = this.px = x; this.y = this.py = y; this.a = a; this.vf = this.vl = this.w = this.steer = this.t0 = 0; this.stuck = false }
    /** A clear spot beside a door for the driver to step out, or null (then keep them in the car). */
    exit(r = 0.45) {
      const c = Math.cos(this.a), s = Math.sin(this.a), ok = (x, y) => [[0, 0], [r, 0], [-r, 0], [0, r], [0, -r]].every(([p, q]) => !this.blocked(x + p, y + q));
      for (const [u, v] of [[0.3, 1.6], [0.3, -1.6], [-1.2, 1.6], [-1.2, -1.6], [-3.2, 0], [3.2, 0]]) { const x = this.x + u * c - v * s, y = this.y + u * s + v * c; if (ok(x, y)) return { x, y } }
      return null;
    }
  }
  /** Fixed 60 Hz steps, so handling is the same on a slow phone and a fast one. */
  class FixedStep { constructor(hz = 60) { this.h = 1 / hz; this.k = 0 } run(dt, f) { this.k += Math.min(dt, 0.1); let n = 0; while (this.k >= this.h) { f(this.h); this.k -= this.h; n++ } return n } }
  Object.assign(OW, { Drive, FixedStep, CARS });
  if (typeof module !== 'undefined') module.exports = OW;
})(typeof window !== 'undefined' ? window : globalThis);
