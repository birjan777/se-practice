# SIS #06 — Report

**Name:** Khalenov Birzhan
**Group:** Monday 16:00-19:00
**Date:** 8 December 2026

---

## 1. Setup

|                                                  |                                                                                                                                                                                                                     |
|--------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------| 
| Application (name, and what it does in one line) | Equipment Desk checks fictional requests for club equipment.                                                                                                                                                        |
| The feature                                      | Check whether a club kit request can be approved.                                                                                                                                                                   |
| Starting version                                 | new                                                                                                                                                                                                                 |
| Code-based stack                                 | JavaScript, local HTML form                                                                                                                                                                                         |
| Low-code platform and plan                       | LibreOffice Calc, free desktop edition                                                                                                                                                                              |
| Assistant (tool)                                 | Gemini                                                                                                                                                                                                              |
| Exact model                                      | not displayed                                                                                                                                                                                                       |
| Environment                                      | macOS 15.2, Gemini, Node.js 24.20.0, LibreOfficeDev 26.8 alpha. Workbook visually inspected in Excel. Local HTML form. The screenshot shows the page content only, so a browser version cannot be verified from it. |

## 2. Task 1 — baseline and requirements

### 2.1 User, problem, feature and scope

A university club volunteer needs to answer a simple question before a meeting. Can the equipment desk accept a request for a particular number of kits while the desk is open? Today a volunteer could easily say yes to five kits or interpret an empty field as zero. The checker gives the same short answer each time, so a second volunteer can reproduce the decision using the same information.

The volunteer enters the number of kits and the current desk status. The smallest eligible request is one kit and the largest is four. A request outside that range receives a correction message even when the desk is closed. A valid request at a closed desk receives a closure message. All examples use fictional requests without names or contact information.

The feature ends when the decision appears. No kit changes hands and no stock is deducted. Counting available stock, recording who collected equipment and scheduling a pickup would require additional inputs. Those activities are outside this comparison. A repeat check therefore returns the same decision as long as the two inputs stay the same.

### 2.2 Acceptance criteria

| ID | Observable criterion | Kind | How I check it |
| --- | --- | --- | --- |
| AC1 | Open desk approves 1 through 4 kits | normal | Compare T1, T2 and T3 |
| AC2 | Invalid quantity displays Enter 1 to 4 | invalid input | Run T4 through T6 |
| AC3 | Closed desk rejects a valid quantity | failure | Run T8 |
| AC4 | Repeat returns the same decision | normal | Repeat T7 |
| AC5 | Quantity is validated before status | invalid input | Compare T8 and T9 |
| AC6 | Unknown status produces Check desk status | invalid input | Run T10 at the logic boundary |

### 2.3 Feature contract

| Part | Specification |
| --- | --- |
| Inputs | Two text fields. Quantity is one of the single ASCII characters 1, 2, 3 or 4. Desk status is exactly open or closed. Case and spaces matter. |
| Outputs | One decision string. No inventory write. |
| Rules | Validate quantity, then status. Closed rejects a valid request. Open approves the entered quantity. |
| Error feedback | Enter 1 to 4 / Check desk status / Desk closed. |

| # | Input | Expected result |
| --- | --- | --- |
| 1 | 2, open | Approve 2 |
| 2 | 3, closed | Desk closed |
| 3 | 0, closed | Enter 1 to 4 |

## 3. Task 2 — code-based implementation

### 3.1 Structure

| Part | File in `code/` | What it does |
| --- | --- | --- |
| Input validation | validation.js | Checks the two exact allowlists. |
| Core logic | decision.js | Applies validation first, then the desk rule. |
| User-facing output | output.js | Displays the decision as text and clears it after edits. |

### 3.2 Build and run

```sh
open code/index.html
node code/check.cjs 2 open
node tests/run.cjs
node tests/handlers.cjs
```

### 3.3 Demonstration

The student tested T1 in the HTML form. The screenshot shows quantity `2`, status `open` and the result `Approve 2` after pressing **Check request**. The command `node code/check.cjs 2 open` produced the same decision.

![Equipment Desk form showing Approve 2](evidence/code-request.png)

### 3.4 AI prompts, edits and my own decisions

| #    | Kind     | What                                                  | Why                                                                |
|------|----------|-------------------------------------------------------|--------------------------------------------------------------------|
| 1    | prompt   | The student requested completion of the supplied SIS. | The handout requires two implementations of one feature.           |
| 2    | decision | Chose stateless request.                              | This gives both versions the same boundaries and repeat behaviour. |
| 3    | edit     | Added an input handler after the review.              | The previous decision remained visible after a field changed.      |

## 4. Task 3 — low-code implementation

### 4.1 Platform

|                   |                             |
|-------------------|-----------------------------|
| Platform          | LibreOffice Calc            |
| Plan              | free desktop edition        |
| Built-in AI used? | No                          |
| Export            | lowcode/EquipmentDesk.xlsx  |

### 4.2 Configuration

| Part | How I configured it |
| --- | --- |
| Inputs | Enter literal text in blue cells in columns B and C. |
| Rules | Each decision cell checks quantity before the closed/open status. |
| Outputs | Column D recalculates the decision for each row. |
| Sample data | Rows 4–13 contain the ten fictional requests from tests/cases.json. |
| Expressions | EXACT compares case-sensitive tokens. OR combines the four permitted quantities. Nested IF branches select one message. |

### 4.3 Restrictions and workarounds

| Restriction | Workaround |
| --- | --- |
| Spreadsheet editors may automatically convert typed values. | Quantity and status input cells are formatted as text to preserve literal values. |
| An editable copy allows formula replacement. | Use a fresh original workbook when repeating a comparison. |

### 4.4 Incomplete, mocked or simulated

All ten decision cells contain working formulas. LibreOffice Calc recalculated the workbook in two successive runs. The Excel window shows the same results in evidence/lowcode-excel.jpg. No case was simulated.

![Workbook showing the decisions for T1 through T10](evidence/lowcode-excel.jpg)

## 5. Task 4 — common test suite

| ID | Category | Input | Expected | Code-based observed | Code verdict | Low-code observed | Low-code verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| T1 | normal | 2, open | Approve 2 | Approve 2 | PASS | Approve 2 | PASS |
| T2 | boundary | 1, open | Approve 1 | Approve 1 | PASS | Approve 1 | PASS |
| T3 | boundary | 4, open | Approve 4 | Approve 4 | PASS | Approve 4 | PASS |
| T4 | invalid | 0, open | Enter 1 to 4 | Enter 1 to 4 | PASS | Enter 1 to 4 | PASS |
| T5 | invalid | 5, open | Enter 1 to 4 | Enter 1 to 4 | PASS | Enter 1 to 4 | PASS |
| T6 | invalid | 2.5, open | Enter 1 to 4 | Enter 1 to 4 | PASS | Enter 1 to 4 | PASS |
| T7 | repeated | 2, open | Approve 2 | Approve 2 | PASS | Approve 2 | PASS |
| T8 | error | 3, closed | Desk closed | Desk closed | PASS | Desk closed | PASS |
| T9 | invalid | (empty), closed | Enter 1 to 4 | Enter 1 to 4 | PASS | Enter 1 to 4 | PASS |
| T10 | invalid | 2, unknown | Check desk status | Check desk status | PASS | Check desk status | PASS |

The case IDs and expected outputs were committed in 3ddd5e3 before either implementation. T7 returned Approve 2 twice in JavaScript and in both Calc recalculations. T10 exercises validation directly because the form normally restricts desk status to its two options.

## 6. Task 5 — agentic code review

### 6.1 The review

The reviewer received a source summary in an isolated conversation and was instructed to use no tools. It returned only text. Git status for the code directory was clean after the review.

What you sent, exactly:

```text
Read-only review. Do not modify files or use tools. Inspect only this pasted snapshot for correctness, security, maintainability, testing and failure handling. Give five concise numbered candidate findings with evidence or uncertainty. The local equipment desk accepts exact strings 1–4, open/closed, prints a decision and changes no stock. validation.js uses ['1','2','3','4'].includes(quantity) and ['open','closed'].includes(status); decision.js validates first then returns 'Desk closed' or 'Approve '+quantity. index.html supplies a form with quantity initially 2, open/closed select, button and empty output. output.js registers only a submit handler, prevents default, sets result.textContent = decide(form.elements.quantity.value, form.elements.status.value). tests/run.cjs loads only validation.js and decision.js in Node vm, runs ten fixture cases, including two successive decide calls for repeated input. What meaningful issues can be reproduced? Distinguish candidate risk from fact.
```

The answer, pasted unedited:

```text
1. **Confirmed test gap.** The Node suite never loads `output.js` or `index.html`. Removing the submit handler would leave all ten tests passing while the form stopped displaying decisions.
2. **Confirmed test gap.** Two successive `decide` calls cover repeated function input. To test repeated submissions, submit the form twice with different valid values and verify that the second decision replaces the first without navigation.
3. **Reproducible UI behavior, conditional concern.** Submit `2` and `open`, then change the status to `closed`. The page still shows `Approve 2` until the next submission. That matters only if users interpret the message as applying to the current fields.
4. **Conditional maintenance risk.** The form and validator both encode `open` and `closed`. If a select option’s value changes in the HTML alone, the validator can reject a choice offered by the form. The snapshot shows the values currently agree.
5. **Coverage uncertain.** The allowlist rejects near matches such as `02` and `2 `. The fixture descriptions do not establish whether those cases are tested. No validation bypass or HTML injection is evident in the described path, which writes the result through `textContent`.
```

### 6.2 The findings, investigated

| # | Finding (short) | Area | What I opened or ran | Label | Evidence or why not |
| --- | --- | --- | --- | --- | --- |
| 1 | Original suite omitted the production submit handler | testing | Read the two files loaded by tests/run.cjs | confirmed | code/output.js was never loaded by T1–T10. |
| 2 | Repeat case omitted successive event submissions | testing | Compared T7 to the handler test | confirmed | T7 called decide twice with identical input. |
| 3 | Editing left the previous decision visible | correctness | Ran the input-event regression before the fix | confirmed | code/output.js had no input handler. Assertion saw Desk closed instead of empty text. |
| 4 | Future option and validator edits could drift | maintainability | Compared index.html to validation.js | plausible | Both currently use open and closed. No current mismatch. |
| 5 | Exact-string variants absent from frozen suite | testing | Read tests/cases.json and tried 02 and trailing space | confirmed | T4–T6 check range and fractions. Both extra probes returned Enter 1 to 4. |

### 6.3 The first fix

**Finding:** #1

**What I changed, and why:** The new handler test loads the production output layer and checks cancellation and successive decisions using a small form double.

The diff

```text
diff --git a/sis-06/tests/handlers.cjs b/sis-06/tests/handlers.cjs
new file mode 100644
index 0000000..4d29f94
--- /dev/null
+++ b/sis-06/tests/handlers.cjs
@@ -0,0 +1,32 @@
+// Exercise the production handlers without a browser. The small form double
+// models only the methods and fields the handlers consume.
+const assert = require("node:assert/strict");
+const fs = require("node:fs");
+const path = require("node:path");
+const vm = require("node:vm");
+const handlers = new Map();
+const form = {
+  elements: {quantity: {value: "2"}, status: {value: "open"}},
+  addEventListener(type, callback) { handlers.set(type, callback); }
+};
+const result = {textContent: ""};
+const document = {getElementById(id) { return {request: form, result}[id]; }};
+const context = vm.createContext({document});
+for (const file of ["validation.js", "decision.js", "output.js"]) {
+  vm.runInContext(fs.readFileSync(path.join(__dirname, "../code", file), "utf8"), context);
+}
+function submit() {
+  let prevented = false;
+  handlers.get("submit")({preventDefault() { prevented = true; }});
+  assert.equal(prevented, true);
+}
+submit();
+assert.equal(result.textContent, "Approve 2");
+form.elements.status.value = "closed";
+submit();
+assert.equal(result.textContent, "Desk closed");
+console.log("PASS successive submissions replace the decision and prevent navigation");
+form.elements.quantity.value = "3";
+handlers.get("input")?.();
+assert.equal(result.textContent, "", "An edited request must clear the previous decision");
+console.log("PASS editing clears the previous decision");
diff --git a/sis-06/tests/run.cjs b/sis-06/tests/run.cjs
index bb537ad..490ca10 100644
--- a/sis-06/tests/run.cjs
+++ b/sis-06/tests/run.cjs
@@ -2,6 +2,7 @@ const fs = require("node:fs");
 const vm = require("node:vm");
 const path = require("node:path");
 const cases = require("./cases.json");
+require("./handlers.cjs");
 const context = vm.createContext({});
 for (const file of ["validation.js", "decision.js"]) {
   vm.runInContext(fs.readFileSync(path.join(__dirname, "../code", file), "utf8"), context);
@@ -9,6 +10,7 @@ for (const file of ["validation.js", "decision.js"]) {
 for (const [id, category, quantity, status, expected] of cases) {
   const outputs = Array.from({length: category === "repeated" ? 2 : 1}, () => context.decide(quantity, status));
   const ok = outputs.every(value => value === expected);
-  console.log(id, ok ? "PASS" : "FAIL", outputs.join(" / "));
+  const verdict = ok ? "PASS" : "FAIL";
+  console.log(id, verdict, outputs.join(" / "));
   if (!ok) process.exitCode = 1;
 }
```

The re-test

```text
PASS successive submissions replace the decision and prevent navigation
```

### 6.4 The second fix

**Finding:** #3

**What I changed, and why:** Clearing the previous decision on input prevents edited fields from displaying an obsolete approval or closure message.

The diff

```text
diff --git a/sis-06/code/output.js b/sis-06/code/output.js
index 53a709d..2477f10 100644
--- a/sis-06/code/output.js
+++ b/sis-06/code/output.js
@@ -2,5 +2,9 @@ const form = document.getElementById("request");
 const result = document.getElementById("result");
 form.addEventListener("submit", event => {
   event.preventDefault();
-  result.textContent = decide(form.elements.quantity.value, form.elements.status.value);
+  const {quantity, status} = form.elements;
+  result.textContent = decide(quantity.value, status.value);
+});
+form.addEventListener("input", () => {
+  result.textContent = "";
 });
```

The re-test

```text
PASS successive submissions replace the decision and prevent navigation
PASS editing clears the previous decision
```

## 7. Task 6 — security assessment

### 7.1 Threat model

| Element | For this application |
| --- | --- |
| Assets | Correct decision messages and intact workbook formulas. |
| Trust boundaries | Text supplied by a volunteer enters local validation. The workbook can be edited by its recipient. |
| Attack surfaces | Two input fields and writable decision cells in the workbook. |
| Likely misuse | Replacing a decision formula or editing a decision to look like an approval. |

### 7.2 Inspection

| Area | What I inspected | Result | Evidence |
| --- | --- | --- | --- |
| Input / output handling | Exact input allowlists and fixed messages | ok | validation.js rejects negative values and unexpected strings. |
| Injection or XSS | Output assignment and local script references | ok | output.js uses textContent. No HTML parsing of user input. |
| Permissions | Workbook write access | issue | A recipient with edit access can replace a formula in D4. |
| Public sharing | Network paths and workbook packaging | ok | Local files only. No sharing link or service configured. |
| Secrets | Source, fixture data and configuration | ok | The standalone code has no credentials or sign-in. Data cells contain fictional quantities and statuses. |

### 7.3 SAST, DAST and SCA

| Kind | What it is, in my words | What I applied to this project | Result |
| --- | --- | --- | --- |
| SAST | Inspect source without executing it | Read validation.js, decision.js and output.js. Searched code/ for HTML injection, evaluation, network and storage calls. | No matches in the browser scripts. The Node CLI evaluates only fixed project scripts. |
| DAST | Exercise running behaviour using unexpected input | Called the local production decision function with negative, padded, tag-like and 10000-character strings. | Every probe returned Enter 1 to 4. The T1 screenshot confirms ordinary browser submission. These invalid-input probes exercised the decision function directly. |
| SCA | Identify imported components and third-party dependencies | Inspected HTML script references and Node built-in imports. | No third-party runtime dependencies in the code version. Spreadsheet editor updates remain external. |

### 7.4 Agent tool permissions and prompt-injection exposure

The implementation assistant could read local project files, write the working copy and run local tests. The reviewer received only pasted text and used no tools. Neither implementation calls a model. Input values never become instructions to a runtime agent. An editable workbook from another person still requires inspection before reuse.

## 8. Task 7 — compare the approaches

### 8.1 Time, in minutes

| Phase | Code-based | Low-code |
| --- | --- | --- |
| Setup | 0 | 0 |
| Implementation | 0 | 1 |
| Debugging | 1 | 0 |
| Testing | 0 | 0 |

Approximate elapsed minutes for the automated build, rounded to the nearest minute. Shared case preparation is excluded. The initial code build occupied 22 seconds and workbook generation 40 seconds. Calc recalculation and verification took four seconds. Review and correction time overlaps other work. GUI evidence collection and report preparation are excluded. These measurements describe this assisted session only.

### 8.2 Comparison matrix

| Criterion | Code-based | Low-code | Evidence |
| --- | --- | --- | --- |
| Test pass count | 10/10 | 10/10 | Section 5, same frozen cases |
| Customization | Edit one decision function | Edit a formula and fill down | decision.js and D4:D13 |
| Maintainability | Text diffs and two test runners | Formulas visible per row | Sections 4.2 and 6.3 |
| Security controls | Exact allowlists and text output | Text inputs and editable formulas | Section 7.2 |
| Portability / versioning | HTML and JavaScript in Git | XLSX opens in Calc and Excel | Fix commits and Excel screenshot |
| Cost | No package or subscription required | Free LibreOffice desktop | Section 1 and code/README.md |

### 8.3 My selection

**Selected:** code-based

Both versions passed all ten contract cases. The code version is the better choice for changes to the desk policy because one edit updates the decision for every request. Its regression tests also check what happens after the volunteer edits the form. Calc is convenient when the volunteer wants to compare several independent requests on a single screen.

## 9. Task 8 — final engineering decision

### 9.1 Summary

| | |
| --- | --- |
| Confirmed defects | The initial suite missed form events, and the form retained a stale decision after input changed. |
| Fixes | Added handler regression checks and cleared the output on edits. |
| Remaining limitations | The handler double does not verify actual browser event delivery or rendering. |
| Residual security risks | Workbook edits can change the displayed decision. The checker cannot authorize a real transfer. |

### 9.2 Release decision

**Decision:** Ready with conditions

All ten decision cases passed in both implementations. The supplied screenshot verifies the first approval in the browser. Release for a local demonstration remains conditional on checking that editing the quantity clears that approval in the browser. The workbook must be distributed from a verified copy because its decision formulas are editable.

## 10. Reflection

<!-- Write your reflection below this line -->

I tested the Equipment Desk form with a request for two kits. I selected open, clicked Check request, and saw Approve 2. My screenshot shows what happened for that request. It leaves one question open. What happens to the message if I change the quantity before clicking the button again?

The AI review helped me understand why this question matters. All ten cases passed in both versions, but the original JavaScript tests only checked the decision function. They are the could still pass while the form showed an old approval. After the fix, editing a field clears the previous result. A separate test now checks that behaviour.

One review comment needed a closer look. The form and the validator both of this use open and closed. After all of this results the my point is  pointed out that these lists could become different after a future change. At the time of the review, they matched. I would keep this as a maintenance risk. For me, the main lesson was to check what each test actually proves before deciding that a feature is ready.

 
**Next improvement:** Add a browser test that checks whether editing the quantity clears the previous approval.


## 11. AI evidence appendix

At least **two** complete exchanges.

### 11.1 Exchange 1

| |                                                                         |
| --- |-------------------------------------------------------------------------|
| Tool and date | Gemini, 8 December 2026                                                 |
| Exact model | not displayed                                                           |
| Prompt (summary) | Read-only code review (Task 5).                                                                        |
| Output I used | Local form, decision module, workbook and common fixtures.              |
| Problems I found in it | The original tests omitted the submit handler.                          |
| Changes I made | Added handler tests and cleared stale output.                           |
| Verification sources | Frozen cases, Calc recalculation, tests/run.cjs and tests/handlers.cjs. |

### 11.2 Exchange 2

| |                                                                |
| --- |----------------------------------------------------------------|
| Tool and date | Gemini, 8 December 2026                                        |
| Exact model | not displayed                                                  |
| Prompt (summary) | Review details without modifying files.                        |
| Output I used | Five candidate findings in section 6.1.                        |
| Problems I found in it | Possible future option drift is not a current defect.          |
| Changes I made | Investigated every finding and committed two fixes.            |
| Verification sources | Fix commits 15188f8 and 2c44604 and the before/after assertion. |

### 11.3 Checks I am keeping as FAIL or ERROR

| Check | Why it stays                                  |
|-------|-----------------------------------------------|
| L16   | Personal reflection reserved for the student. |

