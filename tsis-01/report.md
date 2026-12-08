# TSIS #01 — Report: Vibe-Coded Personal Website

**Name:**
**Group:**
**Date:**

Fill in every section. **Do not delete, rename or renumber the headings.** The checker and the
grader find your answers by them. You can add rows to any table, but never remove its header.

---

## 1. Setup

| | |
| --- | --- |
| Vibe-coding platform and plan | Codex desktop, existing access. No additional purchase. |
| Assistant (tool) | Codex |
| Exact model | not displayed |
| Stack | Static semantic HTML, CSS and small JavaScript enhancements. |
| Languages of the site | Kazakh (kk), Russian (ru), English (en) |
| Hosting | Free InfinityFree account and HTTPS subdomain required for launch. |

## 2. Task 1 — requirements baseline and Agile plan

### 2.1 Baseline

| | |
| --- | --- |
| Target audience | A course examiner and a visitor interested in student software projects. |
| User goals | Understand the author’s studies, inspect project decisions and find a public contact. |
| Scope | A trilingual portfolio of two coursework projects, education, learning goals and privacy. |
| Constraints | Static files on free hosting. Use fictional project examples and approved personal facts. |
| Risks | Translation drift, invalid fragment links, mobile overflow and hosting delays. |
| Exclusions | No accounts, analytics, uploaded documents or collection of contact details. |

### 2.2 Requirements

| ID | Functional requirement |
| --- | --- |
| FR-01 | Identify the author and current field of study. |
| FR-02 | Navigate directly to the two projects. |
| FR-03 | Explain a decision rule and verification example for each project. |
| FR-04 | Read the learning portfolio and future goals. |
| FR-05 | Switch language without losing the current section. |
| FR-06 | Show the same sections in Kazakh, Russian and English. |
| FR-07 | Open the public professional contact. |
| FR-08 | Explain which data the page stores and which service receives a contact click. |

| ID | Quality | Non-functional requirement (measurable) |
| --- | --- | --- |
| NFR-01 | responsiveness | At 360 CSS pixels the page has zero horizontal overflow. |
| NFR-02 | usability | All four main sections can be reached from named navigation links. |
| NFR-03 | accessibility | Every interactive element has a visible focus style and an accessible name. |
| NFR-04 | privacy and security | No submitted personal fields, analytics scripts, credentials or embedded third-party trackers. |
| NFR-05 | performance | Initial local HTML and CSS total less than 100 KB per language. |
| NFR-06 | maintainability | All language pages are reproduced by one template and one set of translation data. |

### 2.3 User stories and acceptance criteria

| ID | As a … I want … so that … |
| --- | --- |
| US-01 | As a visitor I want to identify the author so I understand whose work I see. |
| US-02 | As a reviewer I want two actual project examples so I can compare their rules. |
| US-03 | As a student I want to read the learning section so I understand the author’s goals. |
| US-04 | As a multilingual visitor I want to switch languages at a project so I can keep reading. |
| US-05 | As a keyboard user I want direct navigation so I can reach the content. |
| US-06 | As a visitor I want a public contact and privacy note so I can decide whether to follow the link. |

| ID | Story | Given | When | Then |
| --- | --- | --- | --- | --- |
| AC-01 | US-01 | the landing page | I read the introduction | I see the author and KBTU program |
| AC-02 | US-02 | the work section | I read the case notes | I find two named projects with examples |
| AC-03 | US-03 | the learning section | I read the study notes | I find subjects and a future goal |
| AC-04 | US-04 | a project anchor | I choose another language | the target keeps the same section |
| AC-05 | US-05 | keyboard navigation | I follow a section link | its target exists and I can see keyboard focus |
| AC-06 | US-06 | the contact section | I inspect the contact link | I see a GitHub destination and a privacy note |

### 2.4 Backlog

| Item | Stories / requirements | Priority | Iteration | Status |
| --- | --- | --- | --- | --- |
| Define evidence and approve content | US-01 to US-06 | Must | 1 | Baseline |
| Prototype navigation and project notes | FR-01 to FR-06 | Must | 1 | Planned |
| Verify translations, accessibility and privacy | NFR-01 to NFR-06 | Must | 2 | Planned |
| Launch and verify live pages | FR-07, FR-08 | Must | 2 | Planned |

### 2.5 Checkpoints

The commit you pushed for each checkpoint, and what changed since the previous one. *Questions asked*
is optional: a question you asked me, and the answer, if any.

| Checkpoint | Date | Commit | Questions asked | What changed |
| --- | --- | --- | --- | --- |
| CP1 Requirements | | | | |
| CP2 Design | | | | |
| CP3 Prototype | | | | |
| CP4 Quality | | | | |
| CP5 Launch | | | | |

---

## 3. Task 2 — content, privacy and ethics

### 3.1 Content inventory

| Item | kk | ru | en | Source and owner | Licence or permission |
| --- | --- | --- | --- | --- | --- |
| Profile and education | planned | planned | planned | Author’s selected biography | Author approval before publication |
| Coursework case descriptions | planned | planned | planned | Student’s Smart Campus and Equipment Desk assignments | Original paraphrases |
| Learning portfolio | planned | planned | planned | Student-selected subjects and study goals | Original descriptions |
| Contact | planned | planned | planned | Student-selected public account | Direct link only |
| Visual design | planned | planned | planned | Original layout and CSS geometry | Original artwork, no third-party photo |

### 3.2 Personal details

| Detail | Decision | Why |
| --- | --- | --- |
| Public display name | public | Use the approved spelling. |
| Current program | public | Gives context to the projects. |
| Contact account | public | Only the selected professional link. |
| School or hobbies without public consent | omitted | Publish only information the author chooses. |
| Private identifiers and records | private | Exclude from all site assets and links. |

### 3.3 Privacy and ethical risks

| Risk | What could go wrong on my site | What I did about it |
| --- | --- | --- |
| Oversharing | An ID might appear in a screenshot. | Use project descriptions and original artwork. |
| Copyright | Borrowed illustrations might lack a licence. | Create original visuals in CSS. |
| False claims | A learning goal could look like a professional credential. | Label coursework and future goals explicitly. |
| Bias in generated text | A translation could exaggerate experience. | Compare claims sentence by sentence across locales. |
| Account security | Credentials could enter source history. | Keep hosting authentication outside project files. |

### 3.4 Contact method

Use a direct link to the author’s approved public profile. The site has no contact form or address field. Visitors decide whether to leave the portfolio for GitHub.

## 4. Task 3 — software design and UML

### 4.1 Sitemap and wireframes

Landing → About (#about), Projects (#projects), Learning (#learning), Contact (#contact). Each translated page exposes the same anchors.

| Wireframe | File in `design/` |
| --- | --- |
| Desktop | wireframe-desktop.svg |
| Mobile | wireframe-mobile.svg |

### 4.2 Diagrams

| Diagram | Kind | File in `design/` |
| --- | --- | --- |
| Behaviour | sequence | language-sequence.mmd |
| Structure | component | portfolio-components.puml |

### 4.3 Architecture

| | |
| --- | --- |
| Page or component structure | Profile, project examples, learning notes and contact are static sections of each localized page. |
| Navigation | Semantic fragment links keep all sections directly addressable. |
| Language switching | Static locale pages share anchor IDs. A small script carries the selected section into translated links. |
| Storage | Only static files. No database, user accounts or tracking storage. |

### 4.4 Design decisions

| # | Decision | Alternative considered | Trade-off |
| --- | --- | --- | --- |
| 1 | Build separate localized HTML files | Render all content with JavaScript | Initial content is readable offline or with scripts disabled. A build step keeps pages consistent. |
| 2 | Link to a public profile | Process contact messages on the host | Avoid handling visitor records. Contact takes place on another service. |

### 4.5 Reused components

| Component | Where it is used | Licence |
| --- | --- | --- |
| System font stack | Body and headings | Uses fonts already installed on the device. No font files redistributed. |
| Original visual composition and layout | Project and introductory sections | Created for this project; no downloaded template or stock photographs. |

## 5. Task 4 — vibe-coded implementation

### 5.1 The first version

**First usable output, committed unchanged:** (the commit hash)

The exact initial prompt:

```text
(paste here)
```

### 5.2 Clean-up of the generated code

What you looked for, and what you found and removed. `none found` is a result when you say how you
looked.

| Looked for | What I found and removed |
| --- | --- |
| Unused code | |
| Placeholder text | |
| Fabricated claims | |
| Exposed secrets | |
| Unnecessary packages | |

---

## 6. Task 5 — the three-language experience

### 6.1 Essential elements in every language

At least eight rows. **Kind:** `navigation`, `button`, `validation`, `metadata` or `content`: the
first four each at least once. Use the columns of your three languages.

| Element | Kind | Kazakh | Russian | English |
| --- | --- | --- | --- | --- |
| | | | | |
| | | | | |
| | | | | |
| | | | | |
| | | | | |
| | | | | |
| | | | | |
| | | | | |

### 6.2 Review and encoding

| | |
| --- | --- |
| How I reviewed the translations (and which tools assisted) | |
| How the switch keeps the visitor on the same page | |
| `lang` attribute per language | |
| UTF-8 and Kazakh letters checked on the deployed site | |

---

## 7. Task 6 — testing, security and quality

### 7.1 Traceability

Every acceptance criterion from §2.3. **Result:** `PASS` or `FAIL`.

| Criterion | Requirement(s) | Test(s) | Result |
| --- | --- | --- | --- |
| AC-01 | | | |
| AC-02 | | | |
| AC-03 | | | |
| AC-04 | | | |
| AC-05 | | | |
| AC-06 | | | |

### 7.2 Executed tests

At least 12. **Category:** navigation, language switching, responsive layout, links, forms,
accessibility, browser compatibility, error handling, deployed-site: all nine at least once.
**Result:** `PASS` or `FAIL`, as observed.

| ID | Category | Steps | Expected | Observed | Result | Environment |
| --- | --- | --- | --- | --- | --- | --- |
| T-01 | | | | | | |
| T-02 | | | | | | |
| T-03 | | | | | | |
| T-04 | | | | | | |
| T-05 | | | | | | |
| T-06 | | | | | | |
| T-07 | | | | | | |
| T-08 | | | | | | |
| T-09 | | | | | | |
| T-10 | | | | | | |
| T-11 | | | | | | |
| T-12 | | | | | | |

### 7.3 Automated checks

The tool, what it checked, and its real output or score.

| Tool | What it checked | Result |
| --- | --- | --- |
| | | |

```text
(paste here)
```

### 7.4 Manual user test

With at least one other person. Their role, not their name.

| Tester (role) | What they tried | What they found | What I corrected |
| --- | --- | --- | --- |
| | | | |

### 7.5 Security and dependability

| Area | Status | Evidence |
| --- | --- | --- |
| HTTPS | | |
| Input validation | | |
| Secret handling | | |
| Authentication (`none`, or the threat model) | | |
| Graceful failure | | |
| Backup of source files | | |

---

## 8. Task 7 — AI workflow and agentic review

### 8.1 Context engineering

What the assistant received, instead of a vague prompt.

| Context | How I gave it |
| --- | --- |
| Requirements | |
| Repository map | |
| Constraints | |
| Relevant files | |

### 8.2 The agentic review

The prompt you sent the reviewing agent, exactly. It reviews the code against your requirements,
security, accessibility and maintainability.

```text
(paste here)
```

### 8.3 Suggestions and decisions

At least 3 `accepted`, 1 `corrected` (accepted after you fixed it) and 1 `rejected`.

| # | Suggestion | Decision | Reason | Evidence |
| --- | --- | --- | --- | --- |
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |
| 5 | | | | |

---

## 9. Task 8 — deployment and launch

### 9.1 Launch record

| | |
| --- | --- |
| Public URL (https://…) | |
| Final commit | |
| Release tag | |
| Launch date | |
| Hosting limitations | |
| Known limitations | |

### 9.2 Checks on the deployed site

**Result:** `PASS` or `FAIL`, on the public URL.

| Check | Result | Note |
| --- | --- | --- |
| Every language | | |
| Every navigation path | | |
| Every asset (images, fonts, styles) | | |
| Every form | | |
| Mobile layout | | |

### 9.3 Checks I am keeping as FAIL or ERROR

Use the same IDs as `known_fails` in `submission.yml`. Write `none` if the run is clean.

| Check | Why it stays |
| --- | --- |
| | |

---

## 10. Reflection

<!-- 400-600 words, in your own words, without the assistant: what changed from the first prompt to
     launch, what you verified, the remaining limitations, and the next improvement.
     Worthless: "Vibe coding was fun and the AI built my website quickly."
     Worth everything: "The first output had one HTML file per language, three copies of every
     section; T-04 failed when I changed my major in one of them. Moving the texts into
     lang/kk.json, ru.json and en.json made ..." -->

<!-- Write your reflection below this line -->
