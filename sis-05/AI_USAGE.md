# AI Usage Disclosure — SIS #05

| Tool | Exact model / plan | Used for | Which files it touched |
| --- | --- | --- | --- |
| OpenAI Codex | not displayed | Preliminary read-only inspection of 6b17caa | None during inspection |
| OpenAI Codex | not displayed | Instructions, tests, implementation, local checks and commits | project/AGENTS.md, README.md, src/{risk.test,time,booking,contract,roomAvailability}.ts, evidence/ |
| OpenAI Codex | not displayed | Proposed scores, design and release decisions, report and declaration | report.md except §10, AI_USAGE.md, submission.yml, .gitignore, PR-description.md |

Read-only enforcement: no. The preliminary inspection used read commands only and the working tree stayed clean. The same session retained write access. Codex composed the preliminary prompt. A separate student-led review using only pasted source is still required.

Personal verification of findings and review of diffs before acceptance: pending. The commits are proposals created by Codex under the local Git identity. No student approval is implied.

AGENTS.md was read explicitly from disk. Automatic loading was not established.

Personal judgement and reflection: pending. Section 11 records stages of one request. Replace or supplement with actual student exchanges.

Terminal outputs: real runs. Section 8 includes verbatim excerpts and evidence/ contains full logs.
Data: fictional room only. Course identity fields appear in the required submission documents.
Anything accepted without understanding: student to complete.

Signed: Khalenov Birzhan
Date: 04-12-2026
