# Week 13 — Lab report

**Name:** Khalenov Birzhan
**Group:** Monday 16:00–19:00
**Date:** 8 December 2026

Fill in every section. **Do not delete, rename or renumber the headings.** The checker and the
grader find your answers by them. You can add rows to any table, but never remove its header.
Write GitHub's real issue and pull request numbers (`#4`, not "Issue 1") wherever a number is asked.

---

## 1. Setup

|                                                        |                                       |
|--------------------------------------------------------|---------------------------------------|
| Starting point (`week-12`, `week-11` or `new`)         | week-12                               |
| Baseline commit — Part 1, step 5                       | 11ad924                               |
| Stack (language, framework, test runner)               | TypeScript, React, Vite, Vitest 3.2.7 |
| Test command                                           | npx vitest run                        |
| My GitHub username                                     | birjan777                             |
| My reviewer's GitHub username (reviews my PR)          | ainiddin                              |
| The classmate whose PR I review (GitHub username)      | ainiddin                              |
| AI chat for Parts 7–8 (tool)                           | Gemini                                |
| Its exact model (with its version, or `not displayed`) | not displayed                         |

---

## 2. Task 1 — the repository baseline

### 2.1 README and .gitignore

|                                  |                                       |
|----------------------------------|---------------------------------------|
| Setup command in `app/README.md` | npm ci                                |
| Test command in `app/README.md`  | npx vitest run                        |
| What `app/.gitignore` excludes   | .env, node_modules/, dist/, coverage/ |

The output of `git check-ignore -v week-13/app/.env week-13/app/<your generated folder>`, from the
repository root:

```text
week-13/app/.gitignore:1:.env	week-13/app/.env
week-13/app/.gitignore:2:node_modules/	week-13/app/node_modules/
```

### 2.2 The baseline tests

The test command and its **real** output on the baseline, before any change:

```text
npx --no-install vitest run

 RUN  v3.2.7 /Users/khalenovbirzhan/Practice13/week-13/app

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
 ✓ src/explain.test.ts (12 tests) 8ms
 ✓ src/booking.test.ts (21 tests) 6ms

 Test Files  3 passed (3)
      Tests  44 passed (44)
   Start at  15:51:42
   Duration  289ms (transform 95ms, setup 0ms, collect 141ms, tests 17ms, environment 0ms, prepare 122ms)
```

---

## 3. Task 2 — the issues

### 3.1 Two issues

| | Issue #1 — the message | Issue #2 — the regression test |
| --- | --- | --- |
| GitHub number | #17 | #18 |
| Title | Improve feedback for invalid duration > 120 | Add a regression test for 121 minutes |
| Current behaviour | The message names the limit but omits the entered duration. | The existing C3-equivalent test only checks the code and that some text exists. |
| Expected behaviour | Show the entered duration, maximum and next step. Keep too_long. | Fail if C3 loses its reason code, entered duration, limit or corrective instruction. |
| Acceptance criteria | AC2 duration is > 0 and <= 120 minutes. AC6 invalid inputs show understandable feedback. | C3 returns too_long and explains 121 and 120. C2 remains available. |
| Owner (assignee) | birjan777 | birjan777 |
| Labels | enhancement | enhancement |
| Status (board column or open / closed) | Open | Open |
| Linked to | #18 (referenced from the test issue) | Related to #17 |

### 3.2 The board

<!-- What evidence/issues.png shows: the board or the list, and where each issue is. Write below this line -->

The screenshot in evidence/issues.jpg shows the two open issues in the repository issue list.

---

## 4. Task 3 — the branch and the change

### 4.1 The branch

| | |
| --- | --- |
| Branch name | fix/duration-feedback |
| Created from | week-13 at 11ad924 |

### 4.2 Its commits

One row per commit on the branch. The message is the one you wrote, copied.

| Commit (short hash) | Message | Issue |
| --- | --- | --- |
| 7b07801 | Show the entered duration and the 120-minute limit (#17) | #17 |
| 51b0d3b | Pin the C3 reason code and corrective message (#18) | #18 |

### 4.3 The changed files

| File in `app/` | What changed | Issue |
| --- | --- | --- |
| src/contract.ts | Include the parsed duration in the corrective message. | #17 |
| src/contract.test.ts | Assert the reason code, entered value and corrective instruction. | #18 |

### 4.4 The message, before and after

| | Message for 11:30, 121 min |
| --- | --- |
| Before (baseline) | Shorten the request to 120 minutes or less. |
| After (branch) | You entered 121 minutes. Choose 120 minutes or less. |

---

## 5. Task 4 — the tests

### 5.1 C1–C7, before and after

**Input** and **Expected** come from README §3.4. **Observed:** the reason code, then the message.
**Verdict** (for the branch): `PASS`, `FAIL` or `NOT RUN`.

| ID | Input | Expected | Before: observed | After: observed | Verdict |
| --- | --- | --- | --- | --- | --- |
| C1 | 11:30, 0 | invalid_time | invalid_time — Enter both times and a positive whole number of minutes. Finish by midnight. | invalid_time — Enter both times and a positive whole number of minutes. Finish by midnight. | PASS |
| C2 | 11:30, 120 | available | available — Room A-101 is free from 11:30 to 13:30. | available — Room A-101 is free from 11:30 to 13:30. | PASS |
| C3 | 11:30, 121 | too_long | too_long — Shorten the request to 120 minutes or less. | too_long — You entered 121 minutes. Choose 120 minutes or less. | PASS |
| C4 | 10:30, 60 | overlap | overlap — Your request overlaps a listed booking. Try a different interval. | overlap — Your request overlaps a listed booking. Try a different interval. | PASS |
| C5 | 11:30, 60, blocked | room_blocked | room_blocked — Room A-101 is blocked. Choose another room. | room_blocked — Room A-101 is blocked. Choose another room. | PASS |
| C6 | 13:00, 60 | available | available — Room A-101 is free from 13:00 to 14:00. | available — Room A-101 is free from 13:00 to 14:00. | PASS |
| C7 | Bookings after C1–C6 | unchanged | unchanged — [{"id":"B1","start":600,"end":660},{"id":"B2","start":840,"end":900}] | unchanged — [{"id":"B1","start":600,"end":660},{"id":"B2","start":840,"end":900}] | PASS |

### 5.2 The suite on the branch

The regression test (file and test name):

<!-- e.g. src/request.test.ts, "C3: 121 minutes is too_long and says the limit". Write below this line -->

src/contract.test.ts — C3: 121 minutes is too_long and gives the limit and next step.

The test command and its **real** output on the branch:

```text
npx --no-install vitest run

 RUN  v3.2.7 /Users/khalenovbirzhan/Practice13/week-13/app

stdout | src/contract.test.ts > T1–T8 in order
T1 available true Room A-101 is free from 11:30 to 12:30.
T2 overlap false Your request overlaps a listed booking. Try a different interval.
T3 room_blocked false Room A-101 is blocked. Choose another room.
T4 invalid_time false Enter both times and a positive whole number of minutes. Finish by midnight.
T5 too_long false You entered 121 minutes. Choose 120 minutes or less.
T6 past_time false Choose a start later than the current time.
T7 available true Room A-101 is free from 13:00 to 14:00.
T8 unchanged [{"id":"B1","start":600,"end":660},{"id":"B2","start":840,"end":900}]

 ✓ src/contract.test.ts (12 tests) 3ms
 ✓ src/explain.test.ts (12 tests) 6ms
 ✓ src/booking.test.ts (21 tests) 6ms

 Test Files  3 passed (3)
      Tests  45 passed (45)
   Start at  15:52:36
   Duration  223ms (transform 93ms, setup 0ms, collect 138ms, tests 15ms, environment 0ms, prepare 110ms)
```

### 5.3 Before and after

<!-- What evidence/before.png and evidence/after.png show. Write below this line -->

evidence/before.jpg and evidence/after.jpg show Room A-101 at 11:30 for 121 minutes, with the clock at 09:00. Only the corrected message includes the entered value; both pages display too_long.

---

## 6. Task 5 — the pull request

|                  |                                                        |
|------------------|--------------------------------------------------------|
| Pull request URL | https://github.com/birjan777/se-practice/pull/19       |
| Base ← compare   | week-13 ← fix/duration-feedback                        |
| Title            | Explain the 120-minute limit for long booking requests |
| Issues linked    | #17 and #18                               |

The description as it stands on GitHub, pasted:

```text
Local PR draft
## Problem
The old message omitted the entered duration. Related to #17 and #18.
## Changed files
src/contract.ts updates the displayed message. src/contract.test.ts pins C3.
## Test evidence
Baseline 44/44. Feature 45/45. C1–C7 passed. The new test failed on the baseline.
## Risks
The assertion depends on English wording. The diff leaves the booking rules untouched.
```

---

## 7. Task 6 — the human code review

### 7.1 The review I received

| Field | Value |
| --- | --- |
| Reviewer (GitHub username) | ainiddin |
| Pull request URL | https://github.com/birjan777/se-practice/pull/19 |

| # | The reviewer's comment | My answer | Changed |
| --- | --- | --- | --- |
| 1 | | | |
| 2 | | | |

**Decision:** Pending human review.

<!-- The reviewer's justification, as written on the PR. Write below this line -->

### 7.2 The review I gave

| Field | Value |
| --- | --- |
| The pull request I reviewed (URL) | |

| # | My comment | The author's answer | Changed |
| --- | --- | --- | --- |
| 1 | | | |
| 2 | | | |

**Decision:** Pending human review.

<!-- My justification, as I wrote it on the PR. Write below this line -->

---

## 8. Task 7 — the simulated AI-agent review

### 8.1 The prompt and the answer

What you sent, exactly (and what you attached: the diff):

```text
Review this pull request diff in read-only mode: do not rewrite or modify any file. Review it three times, as three reviewers: a security reviewer (permissions, secrets, input risks), a performance reviewer (unnecessary work, regressions) and a test reviewer (missing cases, weak assertions). For each finding give the file and line, a severity (high, medium or low) and the evidence.
Attached: evidence/fix.diff
```

The answer, unedited:

```text
security · low · src/contract.ts:29 — The message interpolates the numeric duration. The changed line adds no HTML sink, credential, or permission.
performance · low · src/contract.ts:29 — The template formats the duration when the message map is constructed, even for an available request. The change adds one short string operation per check.
tests · low · src/contract.test.ts:34 — The new case covers 121. A constant “121 minutes” would satisfy it even for an implementation that misreports 122.
```

### 8.2 The findings, classified

**Reviewer:** `security`, `performance` or `tests`. **Severity:** `high`, `medium` or `low`.
**Classification:** `confirmed`, `unverified` or `unsupported`, after your own check.

| Reviewer    | Finding                                                                                                                                                     | File and line           | Severity | Classification | What I checked                                                                                                                                                                                                                       |
|-------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------|----------|----------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| security    | The message interpolates the numeric duration. The changed line adds no HTML sink, credential, or permission.                                               | src/contract.ts:29      | low      | confirmed      | tested <b>121</b> and 122. The first input returned invalid_time. The second showed “You entered 122 minutes.” also checked that React displays the message as text.                                                                 |
| performance | The template formats the duration when the message map is constructed, even for an available request. The change adds one short string operation per check. | src/contract.ts:29      | low      | confirmed      | added a temporary console log inside the message template. With a valid 60-minute request, the log printed formatting 60 and the app returned available. This showed that the app builds the error message even for a valid request. |
| tests       | The new case covers 121. A constant “121 minutes” would satisfy it even for an implementation that misreports 122.                                          | src/contract.test.ts:34 | low      | confirmed      | in a temporary copy, replaced the entered duration in the message with a fixed 121. All 45 tests still passed. When entered 122, the message incorrectly showed 121.                                                                 |

**Technical evidence collected by Codex on the fix branch (51b0d3b).**  

- Security. Input `<b>121</b>` returned `invalid_time` and the existing validation message. Input `122` returned `too_long` and displayed 122. The conversion is in `src/contract.ts` line 20. The UI displays the result in a React text node in `src/App.tsx` line 28.
- Performance. In a disposable copy, a console probe inside the duration interpolation printed `formatting 60` for a valid 60-minute request. The result was `available`. This verifies when the string is constructed. No timing benchmark was performed.
- Tests. In the same disposable copy, replacing the interpolated number with a literal 121 still gave 45/45 passing tests. A separate 122-minute request then displayed “You entered 121 minutes.” The original feature branch displayed 122 correctly.

---

## 9. Tasks 8–9 — the background-agent task, the merge, the evidence

### 9.1 The agent-task prompt and the answer

What you sent, exactly (the deck's prompt, then the file list and test command you gave it):

```text
Draft a bounded background-agent task for a 121-minute validation test. Use an isolated feature branch and fictional test data only. Allow only repository inspection, focused edits and local tests. Return a diff, test output and a reviewable PR description. Require human approval before merge; do not deploy.
Files: week-13/app/src/contract.test.ts, week-13/app/src/contract.ts, week-13/app/src/booking.ts. Test command from week-13/app: npx vitest run.
```

The answer, unedited:

```text
Use a disposable worktree based on the message fix. Add one C3 assertion group in the contract test using Room A-101 at 11:30, 121 minutes, current time 09:00 and an unblocked room. Assert too_long, 121 minutes and the corrective instruction. Run the focused test and full suite locally. Stop after 15 minutes and return the branch, diff, logs and a PR description. The classmate reviews before the author merges.
```

### 9.2 My background-agent task

| | |
| --- | --- |
| Goal (the issue) | Cover the 121-minute validation feedback in regression-test issue #18. |
| Allowed files | Edit week-13/app/src/contract.test.ts only. Read app/src/contract.ts and app/src/booking.ts. |
| Allowed commands | git status, git diff, git log, local file reads, npx --no-install vitest run src/contract.test.ts, npx --no-install vitest run. |
| Runtime limit | 15 minutes |
| Sandbox | Disposable local worktree on an isolated test branch with locked dependencies already installed. Fictional B1 and B2 only. |
| Forbidden | Secrets, production access, network access, deployment, dependency changes and direct merge into main or week-13. |
| Must return | Feature branch, focused diff, test logs and a reviewable pull request description. |
| Human approval | A classmate approves the PR before the author merges. |
| Rollback | Close the unmerged PR and discard its isolated worktree. After merge use a reviewed revert. |

### 9.3 The merge gate

**Met:** `yes` or `no`.

| Gate (deck slide 29) | Met | Evidence |
| --- | --- | --- |
| Issue is clear and linked to the PR | yes | PR #19 links issues #17 and #18. |
| Diff is focused; no secrets or unrelated changes | yes | The diff contains only the duration message and its test. All inputs are fictional. |
| Required tests pass and evidence is visible | yes | Section 5 records C1–C7 and full Vitest output. |
| Reviewer questions are answered | no | No classmate review has been received. |
| Human reviewer approves before merge | no | No approval has been recorded. |

**Decision:** NO MERGE

| | |
| --- | --- |
| Merge commit (if merged) | |
| Blocker and next step (if NO MERGE) | Obtain a classmate review on PR #19 and answer the comments before merge. |

`git log --oneline --graph -n 12` on `week-13`, after the decision:

```text
* e855a34 Record the application diff for review
* 11ad924 week-13: baseline with README and .gitignore
*   4cb692d Merge pull request #2 from birjan777/week-02
|\  
| * 431a33d Update test_analyze_marks.py, when i done practice 2, in teams i havent test code then i create myself, now i update right test, both tests work same
| *   691ff27 Merge branch 'main' into week-02
| |\  
| |/  
|/|   
* |   4497ac8 Merge pull request #1 from birjan777/week-01
|\ \  
| * | 9dfebc6 week-01: comparison and reflection
| * | 00cd6fe week-01:Rocket prompt log,screenshots and test results
| * | 4c8fdd1 week-01: manual solution for marks statistics
|/ /  
| * 1a3653d week-02: test results, scoring and conclusion
| * 3b5c20a week-02: prompts C and D, outputs captured
| * 9573d00 week-02: prompts A and B, outputs captured
```

### 9.4 The evidence trace

|                    |                                                  |
|--------------------|--------------------------------------------------|
| Issue IDs          | #17, #18                                         |
| Branch             | fix/duration-feedback                            |
| Commit IDs         | 7b07801, 51b0d3b                                 |
| Pull request       | https://github.com/birjan777/se-practice/pull/19 |
| Reviewer           | ainiddin                                         |
| Test result        | C1–C7 PASS. Feature suite 45/45.                 |
| Final merge status | NO MERGE                                         |

### 9.5 Checks I am keeping as FAIL or ERROR

Use the same IDs as `known_fails` in `submission.yml`. Write `none` if the run is clean.

| Check | Why it stays |
| --- | --- |
| A1 | The C3 test is on the fix branch, pending approval on PR #19. |
| E3 | There is no peer review conversation to capture yet. |
| L7 | PR #19 has no peer comments or review decision yet. |
| L8 | The classmate’s PR URL and reciprocal review are pending. |
| L13 | The student reflection is pending. |


---

## 10. Reflection

<!-- 80-150 words, in your own words, without the assistant: what the collaboration prevented or
     improved. Name at least one issue (#4), case (C3) or review comment.
     Worthless: "Code review is important and teamwork helps. AI was useful."
     Worth everything: "My reviewer asked whether C2 still passed, and it did not: my new check used
     >= 120, so 120 minutes became too_long. Without the review that would have reached week-13.
     The AI's security reviewer said the message 'leaks the duration', which I marked unsupported:
     it is the student's own input. Issue #5's test now pins both the code and the limit." -->

<!-- Write your reflection below this line -->



<!-- Prior AI-generated example, retained for reference only.
Issue #17 changed one sentence, but case C3 showed me why the wording matters. When a student enters 121 minutes, the message now shows what they entered and tells them to choose 120 minutes or less. During the AI review, Codex tried a small experiment. It replaced the number in the message with a fixed 121. All 45 tests passed, but a student who entered 122 still saw 121. I would add a test for 122 before making more changes. I kept PR #19 open so a classmate could check that the message matches the input before the team merges it.
-->
