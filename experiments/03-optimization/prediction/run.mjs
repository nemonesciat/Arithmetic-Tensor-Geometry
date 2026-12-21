import { batch } from "./orbits.mjs";
// Node 24. Run from this directory. No packages required.
import fs from "node:fs";
import assert from "node:assert/strict";
import { createHash } from "node:crypto";

const control = process.argv.includes("--random");
const label = process.argv[2];
const raw = fs.readFileSync(label + ".data");
assert.equal(
  createHash("sha256").update(raw).digest("hex"),
  {
    seeds: "1f3f83c0d8485ae9148061389d19628607e3f5660e3d6f40ec9102fb398bb12f",
    banknote:
      "d0539aaed2139ba7a587b3e34fb345ce503ff7d5d33dbf9912d8e195ce425cb9",
  }[label],
);
const rows = raw
  .toString()
  .trim()
  .split(/\r?\n/)
  .map((l) =>
    l
      .trim()
      .split(/[,\s]+/)
      .map(Number),
  );
const dim = rows[0].length,
  classes = [...new Set(rows.map((row) => row[dim - 1]))];
assert.ok(
  rows.every((row) => row.length === dim && row.every(Number.isFinite)),
);
const seq = (n) => Array.from({ length: n }, (_, i) => i);
const sum = (a) => a.reduce((x, y) => x + y, 0),
  mean = (a) => sum(a) / a.length;
const dot = (a, b) => sum(a.map((v, i) => v * b[i]));
const range = (n, a, s) => seq(n).map((k) => (a + k * s) % n);
const quant = (values, p) => {
  const a = values.slice().sort((a, b) => a - b),
    k = p * (a.length - 1),
    l = Math.floor(k);
  return a[l] + (a[Math.ceil(k)] - a[l]) * (k - l);
};
const med = (a) => quant(a, 0.5);
function csv(name, values) {
  const keys = Object.keys(values[0]);
  assert.ok(
    values.every((row) =>
      Object.values(row).every(
        (v) => typeof v === "string" || Number.isFinite(v),
      ),
    ),
  );
  fs.writeFileSync(
    (control ? "random-" : "") + label + "-" + name + ".csv",
    [
      keys.join(","),
      ...values.map((row) => keys.map((k) => row[k]).join(",")),
    ].join("\n") + "\n",
  );
}
function random(seed) {
  let a = seed | 0;
  return () => {
    a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
function shuffle(a, r) {
  a = a.slice();
  for (let i = a.length - 1; i > 0; i--) {
    const j = Math.floor((i + 1) * r());
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
}
const n = 120,
  epochs = 10,
  lambda = 0.1,
  reps = 40;
const indices = seq(n),
  D = seq(dim),
  C = seq(classes.length),
  zeros = () => Array(classes.length * dim).fill(0);
function dataset(rep) {
  const rng = random(90101 + rep);
  const train = [],
    test = [];
  for (const c of classes) {
    const group = shuffle(
      rows.filter((v) => v[dim - 1] === c),
      rng,
    );
    train.push(...group.slice(0, n / classes.length));
    test.push(...group.slice(n / classes.length));
  }
  const means = seq(dim - 1).map((j) => mean(train.map((v) => +v[j])));
  const sd = means.map((m, j) =>
    Math.sqrt(mean(train.map((v) => (v[j] - m) ** 2))),
  );
  const transform = (v) => [...means.map((m, j) => (v[j] - m) / sd[j]), 1];
  const norm = Math.max(
    ...train.map((v) => Math.sqrt(dot(transform(v), transform(v)))),
  );
  const data = (v) => ({
    x: transform(v).map((a) => a / norm),
    y: classes.indexOf(v[dim - 1]),
  });
  const perm = shuffle(train, rng);
  return {
    scrambled: perm.map(data),
    ordered: perm
      .slice()
      .sort((a, b) => a[0] - b[0])
      .map(data),
    test: test.map(data),
  };
}
function solve(train) {
  const H = D.map((j) =>
    D.map(
      (k) => mean(train.map(({ x }) => x[j] * x[k])) + Number(j === k) * lambda,
    ),
  );
  const M = H.map((h, j) => [
    ...h,
    ...C.map((c) => mean(train.map(({ x, y }) => (y === c ? x[j] : 0)))),
  ]);
  for (const j of D) {
    const d = M[j][j];
    assert.ok(d > 0);
    M[j] = M[j].map((a) => a / d);
    for (const k of D)
      if (k !== j) M[k] = M[k].map((a, i) => a - M[k][j] * M[j][i]);
  }
  const opt = C.flatMap((c) => D.map((j) => M[j][dim + c]));
  const energy = (v) =>
    sum(
      C.map((c) => {
        const w = v.slice(c * dim, c * dim + dim);
        return sum(H.map((row, j) => dot(row, w) * w[j]));
      }),
    ) / 2;
  return { opt, energy };
}
function step(v, { x, y }, eta) {
  for (let c = 0; c < classes.length; c++) {
    const b = dim * c;
    let e = c === y ? -1 : 0;
    for (let j = 0; j < dim; j++) e += x[j] * v[b + j];
    for (let j = 0; j < dim; j++)
      v[b + j] -= eta * (x[j] * e + lambda * v[b + j]);
  }
}
function evalTest(w, test) {
  return mean(
    test.map(
      ({ x, y }) =>
        sum(
          C.map(
            (c) =>
              (dot(x, w.slice(dim * c, dim * c + dim)) - Number(c === y)) ** 2,
          ),
        ) / 2,
    ),
  );
}
function H(x, v, shift = 0) {
  const u = zeros();
  for (const c of C) {
    const b = c * dim;
    let t = 0;
    for (const j of D) t += x[j] * v[b + j];
    for (const j of D) u[b + j] = x[j] * t + (lambda - shift) * v[b + j];
  }
  return u;
}
const add = (a, b) => a.map((v, i) => v + b[i]);
function predictor(train, eta, start) {
  const h = lambda + mean(train.map(({ x }) => dot(x, x))) / dim,
    r = 1 - eta * h;
  const anchor = zeros();
  for (const { x, y } of train)
    for (const j of D) anchor[y * dim + j] += x[j] / (n * h);
  const forces = train.map(({ x, y }) => {
    const v = H(x, anchor);
    return v.map((a, k) => (Math.floor(k / dim) === y ? x[k % dim] : 0) - a);
  });
  const center = forces.reduce(add, zeros()).map((x) => x / n);
  const f = forces.map((row) => row.map((x, i) => x - center[i]));
  const gram = D.map((j) =>
    D.map(
      (k) => mean(train.map(({ x }) => x[j] * x[k])) + Number(j === k) * lambda,
    ),
  );
  const energy = (v) =>
    dot(
      v,
      v.map((_, i) =>
        dot(gram[i % dim], v.slice(i - (i % dim), i - (i % dim) + dim)),
      ),
    ) / 2;
  const check = !control && process.argv.includes("--orbits") ? batch(f,start,r,eta) : null;
  return (order, stride) => {
    const z = zeros(),
      u = zeros(),
      v = zeros(),
      p = zeros(),
      q = zeros();
    let prefix = 0;
    for (const i of order) {
      const x = train[i].x;
      const hu = H(x, u, h),
        hz = H(x, z, h),
        hp = H(x, p);
      for (let j = 0; j < z.length; j++) {
        v[j] = r * v[j] - eta * hu[j];
        u[j] = r * u[j] - eta * hz[j];
        z[j] = r * z[j] + eta * f[i][j];
        q[j] += hp[j];
        p[j] += f[i][j];
      }
      prefix = Math.max(prefix, dot(p, p));
    }
    assert.ok(dot(p, p) < 1e-20);
    if (check) z.forEach((a,k)=>assert.ok(Math.abs(a-check.get(stride)[k]) < 1e-12));
    return {
      scalar: energy(z),
      one: energy(add(z, u)),
      two: energy(add(add(z, u), v)),
      prefix: Math.sqrt(prefix),
      pair: energy(q),
    };
  };
}
const logs = [],
  ranked = [];
const rank = (a, v) =>
  1 +
  a.filter((t) => t < v).length +
  0.5 * (a.filter((t) => t === v).length - 1);
const ranks = (a) => a.map((v) => rank(a, v) - (a.length + 1) / 2);
const rho = (x, y) => {
  const a = ranks(x),
    b = ranks(y);
  return dot(a, b) / Math.sqrt(dot(a, a) * dot(b, b));
};
for (let rep = 0; rep < reps; rep++) {
  const ds = dataset(rep),
    rng = random(790000 + rep);
  const start = Math.floor(n * rng());
  const rr = seq(epochs).map(() => shuffle(indices, rng));
  const candidates = [];
  for (const s of indices.filter((i) => i < 60 && i % 2 && i % 3 && i % 5)) {
    const o = control ? shuffle(indices, rng) : range(n, start, s);
    candidates.push({ s, order: o }, { s: n - s, order: o.slice().reverse() });
  }
  assert.equal(new Set(candidates.map((c) => c.s)).size, 32);
  for (const c of candidates) assert.equal(new Set(c.order).size, n);
  for (const layout of ["ordered", "scrambled"])
    for (const eta of [0.05, 0.2]) {
      const train = ds[layout];
      assert.equal(train.length, n);
      const score = predictor(train, eta, start);
      const predictions = candidates.map((c) => score(c.order, c.s));
      const winners = Object.keys(predictions[0]).map((method) => {
        const scores = predictions.map((p) => p[method]);
        return { method, scores, idx: scores.indexOf(Math.min(...scores)) };
      });
      // Evaluation starts here. Choices above see neither optimized parameters nor test data.
      const { opt, energy } = solve(train);
      for (const precision of ["float", "grid"]) {
        function evaluate(orders) {
          const v = zeros();
          for (const order of orders)
            for (const i of order) {
              step(v, train[i], eta);
              if (precision === "grid")
                for (let k = 0; k < v.length; k++)
                  v[k] = Math.round(256 * v[k]) / 256;
            }
          const gap = energy(v.map((x, i) => x - opt[i]));
          assert.ok(gap > 0);
          if (rep === 0) {
            const direct =
              evalTest(v, train) -
              evalTest(opt, train) +
              (lambda * (dot(v, v) - dot(opt, opt))) / 2;
            assert.ok(Math.abs(direct - gap) < 1e-12);
          }
          return { gap, test: evalTest(v, ds.test) };
        }
        const base = evaluate(rr),
          fixed = evaluate(Array(epochs).fill(rr[0]));
        const outcomes = candidates.map(({ order }) =>
          evaluate(Array(epochs).fill(order)),
        );
        const gaps = outcomes.map((x) => x.gap),
          best = Math.min(...gaps);
        const key = { rep, layout, eta, precision };
        for (const [i, { s }] of candidates.entries())
          logs.push({
            ...key,
            start,
            s,
            ...predictions[i],
            ...outcomes[i],
            rr: base.gap,
            rrTest: base.test,
            fixed: fixed.gap,
            fixedTest: fixed.test,
          });
        for (const { method, scores, idx } of winners) {
          let correct = 0;
          for (let i = 0; i < 32; i += 2) {
            const delta = scores[i] - scores[i + 1],
              actual = gaps[i] - gaps[i + 1];
            correct +=
              Math.abs(delta) <= 1e-11 * Math.max(scores[i], scores[i + 1]) ||
              actual === 0
                ? 0.5
                : Number(delta * actual > 0);
          }
          ranked.push({
            ...key,
            method,
            stride: candidates[idx].s,
            ratio: gaps[idx] / base.gap,
            regret: gaps[idx] / best,
            rank: rank(gaps, gaps[idx]),
            hit: Number(gaps[idx] === best),
            top8: Number(rank(gaps, gaps[idx]) <= 8),
            spearman: rho(scores, gaps),
            direction: correct / 16,
            test: outcomes[idx].test,
            rrTest: base.test,
            fixedRatio: fixed.gap / base.gap,
            oracleRatio: best / base.gap,
            ...(control
              ? {}
              : {
                  stride73:
                    gaps[candidates.findIndex((c) => c.s === 73)] / base.gap,
                }),
          });
        }
      }
    }
}
csv("outcomes", logs);
csv("selections", ranked);
