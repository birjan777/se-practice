// Load the same classic scripts as the local HTML page in an isolated context.
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");
const context = vm.createContext({});
for (const file of ["validation.js", "decision.js"]) {
  vm.runInContext(fs.readFileSync(path.join(__dirname, file), "utf8"), context);
}
const [quantity, status] = process.argv.slice(2);
console.log(context.decide(quantity, status));
