const fs = require("node:fs");
const vm = require("node:vm");
const path = require("node:path");
const cases = require("./cases.json");
const context = vm.createContext({});
for (const file of ["validation.js", "decision.js"]) {
  vm.runInContext(fs.readFileSync(path.join(__dirname, "../code", file), "utf8"), context);
}
for (const [id, category, quantity, status, expected] of cases) {
  const outputs = Array.from({length: category === "repeated" ? 2 : 1}, () => context.decide(quantity, status));
  const ok = outputs.every(value => value === expected);
  console.log(id, ok ? "PASS" : "FAIL", outputs.join(" / "));
  if (!ok) process.exitCode = 1;
}
