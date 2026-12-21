// Node 24, no dependencies. Binary labels +/-1, features have norm <=1.
import { batch } from "../prediction/orbits.mjs";
import assert from "node:assert/strict";
import fs from "node:fs";
const n = 120,
  idx = Array.from({ length: n }, (_, i) => i);
const rng = (s) => () =>
  (s = (Math.imul(1664525, s) + 1013904223) >>> 0) / 4294967296;
const mean = (a) => a.reduce((x, y) => x + y, 0) / a.length;
const shuffle = (r) => {
  const a = idx.slice();
  for (let i = 119; i; i--) {
    const j = Math.floor(r() * (i + 1));
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
};
function data(seed) {
  const r = rng(seed * 6791),
    stretch = [1, 0.5, 0.2, 0.05][seed % 4];
  return idx
    .map(() => {
      let a = r() * 2 - 1,
        b = r() * 2 - 1;
      return [
        a / Math.SQRT2,
        (b * stretch) / Math.SQRT2,
        a + 0.7 * b + 1.2 * (r() - 0.5) > 0 ? 1 : -1,
      ];
    })
    .sort((x, y) => x[0] - y[0]);
}
const dot = ([a, b], [x, y]) => a * x + b * y;
const add = ([x, y], [u, v], t = 1) => [x + t * u, y + t * v];
const sq = (x) => dot(x, x);
function predictor(D, log, eta, start, orders, fast) {
  // Taylor quadratic at zero for logistic
  const c = log ? 0.25 : 1,
    h = 0.1 + (c * mean(D.map(sq))) / 2,
    r = 1 - eta * h;
  const avg = (a) => [0, 1].map((i) => mean(a.map((v) => v[i])));
  const B = D.map(([a, b, y]) => [
    a * y * (log ? 0.5 : 1),
    b * y * (log ? 0.5 : 1),
  ]);
  const anchor = avg(B).map((x) => x / h);
  const H = (x, w, k = 0) =>
    add(
      w.map((t) => (0.1 - k) * t),
      x,
      c * dot(w, x),
    );
  const force = D.map((x, i) => add(B[i], H(x, anchor), -1)),
    m = avg(force),
    f = force.map((x) => add(x, m, -1));
  const G = [
    [1, 0],
    [0, 1],
  ].map((e) => avg(D.map((x) => H(x, e))));
  const cost = (w) =>
    dot(
      w,
      G.map((v) => dot(v, w)),
    );
  const orderScore = (o, extra) => {
    let z = [0, 0],
      u = [0, 0];
    for (const i of o) {
      if (extra)
        u = add(
          u.map((x) => r * x),
          H(D[i], z, h),
          -eta,
        );
      z = add(
        z.map((x) => r * x),
        f[i],
        eta,
      );
    }
    return cost(add(z, u));
  };
  const scores = fast
    ? Array.from(batch(f, start, r, eta).values(), cost)
    : orders.map((o) => orderScore(o, false));
  const ids = scores.map((_, i) => i).sort((i, j) => scores[i] - scores[j]);
  const vals = fast ? ids.slice(0, 2) : orders.map((_, i) => i);
  const one = new Map(vals.map((i) => [i, orderScore(orders[i], true)]));
  const pick = (a) => a.reduce((i, j) => (one.get(i) <= one.get(j) ? i : j));
  return {
    scalar: ids[0],
    two: pick(ids.slice(0, 2)),
    full: pick(vals),
    scores,
  };
}
function run(D, log, eta, o, d, mode, seed) {
  let x = 0,
    y = 0,
    u = 0,
    v = 0,
    stuck = 0;
  const rand = rng(seed);
  for (let j = 0; j < 1200; j++) {
    const [a, b, t] = D[o[j % o.length]],
      z = a * x + b * y;
    const g = log ? -t / (1 + Math.exp(t * z)) : z - t;
    let X = x - eta * (a * g + 0.1 * x),
      Y = y - eta * (b * g + 0.1 * y);
    if (d) {
      const fb = mode.startsWith("feedback"),
        sx = X + (fb ? u : 0),
        sy = Y + (fb ? v : 0);
      const A = d * Math.floor(sx / d + (mode === "random" ? rand() : 0.5)),
        B = d * Math.floor(sy / d + (mode === "random" ? rand() : 0.5));
      if (A === x && B === y && (X !== x || Y !== y)) stuck++;
      u = sx - A;
      v = sy - B;
      if (fb && mode.length > 8) {
        const grid = 2 ** -Number(mode.slice(8));
        u = grid * Math.round(u / grid);
        v = grid * Math.round(v / grid);
      }
      X = A;
      Y = B;
    }
    x = X;
    y = Y;
  }
  let F = 0.05 * (x * x + y * y),
    gx = 0.1 * x,
    gy = 0.1 * y;
  for (const [a, b, t] of D) {
    const z = a * x + b * y,
      g = log ? -t / (1 + Math.exp(t * z)) : z - t;
    F += (log ? Math.log1p(Math.exp(-t * z)) : (z - t) ** 2 / 2) / n;
    gx += (g * a) / n;
    gy += (g * b) / n;
  }
  return { x, y, F, g: Math.hypot(gx, gy), stuck: stuck / 1200 };
}
const extra = process.argv.includes("--memory"),
  rows = [],
  times = [],
  tol = 1e-12;
function timed(fn) {
  const t = performance.now(),
    v = fn();
  return [v, performance.now() - t];
}
for (let seed = 1; seed <= 16; seed++) {
  const base = data(seed),
    start = (seed * 37) % n,
    rng0 = rng(seed * 421),
    rr = Array.from({ length: 10 }, () => shuffle(rng0)).flat();
  const orders = idx
    .filter((i) => i < 60 && i % 2 && i % 3 && i % 5)
    .flatMap((s) => {
      const o = idx.map((t) => (start + s * t) % 120);
      return [o, o.slice().reverse()];
    });
  for (const log of [false, true])
    for (const eta of [0.025, 0.05, 0.1, 0.2, 0.4]) {
      const model = log ? "logistic" : "ridge";
      const [p, direct] = timed(() =>
        predictor(base, log, eta, start, orders, false),
      );
      const [b, fft] = timed(() =>
        predictor(base, log, eta, start, orders, true),
      );
      assert.equal(p.two, b.two);
      p.scores.forEach((v, i) => assert.ok(Math.abs(v - b.scores[i]) < tol));
      const [, train] = timed(() =>
        run(base, log, eta, orders[p.two], 0, "float", seed),
      );
      times.push({ seed, model, eta, direct, fft, train });
      const rms = eta * (log ? 0.5 : 1) * Math.sqrt(mean(base.map(sq)));
      let ref;
      for (const angle of [0, 22.5, 45]) {
        const rad = (angle * Math.PI) / 180,
          C = Math.cos(rad),
          S = Math.sin(rad);
        const D = base.map(([x, y, t]) => [C * x - S * y, S * x + C * y, t]);
        let baseline;
        for (const [mode, bits] of extra
          ? [
              ["float", 0],
              ...["feedback", "feedback10", "feedback12", "feedback16"].map(
                (m) => [m, 8],
              ),
            ]
          : [
              ["float", 0],
              ...[4, 5, 6, 7, 8, 9, 10, 11, 12, 16].map((i) => ["nearest", i]),
              ["feedback", 8],
              ["random", 8],
            ]) {
          const d = bits ? 2 ** -bits : 0;
          const evalOrder = (o) => run(D, log, eta, o, d, mode, seed * 811);
          const a = orders.map(evalOrder),
            R = evalOrder(rr).F;
          if (!d) {
            baseline = a;
            ref ??= a;
            a.forEach((z, i) => assert.ok(Math.abs(z.F - ref[i].F) < tol));
          }
          const sorted = a.map((z) => z.F).sort((x, y) => x - y),
            best = sorted[0],
            win = a.map((z) => +(z.F - best <= tol)).join("");
          const L = log ? 0.35 : 1.1;
          const rad0 =
            extra && d
              ? d * Math.SQRT1_2 * (1 + Math.sqrt(L / 0.1)) +
                (mode.length > 8
                  ? (2 ** -Number(mode.slice(8)) * Math.SQRT1_2) / (0.1 * eta)
                  : 0)
              : (d * Math.SQRT1_2 * (1 - (1 - 0.1 * eta) ** 1200)) /
                (0.1 * eta);
          const err = baseline.map(
            (z) => z.g * rad0 + ((log ? 0.35 : 1.1) * rad0 ** 2) / 2,
          );
          let agree = 0,
            cert = 0,
            distinct = 0;
          for (let i = 0; i < 32; i++)
            for (let j = 0; j < i; j++) {
              const diff = a[i].F - a[j].F,
                f = baseline[i].F - baseline[j].F;
              distinct += +(Math.abs(diff) > tol);
              agree +=
                Math.min(Math.abs(diff), Math.abs(f)) <= tol
                  ? 0.5
                  : +(diff * f > 0);
              if (
                (mode === "nearest" || (extra && d > 0)) &&
                Math.abs(f) > err[i] + err[j] + tol
              ) {
                cert++;
                assert.ok(f * diff > 0);
              }
            }
          const drift = a.map((z, i) =>
            Math.hypot(z.x - baseline[i].x, z.y - baseline[i].y),
          );
          if (mode === "nearest" || (extra && d > 0))
            assert.ok(Math.max(...drift) <= rad0 + tol);
          const out = {
            seed,
            model,
            eta,
            angle,
            mode,
            bits,
            start,
            rms,
            win: "w" + win,
            unique: +(sorted[1] - best > tol),
            best,
            rr: R,
            agree: agree / 496,
            distinct: distinct / 496,
            cert: mode === "nearest" || (extra && d > 0) ? cert : "",
            radius: mode === "nearest" || (extra && d > 0) ? rad0 : "",
            drift: mean(drift),
            erased: mean(a.map((z) => z.stuck)),
          };
          for (const k of ["scalar", "two", "full"]) {
            out[k] = p[k];
            out[k + "Hit"] = +win[p[k]];
            out[k + "Loss"] = a[p[k]].F;
          }
          rows.push(out);
        }
      }
    }
}
for (const [name, arr] of extra
  ? [["memory", rows]]
  : [
      ["sweep", rows],
      ["timing", times],
    ])
  fs.writeFileSync(
    name + ".csv",
    [Object.keys(arr[0]), ...arr.map(Object.values)]
      .map((a) => a.join(","))
      .join("\n") + "\n",
  );
console.log(rows.length, times.length);
