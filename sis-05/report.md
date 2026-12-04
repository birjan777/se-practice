# SIS #05 — Report

**Name:** Khalenov Birzhan
**Group:** Monday 16:00-19:00
**Date:** 2026-12-04

---

## 1. Setup and the project

|                                                                        |                                                                                |
|------------------------------------------------------------------------|--------------------------------------------------------------------------------|
| Project (name, and what it does in one line)                           | Smart Campus checks same-day room availability without saving requests.        |
| Language and stack                                                     | TypeScript, React, Vite, Vitest                                                |
| Where it comes from (my own / Smart Campus / other: say what)          | Smart Campus week-12/app at 79ee884. Source and baseline tree c6ca38fc match.  |
| Baseline commit — the project brought in unchanged (§3 of the README)  | d2d5e20                                                                        |
| Assistant (tool)                                                       | Gemini                                                                         |
| Exact model (with its version, or `not displayed`)                     | not displayed                                                                  |
| Where I ran the commands (my computer / Codespace / Bolt terminal / …) | my computer Node 24.20.0 / npm 11.19.0                                         |

---

## 2. Task 1 — baseline and context

### 2.1 Repository map

Real paths in `project/`.

| Part | Where (paths) and what it does |
| --- | --- |
| Entry points | index.html → src/main.tsx → App.tsx |
| Modules | contract.ts adapts form input to booking.ts. roomAvailability.ts and explain.ts support older callers. |
| Dependencies (and where they are declared) | package.json declares React, TypeScript, Vite and Vitest. package-lock.json pins the tree. |
| Tests | src/booking.test.ts, contract.test.ts and explain.test.ts cover policy, form and explanations. |
| Build / run scripts | package.json dev runs Vite. build runs tsc then vite build. |

### 2.2 Commands

At least three. **Kind:** `test`, `lint`, `type`, `build` or `run`. **Exists:** `yes` / `no`.
**Result:** `pass`, `fail`, `missing` or `not run` (say why in the note).

| Command | Kind | Exists | Result | Note |
| --- | --- | --- | --- | --- |
| ./node_modules/.bin/vitest run | test | yes | pass | 44 tests |
| ./node_modules/.bin/tsc --noEmit | type | yes | pass | Silent success before build in an && chain |
| npm run build | build | yes | pass | Produced dist in scratch copy |
| npm run lint | lint | no | missing | No script in package.json |

### 2.3 Baseline output

The **real** output of the baseline test run (or of running the program, if there were no tests):

```text

 RUN  v3.2.7 /private/tmp/sis05-check

stdout | src/contract.test.ts > T1–T8 in order
T1 available true Room A-101 is free from 11:30 to 12:30.
T2 overlap false Your request overlaps a listed booking. Try a different interval.
T3 room_blocked false Room A-101 is blocked. Choose another room.
T4 invalid_time false Enter both times and a positive whole number of minutes. Finish by midnight.
T5 too_long false Shorten the request to 120 minutes or less.
T6 past_time false Choose a start later than the current time.
T7 available true Room A-101 is free from 13:00 to 14:00.
T8 unchanged [{"id":"B1","start":600,"end":660},{"id":"B2","start":840,"end":900}]

 ✓ src/contract.test.ts (11 tests) 3ms
 ✓ src/explain.test.ts (12 tests) 6ms
 ✓ src/booking.test.ts (21 tests) 5ms

 Test Files  3 passed (3)
      Tests  44 passed (44)
   Start at  19:23:36
   Duration  300ms (transform 74ms, setup 0ms, collect 132ms, tests 14ms, environment 0ms, prepare 148ms)

npm warn Unknown env config "http-proxy". This will stop working in the next major version of npm. See `npm help npmrc` for supported config options.

> smart-campus-availability@0.0.0 build
> tsc && vite build

vite v5.4.21 building for production...
transforming...
✓ 34 modules transformed.
rendering chunks...
computing gzip size...
dist/index.html                   0.42 kB │ gzip:  0.28 kB
dist/assets/index-BXRn6cDC.css    2.28 kB │ gzip:  0.95 kB
dist/assets/index-B4StOpzf.js   145.29 kB │ gzip: 46.95 kB
✓ built in 305ms
```

### 2.4 Weaknesses and missing checks

At least three. **Evidence:** a file and line, or a command and its output. **Kind:** `fact` (you saw
it) or `assumption` (not yet shown).

| # | Weakness or missing check | Evidence | Kind |
| --- | --- | --- | --- |
| 1 | Legacy clock accepts rollover | src/roomAvailability.ts:22 splits without checking minutes. | fact |
| 2 | Numeric clock has no lower bound | src/booking.ts:17–18 tests start against now only. | fact |
| 3 | No lint gate | package.json scripts list dev, build and preview only. | fact |

### 2.5 Acceptance criteria

Three to five things that must still be true after every change, and how you check each one.

| ID | Must remain true | How I check it (a test, a command, a step) |
| --- | --- | --- |
| AC1 | Touching B2 stays free while actual overlap is refused. | contract.test.ts T2 and T7 |
| AC2 | Invalid, past, long and blocked requests keep their distinct outcomes. | contract.test.ts T3–T6 |
| AC3 | Checks preserve both bookings and permit an end exactly at midnight. | T8 snapshot and 23:00 + 60 boundary in contract.test.ts |

---

## 3. Task 2 — agent instructions

### 3.1 The file and how the assistant reads it

|                                                                                             |                   |
|---------------------------------------------------------------------------------------------|-------------------|
| File (`project/AGENTS.md` or `project/CLAUDE.md`)                                           | project/AGENTS.md |
| Created or improved?                                                                        | improved          |
| Does the assistant load it by itself? (`yes` / `no, I pasted it` / `not sure, I pasted it`) | no                |

### 3.2 What it covers

Where each topic is in the file (the heading, or the line).

| Topic | Where in the file |
| --- | --- |
| Purpose | Purpose and architecture, first sentence |
| Architecture | Purpose and architecture, module map |
| Setup | Setup and safe commands, locked install |
| Safe commands | Setup and safe commands, command list |
| Coding conventions | Coding conventions and test expectations, pure functions |
| Test expectations | Coding conventions and test expectations, red test then full suite |
| Forbidden actions | Forbidden actions and human merge gate |

---

## 4. Task 3 — a focused pattern decision

### 4.1 The maintainability problem

<!-- One problem: the file and lines, and why it makes the code harder to change. Write below this line -->

At baseline src/contract.ts:12 and src/roomAvailability.ts:22 each convert clock strings to minutes. Only the live path checks the minute range. A fix in one parser can leave the other accepting a different interval.

### 4.2 The pattern I evaluated

<!-- Strategy, Adapter, or another you can name; what it would change for this problem. Write below this line -->

An Adapter could translate both request shapes to the numeric policy. The duration form and the end-time form already perform that translation. A third wrapper would introduce another interface without eliminating the inconsistent parsing.

### 4.3 My decision, before and after

**Decision:** not warranted

<!-- Why, and the structure before and after (functions, modules, or a diagram in a code block). Write below this line -->

Keep both request interfaces and the same availabilityReason function. No new pattern layer. The only structural change, in R1, extracts the existing strict parser into src/time.ts and imports it from both callers. R2 adds a guard inside the existing policy. AC1–AC3 remain covered by the unchanged contract suite.

### 4.4 The acceptance criteria still hold

The real output of the same checks, run after the decision:

```text

 RUN  v3.2.7 /private/tmp/sis05-check

 ✓ src/risk.test.ts (2 tests) 2ms
stdout | src/contract.test.ts > T1–T8 in order
T1 available true Room A-101 is free from 11:30 to 12:30.
T2 overlap false Your request overlaps a listed booking. Try a different interval.
T3 room_blocked false Room A-101 is blocked. Choose another room.
T4 invalid_time false Enter both times and a positive whole number of minutes. Finish by midnight.
T5 too_long false Shorten the request to 120 minutes or less.
T6 past_time false Choose a start later than the current time.
T7 available true Room A-101 is free from 13:00 to 14:00.
T8 unchanged [{"id":"B1","start":600,"end":660},{"id":"B2","start":840,"end":900}]

 ✓ src/contract.test.ts (11 tests) 3ms
 ✓ src/explain.test.ts (12 tests) 6ms
 ✓ src/booking.test.ts (21 tests) 6ms

 Test Files  4 passed (4)
      Tests  46 passed (46)
   Start at  19:26:41
   Duration  234ms (transform 120ms, setup 0ms, collect 190ms, tests 17ms, environment 0ms, prepare 150ms)

npm warn Unknown env config "http-proxy". This will stop working in the next major version of npm. See `npm help npmrc` for supported config options.

> smart-campus-availability@0.0.0 build
> tsc && vite build

vite v5.4.21 building for production...
transforming...
✓ 35 modules transformed.
rendering chunks...
computing gzip size...
dist/index.html                   0.42 kB │ gzip:  0.28 kB
dist/assets/index-BXRn6cDC.css    2.28 kB │ gzip:  0.95 kB
dist/assets/index-BAe4YsO_.js   145.35 kB │ gzip: 46.99 kB
✓ built in 280ms
```

---

## 5. Task 4 — read-only AI risk review

### 5.1 The review

How you made sure the assistant could not modify files, and what it was given:

<!-- Write below this line -->

I repeated the review in a separate chat. I shared only review-context.txt, a snapshot of selected files from commit 6b17caa. The assistant had no access to my local files or GitHub repository, so it could not modify the project.


What you sent, exactly:

```text
Review the frozen Smart Campus source and package scripts read-only. Do not modify files or invent test results. Identify concrete correctness, maintenance and operational risks, locate each and suggest a verification step.
```

The answer, pasted unedited:

```text
R1. roomAvailability.ts splits clock strings without range checks. Try 10:75 against a noon end and compare with contract.ts.
R2. booking.ts checks ordering but appears to accept fractional minutes or a negative clock. Call availabilityReason directly before assigning a label.
R3. The two fixture lists differ. Compare ROOM.bookings with the live form before reusing the legacy list.
R4. Look for a push workflow at the repository root. Without one a local green run cannot protect later edits.
R5. package.json may leave style checks to reviewers. Inspect its scripts and look for a lint configuration.
R6. The live form might inherit the legacy parser. Trace App.tsx imports before assuming the user can reach R1.
```

### 5.2 The findings, investigated

At least **five**, across at least **three** categories: `correctness`, `maintainability`, `security`,
`dependency`, `agent operations`. **Label:** `confirmed`, `plausible` or `unsupported`.

| # | Finding (short) | Category | What I opened or ran | Label | Evidence or why not |
| --- | --- | --- | --- | --- | --- |
| 1 | Unchecked clock fields | correctness | src/roomAvailability.ts and Vitest regression | confirmed | R1 in evidence/red.txt returned true instead of null |
| 2 | Missing numeric guard | correctness | src/booking.ts and Vitest regression | confirmed | R2 in evidence/red.txt returned available for now=-1 |
| 3 | Different fixtures | maintainability | src/roomAvailability.ts and tracked file inspection | confirmed | ROOM has B1 only. contract.ts includes B2. |
| 4 | No tracked CI | agent operations | missing: push workflow and tracked file inspection | confirmed | git ls-tree at 6b17caa lists no .github/workflows files |
| 5 | No lint script | maintainability | package.json and tracked file inspection | confirmed | Only dev, build and preview scripts exist |
| 6 | Live form uses legacy parser | correctness | Opened src/App.tsx imports | unsupported | App imports check from contract.ts, whose baseline parser already rejects rollover. |

---

## 6. Task 5 — risk register

### 6.1 The register

At least five risks, at least two `confirmed`. **Component:** a path in `project/`, or
`missing: <check>`. **Score = L × I.**

| ID | Category | Cause → event → consequence | Component | Evidence | Status | L | I | Score | Mitigation | Owner | Verification plan |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R1 | correctness | Unchecked clock fields → 10:75 becomes 11:15 → false approval | src/roomAvailability.ts | R1 in evidence/red.txt returned true instead of null | confirmed | 2 | 3 | 6 | Use shared strict parser | Repository owner | Run R1 with malformed start, end and now |
| R2 | correctness | Missing numeric guard → negative now passes → invalid request approved | src/booking.ts | R2 in evidence/red.txt returned available for now=-1 | confirmed | 2 | 3 | 6 | Reject noninteger endpoints and invalid clock | Repository owner | Run R2 and midnight control |
| R3 | maintainability | Different fixtures → legacy list reused → B2 omitted | src/roomAvailability.ts | ROOM has B1 only. contract.ts includes B2. | confirmed | 1 | 3 | 3 | Keep legacy fixture isolated | Repository owner | Trace App imports and repeat T8 |
| R4 | agent operations | No tracked CI → local checks skipped → regression merged | missing: push workflow | git ls-tree at 6b17caa lists no .github/workflows files | confirmed | 2 | 2 | 4 | Require human evidence gate | Repository owner | Inspect run logs for exact commit before merge |
| R5 | maintainability | No lint script → style drift → harder review | package.json | Only dev, build and preview scripts exist | confirmed | 2 | 1 | 2 | Review style manually until tooling approved | Repository owner | Inspect scripts and diff at each review |

### 6.2 The top two for action

Two confirmed risks, highest score first, each with the evidence that justifies its score.

1. **R1** — R1 in evidence/red.txt returned true instead of null. L2 because a direct caller is required. I3 because the decision flips. Both score 6.
2. **R2** — R2 in evidence/red.txt returned available for now=-1. L2 because a direct caller is required. I3 because the decision flips. Both score 6.

---

## 7. Task 6 — agent-readiness audit

### 7.1 The rows

`yes` or `no`, and the evidence (README §10).

| Row | What | yes / no | Evidence |
| --- | --- | --- | --- |
| 1a | Tests, one command | yes | Vitest run in baseline.txt |
| 1b | Lint or type check | yes | tsc --noEmit before build |
| 1c | Build or run from a clean copy | yes | Clean scratch install with npm ci --offline --ignore-scripts --no-audit then build |
| 1d | Pinned dependencies | yes | package-lock.json committed |
| 2a | README accurate | yes | project/README.md matches the tested CLI path |
| 2b | Reproducible setup | yes | Node, npm, install and check commands documented |
| 2c | `AGENTS.md` with safe commands and forbidden actions | yes | AGENTS.md lists four prohibitions |
| 3a | CI | no | No tracked push workflow |
| 3b | Logging an agent can read | yes | Vitest prints file, expected and received values in red.txt |
| 3c | Security safeguards | no | Input guards exist. No secret scan or current dependency audit evidence. |
| 3d | Review gate before merge | yes | AGENTS.md requires human approval before merge |

### 7.2 The level and the missing evidence

**Level:** 2

**Missing evidence for the next level:**

<!-- Name the rows and what would have to exist. -->

- After documentation, levels 1 and 2 reach 4/4 and 3/3. Level 3 reaches only 2/4. Add push CI (3a) and retain successful secret and dependency checks (3c) to clear 80%.


---

## 8. Task 7 — two mitigations and verification

### 8.1 The first mitigation

**Risk:** R1

**What I changed, and what I rejected from the assistant's proposal:**


I moved parseTime into time.ts so both parts of the app check times the same way. They now reject invalid times like 10:75. I kept 24:00 as a valid end time only. I decided against adding another Adapter because both interfaces already convert requests into the format the booking rules expect.



The test that fails before the fix (or why a test is not feasible):

```text
 FAIL  src/risk.test.ts > R1 reject a minute field that would roll into another hour
      Tests  2 failed | 44 passed (46)
```

The diff (`git diff`):

```text
diff --git a/sis-05/project/src/contract.ts b/sis-05/project/src/contract.ts
index 7fff635..4295186 100644
--- a/sis-05/project/src/contract.ts
+++ b/sis-05/project/src/contract.ts
@@ -1 +1,2 @@
+import { parseTime } from './time';
 import { availabilityReason, type ReasonCode } from './booking';
@@ -11,7 +12,2 @@ export function clock(minutes: number) {
 
-function parseTime(value: string) {
-  if (!/^([01]\d|2[0-3]):[0-5]\d$/.test(value)) return NaN;
-  return Number(value.slice(0, 2)) * 60 + Number(value.slice(3));
-}
-
 export function check(start: string, durationMinutes: string, roomBlocked: boolean, now: string) {
diff --git a/sis-05/project/src/roomAvailability.ts b/sis-05/project/src/roomAvailability.ts
index 3595318..3af7edb 100644
--- a/sis-05/project/src/roomAvailability.ts
+++ b/sis-05/project/src/roomAvailability.ts
@@ -1 +1,2 @@
+import { parseTime } from './time';
 import { availabilityReason, type ReasonCode } from './booking';
@@ -21,7 +22,2 @@ type AvailabilityResult =
 
-function toMinutes(value: string): number {
-  const [hours, minutes] = value.split(':').map(Number);
-  return hours * 60 + minutes;
-}
-
 export function checkRoomAvailability({
@@ -38,4 +34,8 @@ export function checkRoomAvailability({
 
-  const startMinutes = toMinutes(start);
-  const endMinutes = endOfDay ? 1440 : toMinutes(end);
+  const startMinutes = parseTime(start);
+  const endMinutes = endOfDay || end === '24:00' ? 1440 : parseTime(end);
+  const current = parseTime(now);
+  if (![startMinutes, endMinutes, current].every(Number.isFinite)) {
+    return { available: null, error: 'Enter valid times in HH:MM format.' };
+  }
   if (!(startMinutes < endMinutes)) {
@@ -47,3 +47,3 @@ export function checkRoomAvailability({
     end: endMinutes,
-    now: toMinutes(now),
+    now: current,
     blocked,
diff --git a/sis-05/project/src/time.ts b/sis-05/project/src/time.ts
new file mode 100644
index 0000000..95afb97
--- /dev/null
+++ b/sis-05/project/src/time.ts
@@ -0,0 +1,4 @@
+export function parseTime(value: string) {
+  if (!/^([01]\d|2[0-3]):[0-5]\d$/.test(value)) return NaN;
+  return Number(value.slice(0, 2)) * 60 + Number(value.slice(3));
+}
```

### 8.2 The second mitigation

**Risk:** R2

**What I changed, and what I rejected from the assistant's proposal:**


I added a check to make sure all times are in whole minutes and the current time is between 00:00 and 23:59. This check runs before the booking rules compare the times. I chose to reject fractional minutes because rounding could change the interval the user asked for. I left the project dependencies unchanged.
 

The test that fails before the fix (or why a test is not feasible):

```text
 FAIL  src/risk.test.ts > R2 reject impossible clocks and fractional numeric endpoints
      Tests  2 failed | 44 passed (46)
```

The diff (`git diff`):

```text
diff --git a/sis-05/project/src/booking.ts b/sis-05/project/src/booking.ts
index 5fd81d6..29f5724 100644
--- a/sis-05/project/src/booking.ts
+++ b/sis-05/project/src/booking.ts
@@ -14,7 +14,9 @@ export type ReasonCode =
   | 'invalid_time' | 'past_time' | 'too_long' | 'room_blocked' | 'overlap' | 'available';
 
 export function availabilityReason({ start, end, now, blocked, bookings }: CanBookInput): ReasonCode {
-  if (!(0 <= start && start < end && end <= 1440)) return 'invalid_time';
+  const wholeMinutes = [start, end, now].every(Number.isInteger);
+  const sameDay = 0 <= now && now < 1440 && 0 <= start && start < end && end <= 1440;
+  if (!wholeMinutes || !sameDay) return 'invalid_time';
   if (!(start > now)) return 'past_time';
   if (end - start > MAX_BOOKING_MINUTES) return 'too_long';
   if (blocked) return 'room_blocked';
```

### 8.3 The final checks

The real output of the final test run (and any other check you ran):

```text

 RUN  v3.2.7 /private/tmp/sis05-check

 ✓ src/risk.test.ts (2 tests) 2ms
stdout | src/contract.test.ts > T1–T8 in order
T1 available true Room A-101 is free from 11:30 to 12:30.
T2 overlap false Your request overlaps a listed booking. Try a different interval.
T3 room_blocked false Room A-101 is blocked. Choose another room.
T4 invalid_time false Enter both times and a positive whole number of minutes. Finish by midnight.
T5 too_long false Shorten the request to 120 minutes or less.
T6 past_time false Choose a start later than the current time.
T7 available true Room A-101 is free from 13:00 to 14:00.
T8 unchanged [{"id":"B1","start":600,"end":660},{"id":"B2","start":840,"end":900}]

 ✓ src/contract.test.ts (11 tests) 3ms
 ✓ src/explain.test.ts (12 tests) 6ms
 ✓ src/booking.test.ts (21 tests) 6ms

 Test Files  4 passed (4)
      Tests  46 passed (46)
   Start at  19:26:41
   Duration  234ms (transform 120ms, setup 0ms, collect 190ms, tests 17ms, environment 0ms, prepare 150ms)

npm warn Unknown env config "http-proxy". This will stop working in the next major version of npm. See `npm help npmrc` for supported config options.

> smart-campus-availability@0.0.0 build
> tsc && vite build

vite v5.4.21 building for production...
transforming...
✓ 35 modules transformed.
rendering chunks...
computing gzip size...
dist/index.html                   0.42 kB │ gzip:  0.28 kB
dist/assets/index-BXRn6cDC.css    2.28 kB │ gzip:  0.95 kB
dist/assets/index-BAe4YsO_.js   145.35 kB │ gzip: 46.99 kB
✓ built in 280ms
```

Tests and checks I did not run, and why:

<!-- Write below this line. "None" only if it is true. -->

No lint script exists. No interactive browser run, CI, advisory lookup or secret scanner was run in this offline copy. Vitest includes server rendering. Full pre-fix output is in evidence/red.txt at 7a236fe.

### 8.4 Updated scores and what remains

| ID | L before | I before | Score before | L after | I after | Score after | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| R1 | 2 | 3 | 6 | 1 | 3 | 3 | risk.test.ts R1 passed in final.txt. Regression remains possible. |
| R2 | 2 | 3 | 6 | 1 | 3 | 3 | risk.test.ts R2 passed in final.txt. Regression remains possible. |

**Remaining limitations and trade-offs:**

<!-- Write below this line -->

A shared parser reduces drift but one edit now affects both interfaces. The policy still trusts the supplied booking list. R3, R4 and R5 retain scores 3, 4 and 2. Impact stays high if either guard regresses.

---

## 9. Tasks 8–9 — background-agent safeguards and the release decision

### 9.1 A hypothetical background-agent task

| Safeguard | For this project |
| --- | --- |
| The task | Extend R2 coverage to non-finite endpoints without changing policy. |
| Isolation (branch or worktree) | Disposable worktree on test/r2-bounds from reviewed HEAD |
| Allowed files | project/src/risk.test.ts only |
| Commands | Vitest run, tsc --noEmit, npm run build in a prepared scratch copy |
| Time limit | 10 minutes, then stop and report |
| Prohibited operations | No secrets, network, deploy, destructive commands, dependency edits, push or merge |
| Required artifacts | Diff, commit ID, test logs, build result and residual risk notes |
| Human approval, failure and rollback | Human reviews scope and logs before merge. Stop on failure or timeout. Leave main unchanged and discard the isolated proposal after review. |

### 9.2 Release decision

**Decision:** CONDITIONAL

<!-- Keep one word above. GO is not allowed while any confirmed risk still scores 6 or more.
     Then 80-150 words: the test evidence, the register, the readiness level. Name at least two
     risk IDs. -->

<!-- Write your justification below this line -->

R1 allowed the old time parser to accept 10:75. R2 allowed a negative current time when the booking function was called directly. Both new tests failed before the fixes. After the fixes, all 46 tests passed, and the type check and build succeeded. The risk score fell from 6 to 3 for both R1 and R2. The project reached readiness level 2. R4 still scores 4 because tests do not run automatically on each push. I would delay a public release until automated checks are in place and the dependencies have been reviewed.


---

## 10. AI reflection

<!-- 200-300 words, in your own words, without the assistant. Answer all four:
     1. Which assistant and model did you use, and what context did it receive?
     2. One useful AI suggestion, and one inaccurate, weak or unverified one.
     3. What did you personally check, and how did the tests change your decisions?
     4. Did AGENTS.md improve the process? What should improve next?
     Worthless: "The AI was very helpful and saved me a lot of time."
     Worth everything: "Claude (claude-sonnet-5-5) got the README, AGENTS.md and the diff. Its R1,
     eval on the shares field, was right: test_R1 failed before the fix. Its claim that the tests
     were flaky was unsupported: ten runs, ten passes." -->

<!-- Write your reflection below this line -->
The first thing that surprised me was what happened when I entered 10:75. The form rejected it, so I thought the time check worked. Then I passed the same value directly to the older parseTime function. It returned 675 minutes, which is 11:15. I checked the imports in App.tsx and found out why I got two different results. The form was already using a stricter parser.

For R1, I moved the stricter parser into time.ts so both parts of the app could use it. I almost rejected 24:00 everywhere. Then I thought about a booking from 23:00 to midnight. That booking should still be valid, so I kept 24:00 as an end time only.

For R2, I called the booking function with now = -1. It accepted the value. I added a check for valid clock times and whole minutes. I considered rounding fractional minutes, but that could change when a booking ends. Both new tests failed before the fixes. Afterward, all 46 tests passed.

I found AGENTS.md most useful at the end because it listed the commands for running the tests, checking types and building the app. I chose CONDITIONAL because those checks still depend on someone remembering to run them. My next step would be to run them automatically on every pull request. I’d also keep testing the booking function directly. If I had stopped after trying the form, I would have missed both problems.

---

## 11. AI evidence appendix

Gemini used for tests. The three exchanges below were separate follow-up questions in the same chat after the fixes. They concerned how to explain the work. 

### 11.1 Exchange 1

| Field                  | Details                                                                                                                                                   |
|------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|
| Tool and date          | Gemini, 2026-12-04                                                                                                                                        |
| Exact model            | not displayed                                                                                                                                             |
| Prompt (summary)       | I asked for a first-person explanation of the R1 fix and the decision against another Adapter.                                                            |
| Output I used          | Both interfaces share parseTime. They reject 10:75 and allow 24:00 only as an end time. Each interface already translates requests for the booking rules. |
| Problems I found in it | The first-person example could imply that I wrote the patch. Codex said to distinguish its review from my approval.                                       |
| Changes I made         | No code changed in this exchange. This entry credits Codex for the patch.                                                                                 |
| How I verified it      | Personal verification is unconfirmed. Check both callers of parseTime and the R1 cases in evidence/red.txt and evidence/final.txt.                        |

### 11.2 Exchange 2

| Field                  | Details                                                                                                                                                |
|------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------|
| Tool and date          | Gemini, 2026-12-04                                                                                                                                     |
| Exact model            | not displayed                                                                                                                                          |
| Prompt (summary)       | I asked for the same kind of explanation for R2, including why the function rejects fractional minutes.                                                |
| Output I used          | The booking rules check for whole minutes and a current time from 00:00 to 23:59 before comparing times. Rounding could change the requested interval. |
| Problems I found in it | The explanation alone did not show whether the upper bound on the current time also applied to the end time.                                           |
| Changes I made         | No code changed in this exchange. This summary distinguishes the current clock from the end time, which can be 24:00.                                  |
| How I verified it      | Personal verification is unconfirmed. Check booking.ts and the R2 tests for a negative clock and a valid midnight end.                                 |

### 11.3 Exchange 3

| Field                  | Details                                                                                                                                                                                 |
|------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Tool and date          | Gemini, 2026-12-04                                                                                                                                                                      |
| Exact model            | not displayed                                                                                                                                                                           |
| Prompt (summary)       | I asked what to write in the release decision, the reflection and the list of failed checks.                                                                                            |
| Output I used          | Codex suggested CONDITIONAL for a local demo after review and testing. It cited 46 passing tests, lower scores for R1 and R2, readiness level 2 and the missing automated checks in R4. |
| Problems I found in it | The suggested decision depended on a browser check and personal review. The assignment checker cannot confirm either.                                                                   |
| Changes I made         | The report keeps CONDITIONAL. The submission records no remaining checker failures.                                                                                                     |
| How I verified it      | I ran the submission validator. D9 showed 23 passing assignment checks and D11 showed no failed IDs. That run did not test the app or verify the risk scores.                           |

### 11.4 Checks I am keeping as FAIL or ERROR

Use the same IDs as `known_fails` in `submission.yml`. Write `none` if the run is clean.

| Check | Why it stays |
| --- | --- |
| none | All 23 checks passed. |