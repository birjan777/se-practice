// Exercise the production handlers without a browser. The small form double
// models only the methods and fields the handlers consume.
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");
const handlers = new Map();
const form = {
  elements: {quantity: {value: "2"}, status: {value: "open"}},
  addEventListener(type, callback) { handlers.set(type, callback); }
};
const result = {textContent: ""};
const document = {getElementById(id) { return {request: form, result}[id]; }};
const context = vm.createContext({document});
for (const file of ["validation.js", "decision.js", "output.js"]) {
  vm.runInContext(fs.readFileSync(path.join(__dirname, "../code", file), "utf8"), context);
}
function submit() {
  let prevented = false;
  handlers.get("submit")({preventDefault() { prevented = true; }});
  assert.equal(prevented, true);
}
submit();
assert.equal(result.textContent, "Approve 2");
form.elements.status.value = "closed";
submit();
assert.equal(result.textContent, "Desk closed");
console.log("PASS successive submissions replace the decision and prevent navigation");
form.elements.quantity.value = "3";
handlers.get("input")?.();
assert.equal(result.textContent, "", "An edited request must clear the previous decision");
console.log("PASS editing clears the previous decision");
