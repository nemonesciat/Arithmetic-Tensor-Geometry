// Node 24. Run from this directory. No packages required.
import fs from "node:fs";
import assert from "node:assert/strict";
import { createHash } from "node:crypto";
const wine = process.argv.includes("--wine"),
  dim = wine ? 14 : 5;
const read = fs.readFileSync(wine ? "wine.data" : "iris.data");
assert.equal(
  createHash("sha256").update(read).digest("hex"),
  wine
    ? "6be6b1203f3d51df0b553a70e57b8a723cd405683958204f96d23d7cd6aea659"
    : "6f608b71a7317216319b4d27b4d9bc84e6abd734eda7872b71a458569e2656c0",
);
const rows = read
  .toString()
  .trim()
  .split(/\r?\n/)
  .map((l) => {
    const a = l.split(",");
    if (wine) a.push(a.shift());
    return a;
  });
const classes = [...new Set(rows.map((r) => r[dim - 1]))];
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
    (wine ? "wine-" : "iris-") + name + ".csv",
    [
      keys.join(","),
      ...values.map((row) => keys.map((k) => row[k]).join(",")),
    ].join("\n") + "\n",
  );
}
const harmonic = [];
for (const n of [89]) {
  const eta = 0.1,
    r = 1 - eta;
  for (const f of [1, 2, 5, 13, 34]) {
    const target = seq(n).map((i) => Math.cos((2 * Math.PI * f * i) / n));
    const w = seq(n).map((i) => eta * r ** i);
    const random =
      ((dot(target, target) / (n - 1)) * (dot(w, w) - sum(w) ** 2 / n)) / 2;
    for (let s = 1; s < n; s++) {
      const theory =
        (eta ** 2 * (1 - r ** n) ** 2) /
        (4 * (1 + r * r - 2 * r * Math.cos((2 * Math.PI * f * s) / n)));
      const loss = mean(
        seq(n).map(
          (a) =>
            range(n, a, s).reduce((x, i) => r * x + eta * target[i], 0) ** 2 /
            2,
        ),
      );
      assert.ok(Math.abs(loss - theory) < 1e-12);
      harmonic.push({
        n,
        f,
        s,
        residue: Math.min((f * s) % n, n - ((f * s) % n)),
        loss,
        theory,
        random,
        ratio: loss / random,
      });
    }
  }
}
for (const f of [1, 2, 5, 13, 34])
  assert.ok(
    Math.abs(mean(harmonic.filter((x) => x.f === f).map((x) => x.ratio)) - 1) <
      1e-12,
  );
if (!wine) csv("harmonics", harmonic);
console.table(
  harmonic
    .filter((x) => x.s === 55)
    .map(({ f, residue, ratio }) => ({ f, residue, ratio })),
);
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
  epochs = 20,
  lambda = 0.1,
  reps = 80;
const indices = seq(n),
  D = seq(dim),
  C = seq(3),
  zeros = () => Array(3 * dim).fill(0);
function dataset(rep) {
  const rng = random(90101 + rep);
  const train = [],
    test = [];
  for (const c of classes) {
    const group = shuffle(
      rows.filter((v) => v[dim - 1] === c),
      rng,
    );
    train.push(...group.slice(0, 40));
    test.push(...group.slice(40));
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
      .sort((a, b) => a[wine ? 0 : 2] - b[wine ? 0 : 2])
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
  for (let c = 0; c < 3; c++) {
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
// Evaluate one epoch at the known optimum. Check the affine expansion
// x_end-x* = eta^2 sum_{k<l} H_l g_k(x*) + O(eta^3).
function drift(train, order, opt) {
  const prefix = zeros(),
    second = zeros();
  for (const i of order) {
    const { x } = train[i];
    const g = opt.slice();
    step(g, train[i], -1);
    for (const c of C) {
      const b = dim * c;
      const a = dot(prefix.slice(b, b + dim), x);
      for (let j = 0; j < dim; j++)
        second[b + j] += x[j] * a + lambda * prefix[b + j];
    }
    for (let j = 0; j < 3 * dim; j++) prefix[j] += g[j] - opt[j];
  }
  assert.ok(Math.max(...prefix.map(Math.abs)) < 1e-10);
  return second;
}
const results = [],
  diagnostics = [];
for (let rep = 0; rep < reps; rep++) {
  const ds = dataset(rep);
  const { opt, energy } = solve(ds.scrambled);
  const initial = energy(opt);
  const rr = seq(epochs).map((e) =>
    shuffle(indices, random(rep * epochs + e + 102000)),
  );
  const start = seq(epochs).map((e) =>
    Math.floor(n * random(rep * epochs + e + 22000)()),
  );
  const flip = rr.map((o, e) => (e % 2 ? rr[e - 1].slice().reverse() : o));
  const schedules = {
    reshuffle: rr,
    reversePairs: flip,
    rotatedRandom: start.map((a) => range(n, a, 1).map((i) => rr[0][i])),
  };
  for (const stride of indices.filter((i) => i % 2 && i % 3 && i % 5))
    schedules["stride" + stride] = start.map((a) => range(n, a, stride));
  for (const [name, schedule] of Object.entries(schedules)) {
    for (const order of schedule) assert.equal(new Set(order).size, n);
    for (const layout of ["ordered", "scrambled"]) {
      const train = ds[layout];
      for (const eta of [0.05, 0.2]) {
        const v = zeros();
        for (const order of schedule)
          for (const i of order) step(v, train[i], eta);
        const gap = energy(v.map((a, j) => a - opt[j]));
        if (name === "reshuffle")
          assert.ok(
            Math.abs(
              gap -
                (evalTest(v, train) -
                  evalTest(opt, train) +
                  (lambda * (dot(v, v) - dot(opt, opt))) / 2),
            ) < 1e-12,
          );
        results.push({
          rep,
          layout,
          eta,
          name,
          gap,
          relativeGap: gap / initial,
          testLoss: evalTest(v, ds.test),
        });
      }
      if (!["reshuffle", "stride1", "stride73"].includes(name)) continue;
      const order = schedule[0],
        rev = order.slice().reverse();
      const a = drift(train, order, opt),
        b = drift(train, rev, opt);
      const pred = a.map((v, i) => v - b[i]);
      for (const eta of [0.0001, 0.001, 0.01, 0.05, 0.2]) {
        const run = (order) => {
          const v = opt.slice();
          for (const i of order) step(v, train[i], eta);
          return v;
        };
        const f = run(order),
          r = run(rev);
        const diff = f.map((v, i) => v - r[i]),
          err = diff.map((v, i) => v - eta * eta * pred[i]);
        diagnostics.push({
          rep,
          layout,
          name,
          eta,
          cosine:
            dot(pred, diff) / Math.sqrt(dot(pred, pred) * dot(diff, diff)),
          relativeError: Math.sqrt(dot(err, err) / dot(diff, diff)),
          gapNorm: Math.sqrt(dot(diff, diff)),
        });
      }
    }
  }
}
csv("runs", results);
csv("reversal", diagnostics);
const stats = [];
for (const layout of ["ordered", "scrambled"])
  for (const eta of [0.05, 0.2]) {
    const block = results.filter((r) => r.layout === layout && r.eta === eta);
    const baseline = block.filter((r) => r.name === "reshuffle");
    for (const name of new Set(block.map((r) => r.name))) {
      const a = block.filter((r) => r.name === name);
      const ratios = a.map((v, i) => {
        assert.equal(v.rep, baseline[i].rep);
        return v.gap / baseline[i].gap;
      });
      stats.push({
        layout,
        eta,
        name,
        medianRatio: med(ratios),
        q25: quant(ratios, 0.25),
        q75: quant(ratios, 0.75),
        wins: ratios.filter((t) => t < 1).length,
        medianGap: med(a.map((t) => t.gap)),
        meanTestLoss: mean(a.map((t) => t.testLoss)),
      });
    }
  }
csv("summary", stats);

for (const s of stats.filter((s) => s.name === "stride73")) {
  const group = stats
    .filter(
      (t) =>
        t.name.startsWith("stride") && t.layout === s.layout && t.eta === s.eta,
    )
    .sort((a, b) => a.medianRatio - b.medianRatio);
  assert.equal(group.length, 32);
  const base = stats.find(
    (t) => t.name === "reshuffle" && t.layout === s.layout && t.eta === s.eta,
  );
  console.log(
    s.layout,
    s.eta,
    s.medianRatio,
    s.wins,
    "rank",
    group.indexOf(s) + 1,
    "best",
    group[0].name,
    group[0].medianRatio,
    "median across strides",
    med(group.map((t) => t.medianRatio)),
    "test ratio",
    s.meanTestLoss / base.meanTestLoss,
  );
}
console.table(
  [...new Set(diagnostics.map((a) => a.eta))].map((eta) => {
    const a = diagnostics.filter((r) => r.eta === eta);
    return {
      eta,
      cosine: med(a.map((t) => t.cosine)),
      error: med(a.map((t) => t.relativeError)),
    };
  }),
);
