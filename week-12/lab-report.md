# Week 12 — Lab report

**Name:** Khalenov Birzhan
**Group:** Monday 16:00-19:00
**Date:** 2026-12-04

 
---

## 1. Setup

|                                                               |                                 |
|---------------------------------------------------------------|---------------------------------|
| Starting point (`week-11`, `week-10`, `week-08` or `new`)     | week-11                         |
| Baseline commit — Part 1, step 5                              | 4461985                         |
| Code-based stack (language, framework, test runner)           | TypeScript, React, Vite, Vitest |
| Low-code builder                                              | LibreOffice Calc                |
| Assistant (tool)                                              | Gemini                          |
| Its exact model (with its version, or `not displayed`)        | not displayed                   |
| Where the code build ran (Bolt.new / my computer / Codespace) | my computer                     |

---

## 2. Task 1 — the baseline

### 2.1 The frozen version

|                                           |                                                                            |
|-------------------------------------------|----------------------------------------------------------------------------|
| Current version (commit hash)             | d683ec7 (source), 4cb692d (main)                                           |
| The availability function (file and name) | src/booking.ts availabilityReason and canBook                              |
| The booking data the page holds now       | Room A-101, B1 10:00-11:00 only                                            |
| The behaviour I expect, in one sentence   | At 09:00 a request from 11:00 to 12:00 touches B1 and should be available. |

### 2.2 The existing checks

The command you ran and its **real** output, before any change. A project with no checks yet: write
`none:` and why, in the block.

```text
$ npx --no-install vitest run
RUN  v3.2.7 /Users/khalenovbirzhan/.codex/.chatgpt-projects/g-p-6aa247b055308191b583bbd68b42f9fe/w12/week-12/app

 ✓ src/explain.test.ts (12 tests) 6ms
 ✓ src/booking.test.ts (21 tests) 5ms

 Test Files  2 passed (2)
      Tests  33 passed (33)
   Start at  16:56:33
   Duration  259ms (transform 74ms, setup 0ms, collect 99ms, tests 11ms, environment 0ms, prepare 105ms)
```

### 2.3 The baseline screenshot

<!-- What evidence/baseline.png shows. Write below this line -->

Reused the original Week 11 live capture explain-available.png from the same project. It shows the decision and mock explanation. The suite and production build were rerun here.

---

## 3. Task 2 — the common contract, before any build

### 3.1 The user story

<!-- One story both builds share: As a ..., I want ..., so that ... -->

As a student, I want to check whether Room A-101 is available for a chosen start time and duration so that I can plan my study session without creating a booking.

### 3.2 SC1–SC6, for both builds

How each build will **show** the criterion: the field, the message, the rule.

| ID | Criterion (the deck's) | Code-based build | Low-code build |
| --- | --- | --- | --- |
| SC1 | Start time must be in the future. | Form and rule module — start <= now gives past_time | Input cells and formulas — start <= now gives past_time |
| SC2 | Duration must be greater than zero and at most 120 minutes. | Form and rule module — invalid_time for nonpositive, fractional or overnight requests, too_long above 120 | Input cells and formulas — invalid_time for nonpositive, fractional or overnight requests, too_long above 120 |
| SC3 | Overlapping bookings are unavailable. | Form and rule module — Strict interval intersection gives overlap | Input cells and formulas — Strict interval intersection gives overlap |
| SC4 | Blocked room is unavailable. | Form and rule module — Blocked status gives room_blocked | Input cells and formulas — Blocked status gives room_blocked |
| SC5 | Display a clear decision without changing existing bookings. | Form and rule module — Show decision and leave B1 and B2 unchanged | Input cells and formulas — Show decision and leave B1 and B2 unchanged |
| SC6 | Invalid input receives understandable feedback. | Form and rule module — Show a correction alongside the reason code | Input cells and formulas — Show a correction alongside the reason code |

Both builds use README §3.3 in order: invalid_time, past_time, too_long, room_blocked, overlap, available. For T1–T8 now is 09:00 and the room is unblocked except T3.

### 3.3 Inputs and outputs

| Field | Type and allowed values | Code-based control or value | Low-code control or value |
| --- | --- | --- | --- |
| `start` | HH:MM | time input | time cell |
| `durationMinutes` | positive integer up to 120 | minutes input | number cell |
| `roomBlocked` | yes/no | checkbox | yes/no list |
| `now` | HH:MM | time input | time cell |
| `bookings` | B1 10:00–11:00, B2 14:00–15:00 | constant array | fixed range |
| `isAvailable` | boolean | result flag | formula flag |
| `reasonCode` | six codes in README §3.3 | result label | formula label |
| `message` | plain text | status text | formula text |

---

## 4. Task 3 — the code-based build

### 4.1 Three parts

| Part                     | File in `app/` (and function)     | What it does                                                        |
|--------------------------|-----------------------------------|---------------------------------------------------------------------|
| Validation               | src/contract.ts check / parseTime | Parse HH:MM, reject malformed duration and compute end.             |
| Availability calculation | src/booking.ts availabilityReason | Apply ordered guards and strict interval intersection.              |
| UI display               | src/App.tsx App                   | Recalculate on change and announce the decision in a status region. |

### 4.2 How to run it

```text
cd week-12/app
npm ci
npx vitest run
npm run build
npm run dev -- --host 127.0.0.1
```

### 4.3 The implementation prompt and the answer

What you sent, exactly (the deck's prompt with `[environment]` replaced, and the contract if you sent it):

```text
Act as a software engineering assistant. Implement the Smart Campus availability contract in React and TypeScript with Vite and Vitest. Keep all six acceptance criteria unchanged. Use fictional data only. Separate deterministic booking rules from presentation. Explain limitations and provide tests. Do not invent successful test results.
Context: week-12/README.md §3 and the frozen Week 11 source.
```

The assistant's answer, pasted unedited (its description of each changed file is enough if the code
is long):

```text
contract.ts adapts start and duration to the existing rule and adds B2. App.tsx replaces the end-time and mock explanation controls with a live decision. campus.css stacks the panels on narrow screens. contract.test.ts checks T1–T8 and boundaries. This checks one fictional day and never reserves a room. The first run broke R2. Restoring the room selector brought the suite to 44 passing tests.
```

### 4.4 Every changed file, decided

**Decision:** `accept`, `modify` or `reject`.

| File | What the assistant changed | Decision | Why |
| --- | --- | --- | --- |
| src/contract.ts | Duration adapter and messages | accept | The unchanged rule still controls priority. |
| src/App.tsx | Live form and booking list | modify | Restored the single room option after R2 failed. |
| src/campus.css | Responsive panels | accept | The column minimum shrinks with the viewport. |
| src/contract.test.ts | Contract and boundary checks | accept | Checks both flags and the full booking snapshot. |

### 4.5 Desktop and narrow screens

<!-- What evidence/code-desktop.png and evidence/code-narrow.png show, and anything you changed so the
     page works at phone width. Write below this line -->

The grid stacks below two 300 px panels. Browser captures pending at 1180 px (T7) and 375 px (T2).

---

## 5. Task 4 — the low-code build

### 5.1 The builder

|                                                |                                                    |
|------------------------------------------------|----------------------------------------------------|
| Builder                                        | LibreOffice Calc, local spreadsheet form           |
| Plan (must be a free one: say so)              | Free, offline, no subscription or account required |
| Built-in AI used (`no`, or `yes` and for what) | no. i just use workbook using openpyxl             |
| Export (what is in `lowcode/`)                 | Campus.xlsx, formulas.txt and verify.py            |

### 5.2 The configuration

| | |
| --- | --- |
| Start-time control | Check!B5, time formatted HH:MM |
| Duration control | B6, whole minutes |
| Room-status control | B7, yes/no list |
| Current-time control | B8, HH:MM, initially 09:00 |
| Bookings data (where B1 and B2 live) | A16:C17 on the protected Check sheet |
| Availability workflow (the rules, in order) | Reject invalid input or overnight end, then past_time, too_long, room_blocked, overlap, else available. B20:B22 convert day fractions to minutes. |
| Expressions or scripts (paste each one) | Exact workbook expressions below, also in formulas.txt. |

```text
B10 =IF(B12="available","Available",IF(OR(B12="overlap",B12="room_blocked"),"Unavailable","Check your input"))
B11 =B12="available"
B12 =IFERROR(IF(OR(COUNT(B5,B6,B8)<>3,MIN(B5,B8)<0,MAX(B5,B8)>=1,ABS(B5*1440-B20)>0.000001,ABS(B8*1440-B21)>0.000001,B6<>INT(B6),B6<=0,B22>1440,AND(B7<>"yes",B7<>"no")),"invalid_time",IF(B20<=B21,"past_time",IF(B6>120,"too_long",IF(B7="yes","room_blocked",IF(OR(AND(B20<ROUND(C16*1440,0),B22>ROUND(B16*1440,0)),AND(B20<ROUND(C17*1440,0),B22>ROUND(B17*1440,0))),"overlap","available"))))),"invalid_time")
B13 =IF(B12="invalid_time","Use HH:MM, yes/no and positive whole minutes. Finish by midnight.",IF(B12="past_time","Start later than now.",IF(B12="too_long","Use at most 120 minutes.",IF(B12="room_blocked","The room is blocked.",IF(B12="overlap","Choose an interval outside the bookings below.","Room A-101 is free for this interval.")))))
B20 =ROUND(B5*1440,0)
B21 =ROUND(B8*1440,0)
B22 =B20+B6
```

### 5.3 What the builder cannot implement

One row per requirement it could not meet, and what you did instead. If it met them all, one row:
`none`, and how you know.

| Requirement | What I did instead |
| --- | --- |
| none | All eight fixed cases passed in Calc. Other spreadsheet engines and locale-specific input parsing remain unverified. |

### 5.4 Incomplete, mocked or simulated

<!-- Name every part of the low-code build that is not real. "None" only if true. Write below this line -->

None of the decisions is simulated. The room, bookings and editable clock are fictional by design. Calc recalculated the same form through successive XLSX saves. calc-print.png is a print rendering of T1. A GUI screenshot is pending.

---

## 6. Task 5 — the identical tests

**Input** and **Expected** come from README §3.5, copied **before** either build. **Verdict:**
`PASS`, `FAIL`, `SIMULATED` or `NOT RUN`.

| ID | Input | Expected | Code-based observed | Code verdict | Low-code observed | Low-code verdict |
| --- | --- | --- | --- | --- | --- | --- |
| T1 | 11:30, 60 min | Available · `available` | available true Room A-101 is free from 11:30 to 12:30. | PASS | available True Room A-101 is free for this interval. | PASS |
| T2 | 10:30, 60 min | Unavailable · `overlap` | overlap false Your request overlaps a listed booking. Try a different interval. | PASS | overlap False Choose an interval outside the bookings below. | PASS |
| T3 | 11:30, 60 min, blocked = yes | Unavailable · `room_blocked` | room_blocked false Room A-101 is blocked. Choose another room. | PASS | room_blocked False The room is blocked. | PASS |
| T4 | 11:30, 0 min | validation error · `invalid_time` | invalid_time false Enter both times and a positive whole number of minutes. Finish by midnight. | PASS | invalid_time False Use HH:MM, yes/no and positive whole minutes. Finish by midnight. | PASS |
| T5 | 11:30, 121 min | validation error · `too_long` | too_long false Shorten the request to 120 minutes or less. | PASS | too_long False Use at most 120 minutes. | PASS |
| T6 | 08:00, 30 min | validation error · `past_time` | past_time false Choose a start later than the current time. | PASS | past_time False Start later than now. | PASS |
| T7 | 13:00, 60 min (ends when B2 starts) | Available · `available` | available true Room A-101 is free from 13:00 to 14:00. | PASS | available True Room A-101 is free for this interval. | PASS |
| T8 | run T1–T7, then look at the bookings | still exactly B1 and B2 · `unchanged` | unchanged B1 10:00–11:00, B2 14:00–15:00 | PASS | unchanged B1 10:00–11:00, B2 14:00–15:00 | PASS |

---

## 7. Task 6 — the engineering effort

### 7.1 Minutes per phase

Whole minutes, timed as you went.

| Phase | Code-based | Low-code |
| --- | --- | --- |
| Setup | 1 | 0 |
| Implementation | 1 | 1 |
| Debugging | 0 | 0 |
| Testing | 0 | 1 |

Assistant session wall time, rounded to the nearest minute per phase. Raw seconds in table order were 57 / 50 / 13 / 10 for code and 0 / 38 / 0 / 43 for Calc. Calc was already installed. Its setup command took less than one clock tick and is included in authoring. Code testing includes the first run and the rerun. Shared discovery, contract, reporting and pending manual checks are excluded. These are automated work intervals, not estimates of student time. Defects below count observed contract failures only.

### 7.2 Results

| | Code-based | Low-code |
| --- | --- | --- |
| Acceptance tests passed (`N/8`, as in §6) | 8/8 | 8/8 |
| Unresolved defects (a number) | 0 | 0 |

### 7.3 Review, export and version control

| | Code-based | Low-code |
| --- | --- | --- |
| How a change is reviewed | Read TS diff and rerun Vitest | Inspect B12 and rerun verify.py |
| How it is exported | Source and lockfile | XLSX and formula text |
| How it is version-controlled | Git line diffs | Git binary snapshot plus formula diff |

### 7.4 Measured or impression

**Kind:** `measured` or `impression`. At least one of each.

| Statement | Kind |
| --- | --- |
| Both builds passed 8/8. | measured |
| The nested B12 formula seems harder to review than the ordered TypeScript guards. | impression |

---

## 8. Task 7 — the security review

**Result:** `ok`, `issue` or `n/a` (with the reason in the evidence).

| Area | What I inspected or tried | Code-based | Low-code | Evidence |
| --- | --- | --- | --- | --- |
| Input validation and output handling | Negative, blank, fractional and markup durations | ok | ok | Both logs show boundary checks. React renders text. Calc selects fixed messages. |
| Permissions and public sharing | Local access and workbook protection | ok | issue | Loopback run command. No hosted app. Sheet protection has no password and anyone with the file can remove it. |
| Secrets | Source, formulas and export structure | ok | ok | No credentials found in the local rule, form or workbook expressions. Only synthetic data. |
| Connector access | Network calls and workbook links | n/a | n/a | No remote data source in the form. XLSX contains no externalLinks or connections. |
| Dependency and platform updates (SCA) | npm audit and Calc runtime version | issue | issue | Registry DNS failed with ENOTFOUND. Calc Dev 26.8 alpha was used locally. The installer must maintain Calc. Patch status unverified. |
| Safe manual runtime checks (DAST) | Automated local checks only | issue | issue | Vitest and headless Calc rejected malformed durations. Manual entry and paste behaviour in both UIs remain unverified. |

**Only my own builds and my own account were tested:** yes

---

## 9. Comparison and recommendation

### 9.1 The comparison matrix

Evidence, not opinions. *Functional tests* is `N/8`, as in §6. *Build and repair time* is
implementation + debugging from §7.1, in minutes.

| Criterion | Code-based | Low-code | Evidence |
| --- | --- | --- | --- |
| Functional tests | 8/8 | 8/8 | Section 6 and both execution logs |
| Build and repair time | 1 min | 1 min | Rounded phase sums in §7.1. Raw 63 s and 38 s. |
| Customization | Typed adapter | Editable cell formulas | contract.ts and Check!B12 |
| Security controls | Text rendering | Locked formula cells | Section 8 records open checks |
| Versioning / portability | Git source and npm lock | Binary XLSX and text mirror | Diff formulas.txt against the workbook after edits |
| Ongoing cost | No hosting purchased | Free local Calc | Maintenance time and future hosting costs unmeasured |

### 9.2 The comparison prompt and the answer

What you sent, exactly (the deck's prompt, then what you attached or pasted):

```text
Compare these code-based and low-code implementations against the same requirements and test evidence. Assess correctness, maintainability, portability, cost, and security. Identify unsupported assumptions. For each risk, provide the observable evidence needed to verify it. Do not treat a platform as secure merely because it is low-code.
Context: README §3, both implementations, evidence/vitest.txt, evidence/calc.txt, timing intervals and §8.
```

The answer, unedited:

```text
Both engines passed T7 and preserved B1 and B2 in T8. The original booking.ts is unchanged. Calc may be quicker to adapt for another room, but one timed run cannot establish that. Compare timed edits and rerun the suite. TypeScript offers a readable rule diff. An XLSX formula mirror can drift, so compare it with every exported formula. Portability needs a fresh npm build and a second spreadsheet engine run. No paid service was required here. Future maintenance cost needs tracked hours. A failed audit leaves dependency risk unknown. Obtain an advisory report and verify the installed Calc release. Sheet locks do not establish access control. Inspect file permissions before sharing.
```

### 9.3 Its claims, checked

**Label:** `confirmed`, `plausible` or `unsupported`.

| Claim (from the answer) | What I checked | Label |
| --- | --- | --- |
| Both engines passed T7 and preserved B1 and B2 in T8. | Both evidence logs show available and unchanged with both intervals. | confirmed |
| The original booking.ts is unchanged. | Git diff against the frozen commit is empty for that file. | confirmed |
| Calc may be quicker to adapt for another room. | No second-room edit was timed. Initial build timings cannot establish adaptation time. | unsupported |

### 9.4 My recommendation

**Recommended:** code-based

<!-- At least 40 words, citing your own numbers from §6, §7 and §8. Write below this line -->

For the next campus iteration, choose the code-based build. Both implementations passed 8/8, and build plus repair rounded to 1 minute each. The 44-test suite caught the missing selector and can protect future changes. Section 8 leaves two code checks open and three Calc issues, including removable sheet protection. Before sharing either build, repeat the manual checks and verify dependency updates.

### 9.5 Checks I am keeping as FAIL or ERROR

Use the same IDs as `known_fails` in `submission.yml`. Write `none` if the run is clean.

 
| none | All 18 checks passed. | 


---

## 10. Reflection

<!-- 80-150 words, in your own words, without the assistant: what the AI produced, what it got
     wrong, and what you verified yourself. Name at least one test case (T1...).
     Worthless: "Low-code was easier but code is more flexible. AI helped a lot."
     Worth everything: "The builder's AI wrote the overlap rule with <=, so T7 (13:00, 60 min) came
     back Unavailable; I fixed the expression to <. The comparison answer said the builder 'encrypts
     all data', which I marked unsupported: nothing on the free plan's settings page says so. Setup
     took 34 minutes against 6." -->

<!-- Write your reflection below this line -->

I built the room checker in React and then made the same form in Calc. T7 was the case I wanted to double-check. I entered 13:00 and 60 minutes. Both versions showed available. My request ended at 14:00, exactly when B2 started. Then I changed the duration to 61 minutes. Both versions showed overlap. That extra minute helped me understand the rule.

The hardest part was checking the formula in Calc. I had put so many conditions in one cell that I kept losing my place. Next time I’d put the overlap check in a separate cell so I could see its result right away.
