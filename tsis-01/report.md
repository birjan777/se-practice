# TSIS #01 — Report: Vibe-Coded Personal Website

**Name:** Khalenov Birzhan
**Group:** Monday 16:00–19:00
**Date:** 8 December 2026

Fill in every section. **Do not delete, rename or renumber the headings.** The checker and the
grader find your answers by them. You can add rows to any table, but never remove its header.

---

## 1. Setup

| | |
| --- | --- |
| Vibe-coding platform and plan | Codex desktop using existing account access. Free tooling and free hosting target; no additional subscription purchased. Existing account tier is not asserted to be free. |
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
| Scope | A trilingual portfolio of two coursework projects, music, debate, education, learning goals and privacy. |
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
| CP4 Quality | 2026-12-08 | f5c5f2f | How do the real project and personal activities differ from the prototype? | Rebuilt all locales; verified form, navigation and mobile layout. External user test pending. |
| CP5 Launch | Pending | Pending | Public subdomain needed. | Await InfinityFree account, HTTPS and deployed verification. |

## 3. Task 2 — content, privacy and ethics

### 3.1 Content inventory

| Item | kk | ru | en | Source and owner | Licence or permission |
| --- | --- | --- | --- | --- | --- |
| Profile and education | present | present | present | Author’s selected biography | Author approval before publication |
| Coursework case descriptions | present | present | present | Student’s Smart Campus and Equipment Desk assignments | Original paraphrases |
| Learning portfolio | present | present | present | Student-selected subjects and study goals | Original descriptions |
| Contact | present | present | present | Student-selected public account | Direct link only |
| School activities | present | present | present | Author confirmed dombyra performances, school concerts and debates | Explicit instruction to include these facts |
| Visual design | present | present | present | Original dombyra line illustration, layout and CSS | Original artwork, no third-party photo |

### 3.2 Personal details

| Detail | Decision | Why |
| --- | --- | --- |
| Public display name | public | Use the approved spelling. |
| Current program | public | Gives context to the projects. |
| Contact account | public | Only the selected professional link. |
| School name and private photographs | omitted | The author supplied activities without selecting a school name or photo. |
| Dombyra performances and school debates | public | The author explicitly requested publication of both. |
| Private identifiers and records | private | Exclude from all site assets and links. |

### 3.3 Privacy and ethical risks

| Risk | What could go wrong on my site | What I did about it |
| --- | --- | --- |
| Oversharing | An ID might appear in a screenshot. | Use project descriptions and original artwork. |
| Copyright | Borrowed illustrations might lack a licence. | Use original artwork and CSS. |
| False claims | A learning goal could look like a professional credential. | Label coursework and future goals explicitly. |
| Bias in generated text | A translation could exaggerate experience. | Compare claims sentence by sentence across locales. |
| Account security | Credentials could enter source history. | Keep hosting authentication outside project files. |

### 3.4 Contact method

Use a direct link to the author’s approved public profile. The site has no contact form or address field. The local kit demo only reads a quantity and a desk status. Visitors decide whether to leave the portfolio for GitHub.

## 4. Task 3 — software design and UML

### 4.1 Sitemap and wireframes

```text
Landing / index.html
  kk/ · ru/ · en/ — localized portfolio
    #home — introduction
    #about — profile
    #education — education
    #personal — dombyra and debate
    #projects — Smart Campus and Equipment Desk
      #kit-checker — interactive example
    #learning — skills
    #achievements — coursework results
    #plans — goals
    #contact — GitHub and privacy
```

The wireframes show the initial CP2 design. During CP4 the author supplied the music and debate content. The final design replaces the equipment drawing with a dombyra and adds the personal section.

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
| Exposed secrets | The public release contains only generated HTML, local scripts, CSS and original vector artwork. |
| Unnecessary packages | Python standard library builds the site. The browser downloads no framework or external package. |

## 6. Task 5 — the three-language experience

### 6.1 Essential elements in every language

| Element | Kind | Kazakh | Russian | English |
| --- | --- | --- | --- | --- |
| about | navigation | Өзім туралы | Обо мне | About |
| personal | navigation | Музыка және пікірсайыс | Музыка и дебаты | Music & debate |
| projects | navigation | Жобалар | Проекты | Projects |
| learning | navigation | Оқу | Учёба | Learning |
| check | button | Тексеру | Проверить | Check request |
| invalid | validation | 1 мен 4 аралығындағы бүтін санды енгізіңіз. | Введите целое число от 1 до 4. | Enter a whole number from 1 to 4. |
| title | metadata | Біржан · Ақпараттық жүйелер портфолиосы | Биржан · Портфолио по информационным системам | Birzhan · Information Systems portfolio |
| description | metadata | Біржанның ҚБТУ-дағы ақпараттық жүйелер бойынша оқу жобалары. Аудиторияның бос уақытын тексеру және жабдыққа өтінім беру. | Учебные проекты Биржана по информационным системам в КБТУ. Доступность аудиторий и заявки на оборудование. | Birzhan’s Information Systems coursework at KBTU, with notes on room availability and equipment requests. |
| music_body | content | Мен домбыра тартамын. Мектептегі іс-шаралар мен концерттерде өнер көрсеттім. | Я играю на домбре. В школе выступал на мероприятиях и концертах. | I play the dombyra. At school I performed at events and concerts. |
| debate_body | content | Мектепте пікірсайыстарға да қатыстым. | Я также участвовал в школьных дебатах. | I also took part in school debates. |

### 6.2 Review and encoding

| | |
| --- | --- |
| How I reviewed the translations | Codex compared keys, profile claims and local browser output. Independent student review of all wording remains open. |
| How the switch keeps the visitor on the same page | Locale pages share IDs. A selected URL fragment takes precedence over inferred scroll position. All six directions were checked from Equipment Desk. |
| lang attribute per language | Each generated document declares kk, ru or en. The root defaults to Kazakh. |
| UTF-8 and Kazakh letters checked on the deployed site | UTF-8 decoding passed locally. Production rendering still requires the real HTTPS URL. |

## 7. Task 6 — testing, security and quality

### 7.1 Traceability

| Criterion | Requirement(s) | Test(s) | Result |
| --- | --- | --- | --- |
| AC-01 | FR-01 | T-01, T-02 | PASS |
| AC-02 | FR-02, FR-03 | T-05, T-07, T-19 | PASS |
| AC-03 | FR-04 | T-14, T-16 | PASS |
| AC-04 | FR-05, FR-06 | T-04, T-06, T-18 | PASS |
| AC-05 | NFR-02, NFR-03 | T-05, T-24 | PASS |
| AC-06 | FR-07, FR-08 | T-08, T-15 | PASS |

### 7.2 Executed tests

| ID | Category | Steps | Expected | Observed | Result | Environment |
| --- | --- | --- | --- | --- | --- | --- |
| T-01 | language | Run check_portfolio.py against local HTTP: three UTF-8 documents declare their own language | three UTF-8 documents declare their own language | PASS T-01 three UTF-8 documents declare their own language | PASS | Python 3 / loopback HTTP |
| T-02 | accessibility | Run check_portfolio.py against local HTTP: one H1 and one main per document | one H1 and one main per document | PASS T-02 one H1 and one main per document | PASS | Python 3 / loopback HTTP |
| T-03 | navigation | Run check_portfolio.py against local HTTP: all IDs unique | all IDs unique | PASS T-03 all IDs unique | PASS | Python 3 / loopback HTTP |
| T-04 | language | Run check_portfolio.py against local HTTP: section IDs match across locales | section IDs match across locales | PASS T-04 section IDs match across locales | PASS | Python 3 / loopback HTTP |
| T-05 | navigation | Run check_portfolio.py against local HTTP: all navigation fragments resolve | all navigation fragments resolve | PASS T-05 all navigation fragments resolve | PASS | Python 3 / loopback HTTP |
| T-06 | language | Run check_portfolio.py against local HTTP: all six translation directions resolve | all six translation directions resolve | PASS T-06 all six translation directions resolve | PASS | Python 3 / loopback HTTP |
| T-07 | content | Run check_portfolio.py against local HTTP: both case notes present | both case notes present | PASS T-07 both case notes present | PASS | Python 3 / loopback HTTP |
| T-08 | links | Run check_portfolio.py against local HTTP: public contact and no third-party embeds | public contact and no third-party embeds | PASS T-08 public contact and no third-party embeds | PASS | Python 3 / loopback HTTP |
| T-09 | links | Run check_portfolio.py against local HTTP: source and stylesheet assets resolve | source and stylesheet assets resolve | PASS T-09 source and stylesheet assets resolve | PASS | Python 3 / loopback HTTP |
| T-10 | accessibility | Run check_portfolio.py against local HTTP: images have alternative text attributes | images have alternative text attributes | PASS T-10 images have alternative text attributes | PASS | Python 3 / loopback HTTP |
| T-11 | responsive layout | Run check_portfolio.py against local HTTP: mobile viewport declared | mobile viewport declared | PASS T-11 mobile viewport declared | PASS | Python 3 / loopback HTTP |
| T-12 | performance | Run check_portfolio.py against local HTTP: local page and CSS fit 100 KB budget | local page and CSS fit 100 KB budget | PASS T-12 local page and CSS fit 100 KB budget | PASS | Python 3 / loopback HTTP |
| T-13 | language | Run check_portfolio.py against local HTTP: distinct metadata descriptions | distinct metadata descriptions | PASS T-13 distinct metadata descriptions | PASS | Python 3 / loopback HTTP |
| T-14 | content | Run check_portfolio.py against local HTTP: personal interests localized | personal interests localized | PASS T-14 personal interests localized | PASS | Python 3 / loopback HTTP |
| T-15 | forms | Run check_portfolio.py against local HTTP: no personal-data inputs | no personal-data inputs | PASS T-15 no personal-data inputs | PASS | Python 3 / loopback HTTP |
| T-16 | content | Run check_portfolio.py against local HTTP: learning notes name Python | learning notes name Python | PASS T-16 learning notes name Python | PASS | Python 3 / loopback HTTP |
| T-17 | responsive layout | Set viewport to 360 × 800 | No horizontal overflow | clientWidth 360; scrollWidth 360 | PASS | In-app browser |
| T-18 | language switching | Switch all six directions from Equipment Desk | Destination retains #equipment-desk | Six target URLs retained the project anchor | PASS | In-app browser |
| T-19 | forms | Check quantities 1 and 4 at open desk | Both accepted | Request accepted. The desk is open. | PASS | In-app browser / EN |
| T-20 | error handling | Check 0, 5, 2.5 and empty input | Invalid quantity message | Enter a whole number from 1 to 4. | PASS | In-app browser / EN |
| T-21 | forms | Submit 3 at a closed desk and edit quantity | Closed message then empty output | Request declined. The desk is closed. Editing cleared the output. | PASS | In-app browser / EN |
| T-22 | error handling | Submit 02 and 5 in the Russian checker | Localized rejection for both | Введите целое число от 1 до 4. | PASS | In-app browser / RU |
| T-23 | browser compatibility | Open the Russian page and submit 3 at an open desk | Working controls in the tested browser | Заявка принята. Пункт выдачи открыт. | PASS | In-app browser; second engine untested |
| T-24 | accessibility | Activate the skip link with Enter and press Tab from main | Focus moves to main then the project CTA | main / #main; next link Посмотреть проекты ↘ (#projects) | PASS | In-app browser / RU |

### 7.3 Automated checks

| Tool | What it checked | Result |
| --- | --- | --- |
| tests/check_portfolio.py | HTML structure, UTF-8, locales, anchors, asset loading, byte budget and privacy-related controls | 16/16 on local HTTP |

```text
PASS T-01 three UTF-8 documents declare their own language
PASS T-02 one H1 and one main per document
PASS T-03 all IDs unique
PASS T-04 section IDs match across locales
PASS T-05 all navigation fragments resolve
PASS T-06 all six translation directions resolve
PASS T-07 both case notes present
PASS T-08 public contact and no third-party embeds
PASS T-09 source and stylesheet assets resolve
PASS T-10 images have alternative text attributes
PASS T-11 mobile viewport declared
PASS T-12 local page and CSS fit 100 KB budget
PASS T-13 distinct metadata descriptions
PASS T-14 personal interests localized
PASS T-15 no personal-data inputs
PASS T-16 learning notes name Python
```

### 7.4 Manual user test

A separate human test is pending. Ask a classmate to find the music section, switch language on a project, and try an invalid kit request. Record the role, actual observation and any change after the session.

| Tester (role) | What they tried | What they found | What I corrected |
| --- | --- | --- | --- |

### 7.5 Security and dependability

| Area | Status | Evidence |
| --- | --- | --- |
| HTTPS | Pending | The private preview uses loopback HTTP. Check the certificate after the free InfinityFree domain is provisioned. |
| Input validation | Checked | The local demo accepts only exact digits 1 through 4. No value is transmitted. |
| Secret handling | Checked | The upload allowlist only includes static pages and assets. |
| Authentication | none | The portfolio contains only public biographical details. |
| Graceful failure | Checked in source | Content and navigation are HTML. The checker is hidden with a localized message when scripting is disabled. |
| Backup of source files | Local | The TSIS branch contains the editable translations, generator and released pages. A portable Git bundle is provided. |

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
| Public URL | Pending free InfinityFree domain and HTTPS. |
| Final commit | Pending release. |
| Release tag | Not created until the hosted release is verified. |
| Launch date | Pending publication. |
| Hosting limitations | Account setup and access to its document root are required. |
| Known limitations | Human usability session, production checks and independent translation review remain open. |

### 9.2 Checks on the deployed site

| Check | Result | Note |
| --- | --- | --- |
| Every language | NOT RUN | No public InfinityFree URL is available. |
| Every navigation path | NOT RUN | No public InfinityFree URL is available. |
| Every asset | NOT RUN | No public InfinityFree URL is available. |
| Every form | NOT RUN | No public InfinityFree URL is available. |
| Mobile layout | NOT RUN | No public InfinityFree URL is available. |

### 9.3 Checks I am keeping as FAIL or ERROR

| Check | Why it stays |
| --- | --- |
| E1 | no real screenshot evidence/launch-desktop or launch-mobile.png |
| E2 | evidence/lang-<code>.png for three languages (found none) |
| L4 | section 2.5: the date, the commit hash and what changed for CP5 |
| L10 | section 7.2: no test in: deployed-site |
| L11 | section 7.4: a test with another person: what they tried, found, and what you corrected |
| L14 | section 9.1: the public URL; 9.1: the final commit hash; 9.2: PASS or FAIL for every language, every navigation, every asset, every form, mobile |
| L15 | section 10: 30 words, the task asks for 400-600 |

## 10. Reflection

<!-- Write your reflection below this line -->

The student writes the 400–600 word reflection after launch. Evidence to consult: prototype 0f19132, corrected project rules, the six language transitions, the human test and the live hosting checks.

