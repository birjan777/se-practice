# AI Usage Disclosure — SIS #06

Required by the course academic policy (Generative AI use level **D — AI-integrated**).
This record distinguishes actions documented in the project from the student's personal attestations.

| Tool | Exact model / plan | Used for | Which files it touched |
| --- | --- | --- | --- |
| Codex | not displayed | Code-based implementation (Task 2), validation, decisions, rendering, CLI and tests | code/index.html, code/validation.js, code/decision.js, code/output.js, code/check.cjs, code/README.md, tests/cases.json, tests/run.cjs, tests/handlers.cjs |
| Codex, separate review conversation | not displayed | Read-only code review (Task 5). Received the implementation summary and returned five candidate findings. | None. The prompt and full reply are in report.md §6.1. |
| Codex | not displayed | Generated workbook formulas and fictional inputs, ran the shared cases using LibreOffice Calc, recorded results and captured the workbook in Excel. | lowcode/EquipmentDesk.xlsx, evidence/lowcode-excel.jpg, report.md |
| Codex | not displayed | Prepared and corrected the report and declaration, investigated findings and packaged the student's screenshot of the browser form. | report.md, submission.yml, AI_USAGE.md, evidence/code-request.png |

**The low-code platform's built-in AI:** Not used. Codex prepared the input cells and decision formulas externally. LibreOffice Calc evaluated the formulas. Excel displayed the exported workbook for the screenshot.

**The code review ran in a mode where the assistant could not modify files, and `git status`
showed no change afterwards:** No, if interpreted as a technical permission restriction. The review used a pasted snapshot and an explicit no-tools, no-edits instruction. The reviewer used no tools and made no changes. The subsequent code-directory status was clean. The two fixes were applied separately after investigation.

**Every finding in report.md §6.2 was labelled after I opened the file or ran the case myself:** No student attestation yet. Codex investigated the five candidates using the files and probes listed in §6.2. The student's browser screenshot independently documents the T1 result.

**The eight test cases in report.md §5 were written before I built either version:** Yes for the documented project sequence. Codex recorded ten cases at commit 3ddd5e3. The JavaScript and workbook versions followed at 68b2fae and 660d4f9.

**No simulated or mocked result is counted as PASS:** Yes. The ten reported decisions came from the real decision function and Calc formulas. The separate handler regression uses a form double. Its output is excluded from the ten-case pass counts.

**I tested only my own application, on my own machine or my own free account:** Yes for the recorded runs. All checks targeted this project's local files and fictional inputs.

**The acceptance criteria, the labels, the verdicts, the threat model, the selection, the decision
and the reflection are my own judgement, written by me:** No for the current draft. Codex drafted the criteria, finding labels, verdict table, threat model, selection and release decision. The student supplied the browser screenshot. The student's independent judgement on these sections and the personal reflection remain outstanding.

**Every output in report.md was pasted from a real run, unedited:** Yes for the quoted review reply, diff contents, retest lines and observed decision strings. The comparison and findings tables also include clearly described interpretations of those results.

**No real credentials, payment details, student records or personal data are anywhere in `sis-06/`:** The application, fixtures and workbook contain only fictional requests. The submission documents include the student identification required by the handout, including the student ID and GitHub username in submission.yml. No real equipment borrowers, payments or credentials are included.

**Anything I accepted from the AI without fully understanding it:**
Student response pending. Only the student can say which implementation details, if any, need clarification.

Signed: Pending personal sign-off by Khalenov Birzhan.
Date: Disclosure updated 8 December 2026. Signature date pending.
