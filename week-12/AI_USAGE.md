# AI Usage Disclosure — Week 12

| Tool | Exact model / plan | Used for | Which files it touched |
| --- | --- | --- | --- |
| OpenAI Codex | not displayed | Interpreted README, froze baseline and contract, implemented React form, ran checks and repaired R2 | app/src/App.tsx, campus.css, contract.ts, contract.test.ts |
| OpenAI Codex | not displayed | Configured spreadsheet form and formulas via openpyxl and ran LibreOffice Calc. No built-in builder AI. | lowcode/Campus.xlsx, formulas.txt, verify.py |
| OpenAI Codex | not displayed | Applied both deck prompts in the same session, compared results, checked claims and drafted the recommendation, report, disclosure, PR text, local capture and submission helpers | evidence/, lab-report.md §§1–9, AI_USAGE.md, submission.yml, PR-description.md and local helper scripts |

The baseline files and earlier screenshot came from Week 11. The responses in §§4.3 and 9.2 were written directly into the report by the same assistant. There was no independent AI reviewer. The proposed file decisions, claim labels and security findings need the student's own review.

**Every file the assistant changed in Task 3 was reviewed by me before I accepted it (§4.4):** no, pending personal review.

**The contract and T1–T8's expected results were committed before either build:** yes.

**No booking rule was changed to make one build pass:** yes.

**No simulated, mocked or hand-typed result is counted as a PASS in §6:** yes.

**I tested only my own builds and my own account in §8:** Automated checks were limited to the student's local builds. Personal testing pending.

**I labelled every claim in §9.3 after checking it myself:** no, pending personal review.

**I used another assistant as well:** no other assistant was used in this session.

**Every terminal output in lab-report.md was pasted from a real run, unedited:** yes.

**Anything I accepted from the AI without fully understanding it:** Student to complete after review.

Signed: pending
Date: pending
