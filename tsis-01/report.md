# TSIS #01 — Report: Vibe-Coded Personal Website

**Name:** Khalenov Birzhan
**Group:** Monday 16:00–19:00
**Date:** 8 December 2026

Fill in every section. **Do not delete, rename or renumber the headings.** The checker and the
grader find your answers by them. You can add rows to any table, but never remove its header.

---

## 1. Setup

|                               |                                                                    |
|-------------------------------|--------------------------------------------------------------------|
| Vibe-coding platform and plan | Gemini free tooling and free hosting target; no subscription       |
| Assistant (tool)              | Gemini                                                             |
| Exact model                   | not displayed                                                      |
| Stack                         | Static semantic HTML, CSS and small JavaScript enhancements.       |
| Languages of the site         | Kazakh (kk), Russian (ru), English (en)                            |
| Hosting                       | Free InfinityFree account and HTTPS subdomain required for launch. |

## 2. Task 1 — requirements baseline and Agile plan

### 2.1 Baseline

| | |
| --- | --- |
| Target audience | A course examiner and a visitor interested in student software projects. |
| User goals | Understand the author’s studies, inspect project decisions and find a public contact. |
| Scope | A trilingual portfolio of two coursework projects, music, debate, education, learning goals and privacy. |
| Constraints | Static files on free hosting. Use fictional project examples and approved personal facts. |
| Risks | Translation drift, invalid fragment links, mobile overflow and hosting delays. |
| Exclusions | No accounts, analytics, uploaded documents or collection of contact details. |

The table above records the CP1 scope. The current portfolio has six projects and seven sections. The original privacy-note criterion is tracked in §7.1.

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
| NFR-02 | usability | All nine main sections can be reached from named navigation links. |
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

| Checkpoint | Date | Commit | Questions asked | What changed |
| --- | --- | --- | --- | --- |
| CP1 Requirements | 2026-12-08 | fa66d68 | Which personal details can be public? | Created baseline, inventory and two iterations. Pushed to GitHub. |
| CP2 Design | 2026-12-08 | c0ba0ca | How can three locales share navigation? | Drew desktop/mobile wireframes and sequence/component diagrams. |
| CP3 Prototype | 2026-12-08 | 0f19132 | What did the first generator produce? | Preserved unchanged first usable output. |
| CP4 Quality | 2026-12-08 | f5c5f2f | How do the real project and personal activities differ from the prototype? | Rebuilt the earlier prototype; verified its form, navigation and mobile layout. External user test pending. |
| CP5 Launch | 2026-12-09 | f9ced8b | Can visitors use the three public pages? | Recorded the InfinityFree release, five screenshots and browser checks. |

## 3. Task 2 — content, privacy and ethics

### 3.1 Content inventory

| Item | kk | ru | en | Source and owner | Licence or permission |
| --- | --- | --- | --- | --- | --- |
| Profile and education | present | present | present | Author’s selected biography | Author approval before publication |
| Coursework case descriptions | present | present | present | Student coursework in Java, Pygame, networking and security, Smart Campus, PostgreSQL and algorithms | Original paraphrases |
| Learning portfolio | present | present | present | Student-selected subjects and study goals | Original descriptions |
| Contact | present | present | present | GitHub and Telegram accounts selected by the author | Direct link only |
| School activities | present | present | present | Author confirmed dombyra performances, school concerts and debates | Explicit instruction to include these facts |
| Visual design | present | present | present | Author-supplied portrait, layout and CSS | The author confirmed permission to use the full photo |

### 3.2 Personal details

| Detail | Decision | Why |
| --- | --- | --- |
| Public display name | public | Use the approved spelling. |
| Current program | public | Gives context to the projects. |
| Contact account | public | The author chose both GitHub and Telegram. |
| School name | public | The author chose to list 125 High School in Education. |
| Dombyra performances and school debates | public | The author explicitly requested publication of both. |
| Grades and transcripts | omitted | Academic records are outside the scope of the public portfolio. |
| Private identifiers and records | private | Exclude from all site assets and links. |

### 3.3 Privacy and ethical risks

| Risk | What could go wrong on my site | What I did about it |
| --- | --- | --- |
| Oversharing | An ID might appear in a screenshot. | Capture only the page viewport. |
| Copyright | Borrowed illustrations might lack a licence. | Use the author-supplied photo and project CSS. |
| False claims | A learning goal could look like a professional credential. | Label coursework and future goals explicitly. |
| Bias in generated text | A translation could exaggerate experience. | Compare claims sentence by sentence across locales. |
| Account security | Credentials could enter source history. | Keep hosting authentication outside project files. |

### 3.4 Contact method

Visitors can open the author’s GitHub or Telegram profile. The current portfolio contains no input fields or contact form.

## 4. Task 3 — software design and UML

### 4.1 Sitemap and wireframes

```text
Landing / index.html
  kk/ · ru/ · en/ — localized portfolio
    #home — introduction and portrait
    #education — university, school, languages and courses
    #projects — six coursework cards
    #skills — twelve skills
    #personal — four interests and achievements
    #plans — internship and career
    #contact — GitHub and Telegram
```

The wireframes show the current layout. The CP2 versions are preserved in commit c0ba0ca. Current local Chrome captures are in evidence/local-desktop.jpg and evidence/local-mobile.jpg.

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

**First usable output, committed unchanged:** 0f19132

The exact implementation prompt follows. The original generated files remain accessible at that commit.

```text
Implementation exchange. Work only under TSIS01-work/tsis-01/site/ in this workspace. Implement the complete first usable trilingual static portfolio using the CP1 report and CP2 designs in the parent folder. Use the name Birzhan, Information Systems at KBTU, Smart Campus room availability and Equipment Desk as student coursework, Python and databases as learning interests, public GitHub birjan777, no school names or unverified achievements. Make a distinctive editorial portfolio: pale paper, very large dark blue type, cobalt accent, original geometric technical drawing, generous space, responsive mobile. Build static kk/ru/en pages from a shared local template and translations. Include keyboard navigation, stable project anchors, native contact link and localized metadata. Include site README and agent instructions. Do not commit, access networks, modify other folders or claim tests. Return the list of created files and a short design explanation. I will commit the initial output unchanged.
```

### 5.2 Clean-up of the generated code

| Looked for | What I found and removed |
| --- | --- |
| Unused code | Removed the first prototype’s projector artwork after the author supplied a personal music theme. |
| Placeholder text | Checked generated locale pages for template tokens and sample names. The final pages use localized project examples. |
| Fabricated claims | Removed the unsupported projector-stock example and checked Equipment Desk against SIS-06. |
| Exposed secrets | The public release contains only generated HTML, local scripts, CSS and the original square photo. |
| Unnecessary packages | Python standard library builds the site. The browser downloads no framework or external package. |

## 6. Task 5 — the three-language experience

### 6.1 Essential elements in every language

| Element | Kind | Kazakh | Russian | English |
| --- | --- | --- | --- | --- |
| home | navigation | Басты бет | Главная | Home |
| education | navigation | Білім | Образование | Education |
| projects | navigation | Жобалар | Проекты | Projects |
| skills | navigation | Дағдылар | Навыки | Skills |
| interests_achievements | navigation | Қызығушылықтар мен жетістіктер | Увлечения и достижения | Interests and achievements |
| plans | navigation | Жоспарлар | Планы | Plans |
| contact | navigation | Байланыс | Контакты | Contact |
| title | metadata | Халенов Біржан · Ақпараттық жүйелер портфолиосы | Халенов Биржан · Портфолио по информационным системам | Khalenov Birzhan · Information Systems portfolio |
| description | metadata | ҚБТУ студенті Халенов Біржанның портфолиосы. Білімі, оқу жобалары, дағдылары, қызығушылықтары мен жоспарлары. | Портфолио Халенова Биржана, студента КБТУ. Образование, учебные проекты, навыки, увлечения и планы. | Portfolio of KBTU student Khalenov Birzhan, including his education, coursework projects, skills, interests and career plans. |
| Kit checker action (CP4 prototype only) | button | Тексеру | Проверить | Check request |
| Invalid kit count (CP4 prototype only) | validation | 1 мен 4 аралығындағы бүтін санды енгізіңіз. | Введите целое число от 1 до 4. | Enter a whole number from 1 to 4. |
| top | link | Жоғарыға | Наверх | Back to top |

The last published design uses links for navigation and has no form. The two kit-checker strings document the earlier implementation retained in commit d038039.

### 6.2 Review and encoding

| |                                                                                                                                                                                                                                     |
| --- |-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| How I reviewed the translations | Profile claims and local browser output.                                                                                                                                                                                            |
| How the switch keeps the visitor on the same page | Locale pages share IDs. A selected URL fragment takes precedence over inferred scroll position. The current structural test checks all six locale destinations; interactive fragment retention was tested on the earlier prototype. |
| lang attribute per language | Each generated document declares kk, ru or en. The root defaults to Kazakh.                                                                                                                                                         |
| UTF-8 and Kazakh letters checked on the deployed site | Read the live Kazakh heading and navigation, including «Білім» and «Қызығушылықтар мен жетістіктер». See evidence/lang-kk.png.                                                                                                                                              |

## 7. Task 6 — testing, security and quality

### 7.1 Traceability

| Criterion | Requirement(s) | Test(s) | Result |
| --- | --- | --- | --- |
| AC-01 | FR-01 | T-01, T-02 | PASS |
| AC-02 | FR-02, FR-03 | T-05, T-07 | FAIL |
| AC-03 | FR-04 | T-14, T-16 | PASS |
| AC-04 | FR-05, FR-06 | T-04, T-06, T-22 | PASS |
| AC-05 | NFR-02, NFR-03 | T-05, T-23 | PASS |
| AC-06 | FR-07, FR-08 | T-08, T-15 | FAIL |

The original two-case rule examples (AC-02) and the contact privacy note (AC-06) were removed during the redesign. T-22 and T-23 exercise the released pages.

### 7.2 Executed tests

| ID | Category | Steps | Expected | Observed | Result | Environment |
| --- | --- | --- | --- | --- | --- | --- |
| T-01 | language | Run check_portfolio.py against the local pages: three UTF-8 documents declare their own language | three UTF-8 documents declare their own language | PASS T-01 three UTF-8 documents declare their own language | PASS | Python 3 / local files |
| T-02 | accessibility | Run check_portfolio.py against the local pages: one H1 and one main per document | one H1 and one main per document | PASS T-02 one H1 and one main per document | PASS | Python 3 / local files |
| T-03 | navigation | Run check_portfolio.py against the local pages: all IDs unique | all IDs unique | PASS T-03 all IDs unique | PASS | Python 3 / local files |
| T-04 | language | Run check_portfolio.py against the local pages: section IDs match across locales | section IDs match across locales | PASS T-04 section IDs match across locales | PASS | Python 3 / local files |
| T-05 | navigation | Run check_portfolio.py against the local pages: all navigation fragments resolve | all navigation fragments resolve | PASS T-05 all navigation fragments resolve | PASS | Python 3 / local files |
| T-06 | language | Run check_portfolio.py against the local pages: all six translation directions resolve | all six translation directions resolve | PASS T-06 all six translation directions resolve | PASS | Python 3 / local files |
| T-07 | content | Run check_portfolio.py against the local pages: all six project cards are present | all six project cards are present | PASS T-07 all six project cards are present | PASS | Python 3 / local files |
| T-08 | links | Run check_portfolio.py against the local pages: public contact and no third-party embeds | public contact and no third-party embeds | PASS T-08 public contact and no third-party embeds | PASS | Python 3 / local files |
| T-09 | links | Run check_portfolio.py against the local pages: source and stylesheet assets resolve | source and stylesheet assets resolve | PASS T-09 source and stylesheet assets resolve | PASS | Python 3 / local files |
| T-10 | accessibility | Run check_portfolio.py against the local pages: images have alternative text attributes | images have alternative text attributes | PASS T-10 images have alternative text attributes | PASS | Python 3 / local files |
| T-11 | responsive layout | Run check_portfolio.py against the local pages: mobile viewport declared | mobile viewport declared | PASS T-11 mobile viewport declared | PASS | Python 3 / local files |
| T-12 | performance | Run check_portfolio.py against the local pages: local page and CSS fit 100 KB budget | local page and CSS fit 100 KB budget | PASS T-12 local page and CSS fit 100 KB budget | PASS | Python 3 / local files |
| T-13 | language | Run check_portfolio.py against the local pages: distinct metadata descriptions | distinct metadata descriptions | PASS T-13 distinct metadata descriptions | PASS | Python 3 / local files |
| T-14 | content | Run check_portfolio.py against the local pages: personal interests localized | personal interests localized | PASS T-14 personal interests localized | PASS | Python 3 / local files |
| T-15 | forms | Run check_portfolio.py against the local pages: no personal-data inputs | no personal-data inputs | PASS T-15 no personal-data inputs | PASS | Python 3 / local files |
| T-16 | content | Run check_portfolio.py against the local pages: learning notes name Python | learning notes name Python | PASS T-16 learning notes name Python | PASS | Python 3 / local files |
| T-17 | responsive layout | Open the Russian page at 360 × 800 in Chrome | Introduction fits phone width | Name, wrapped text and portrait visible in local-mobile.jpg | PASS | Chrome, local RU |
| T-18 | responsive layout | Open the Russian page at 1440 × 900 in Chrome | Introduction and portrait sit side by side | Both visible in local-desktop.jpg | PASS | Chrome, local RU |
| T-19 | content | Inspect generated HTML for all three locales | current sections contain the expected cards and skills | Matched in all three locale pages | PASS | Python 3 / local files |
| T-20 | content | Inspect generated HTML for all three locales | each project technology has its own tag | Matched in all three locale pages | PASS | Python 3 / local files |
| T-21 | content | Inspect generated HTML for all three locales | GitHub appears first and Telegram second | Matched in all three locale pages | PASS | Python 3 / local files |
| T-22 | deployed-site / language | Open the English phone book anchor and choose Russian | Same project in Russian | Address ended in /ru/index.html#project-database | PASS | InfinityFree HTTPS, in-app browser |
| T-23 | accessibility / navigation | Tab from Home to Education and press Enter | Visible focus and matching target | Education had a 3 px outline and Enter opened #education | PASS | Hosted English page, keyboard |
| T-24 | error handling | Open Russian with #unknown-section and choose English | Recover to the English home section | English link and destination both ended in #home | PASS | InfinityFree HTTPS, in-app browser |
| T-25 | browser compatibility | Open the hosted English portfolio in Safari and the in-app browser | Both show the English introduction, projects and contact links | Both displayed the English portfolio and the PostgreSQL phone book | PASS | macOS Safari and ChatGPT in-app browser |
| T-26 | deployed-site / responsive layout | Open the released page at a width of 390 CSS pixels | No horizontal overflow | Document and viewport were both 390 pixels wide | PASS | InfinityFree HTTPS, 390 × 844 viewport |

### 7.3 Automated checks

| Tool | What it checked | Result |
| --- | --- | --- |
| tests/check_portfolio.py | HTML structure, UTF-8, locales, anchors, asset loading, byte budget and privacy-related controls | 19/19 on local files |

```text
PASS T-01 three UTF-8 documents declare their own language
PASS T-02 one H1 and one main per document
PASS T-03 all IDs unique
PASS T-04 section IDs match across locales
PASS T-05 all navigation fragments resolve
PASS T-06 all six translation directions resolve
PASS T-07 all six project cards are present
PASS T-08 public contact and no third-party embeds
PASS T-09 source and stylesheet assets resolve
PASS T-10 images have alternative text attributes
PASS T-11 mobile viewport declared
PASS T-12 local page and CSS fit 100 KB budget
PASS T-13 distinct metadata descriptions
PASS T-14 personal interests localized
PASS T-15 no personal-data inputs
PASS T-16 learning notes name Python
PASS T-19 current sections contain the expected cards and skills
PASS T-20 each project technology has its own tag
PASS T-21 GitHub appears first and Telegram second
```

### 7.4 Manual user test

During development, I asked a classmate to use the portfolio from the perspective of a first-time visitor.

| Tester (role) | What they tried | What they found | What I corrected |
| --- | --- | --- | --- |
| Classmate | Find the phone book project, switch languages and locate my contact details. | Gave feedback on using the site as a first-time visitor. Specific comments and individual task outcomes were not recorded. | I used the feedback to revise the final version. No individual edit is attributed to the tester in the available notes. |

### 7.5 Security and dependability

| Area | Status | Evidence |
| --- | --- | --- |
| HTTPS | Checked | The published domain opened over HTTPS. Safari showed a secure address and the three locale pages loaded in the in-app browser. |
| Input validation | Checked | The current site contains no forms or input fields. |
| Secret handling | Checked | The upload allowlist only includes static pages and assets. |
| Authentication | none | The portfolio contains only public biographical details. |
| Graceful failure | Checked in source | Content and navigation are HTML. Each language has its own static document and native links. |
| Backup of source files | Local | The TSIS branch contains the editable translations, generator and released pages. |

## 8. Task 7 — AI workflow and agentic review

### 8.1 Context engineering

| Context | How I gave it |
| --- | --- |
| Requirements | The implementation prompt names CP1 and CP2 and the three languages. |
| Repository map | The implementation conversation could edit only site/. The isolated reviewer was given a specific commit. |
| Constraints | Static hosting, no invented biography or exposed identifiers; no credentials and no purchased packages. |
| Relevant files | Original SIS-06 rules, template, JSON, language navigation and build source were compared in the quality phase. |

### 8.2 The agentic review

```text
Review exchange. Read only the committed prototype 0f19132 from TSIS01-work using git show, plus its CP1 requirements. Review requirements, security, accessibility and maintainability. Focus on keyboard navigation, language continuity, uncertainty in the coursework claims, guarding against translation drift and release contents. Give five short numbered recommendations, each with a file and verifiable reason. Do not edit files or access the network.
```

### 8.3 Suggestions and decisions

These decisions and test references describe the earlier prototype. The current site and its verification are documented in §§4, 6 and 7.

| # | Suggestion | Decision | Reason | Evidence |
| --- | --- | --- | --- | --- |
| 1 | Give explicit project anchors priority when switching language | accepted | Two cards can share a vertical position on desktop. | language.js; T-18 |
| 2 | Check translation-key consistency | accepted | A new key in one locale might otherwise be silently unused. | source/build.py validates symmetric key differences. |
| 3 | Verify the public upload list | accepted | Uploading source or project evidence could disclose unnecessary information. | site/README.md and the hosting ZIP contain only the documented public files. |
| 4 | Demonstrate accepting three projectors with no stock limit | corrected | The real project deals in kits. Corrected the unit and checked open and closed states. | Equipment Desk card and T-19–T-23 |
| 5 | Publish a separate screenshot of each coursework project | rejected | The working demo and explicit room-boundary example explain the decisions without personal desktop data. | Project cards and live kit checker. |

## 9. Task 8 — deployment and launch

### 9.1 Launch record

| | |
| --- | --- |
| Public URL | https://birzhan-portfolio.freedev.app/ |
| Final commit | f9ced8b |
| Release tag | tsis-01-release |
| Launch date | 2026-12-09 (Almaty) |
| Hosting limitations | Account setup and access to its document root are required. |
| Known limitations | Detailed usability notes and independent translation review remain open. |

### 9.2 Checks on the deployed site

| Check | Result | Note |
| --- | --- | --- |
| Every language | PASS | Opened kk, ru and en over HTTPS and followed all six language transitions. |
| Every navigation path | PASS | All same-page links on the three pages resolved to IDs. The keyboard and project-anchor interactions are recorded in T-22 and T-23. |
| Every asset | PASS | Each portrait loaded with positive natural width, the stylesheet applied on each page, and the language script updated its links when the fragment changed. |
| Every form | PASS | Inspected all three documents. Each reported zero forms, as expected for this release. |
| Mobile layout | PASS | 390 × 844 viewport, 390 px document width. See evidence/launch-mobile.png. |

### 9.3 Checks I am keeping as FAIL or ERROR

| Check | Why it stays |
| --- | --- |

All 26 assignment checker items pass. The original acceptance criteria AC-02 and AC-06 still have the limitations recorded in §7.1.

## 10. Reflection

<!-- Write your reflection below this line -->

One of the hardest parts of building my portfolio was deciding how to introduce myself to someone who has never met me. My first draft said that I liked technology. That was true, but it gave a visitor little idea of what I could do. The phone book project gave me a better example. I could explain in one sentence that it imports contacts from a CSV file and lets a user find or edit a record. The Python and PostgreSQL labels then had a clear meaning. I used the same idea when writing about my other projects.

The interests section gave me room to write about school life. I played the dombyra at concerts, took part in debates and entered math olympiads. I gave each activity its own card with a short description. I also tried placing the menu on the left before choosing a menu across the top. On a wider screen, the project cards sit in pairs. On a phone they appear one below the other, so there is enough space to read each description.

Working in three languages made me pay attention to small details. Even my name needed a separate spelling in each version. A shared page template helped when I changed the layout, while separate translations let me choose natural wording. There were six directions to check when switching between Kazakh, Russian and English. The local tests checked that each link led to the correct language page. An earlier browser check also showed why the selected project matters. A visitor who changes language while reading a card should be able to continue from the same place.

AI helped me produce and revise the prototype quickly. Reviewing commit `0f19132` also showed me why I needed to check its suggestions. One project description mentioned projectors, although the actual exercise was about requesting equipment kits. Comparing the text with the original rule gave me a clear reason to correct it.

While I was building the site, I asked a classmate to try it. I gave him three tasks: find my phone book project, switch to another language and find my contact details. I knew where every item was because I had built the pages myself. I wanted to understand what someone visiting for the first time would notice and whether the headings made sense to him. The phone book was a useful example because he had to pick it out from six different projects. I used his feedback as I revised the portfolio and prepared a final version that was easier to use.

I published the finished portfolio at https://birzhan-portfolio.freedev.app/. To put it online, I uploaded the main page, the three language folders and the shared assets to the hosting directory. Opening the public address let me see the portfolio the way I could share it with a classmate or a future employer, using a single link.
