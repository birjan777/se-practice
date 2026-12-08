# TSIS 01 — AI evidence

The following prompts were sent by the coordinating assistant. Responses are reproduced from the task conversations. The evaluations document the project decisions and are AI-assisted.

## Exchange 1

|                |                                                                                                                                                                           |
|----------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Phase          | planning                                                                                                                                                                  |
| Tool and model | Gemini, model not displayed                                                                                                                                               |
| Date           | 2026-12-08                                                                                                                                                                |
| Context given  | A KBTU Information Systems student wants a static three-language (kk, ru, en) portfolio on free InfinityFree, showing two coursework projects without private information |

### Prompt

```text
Planning exchange for TSIS 01. A KBTU Information Systems student wants a static three-language (kk, ru, en) portfolio on free InfinityFree, showing two coursework projects without private information. Propose six testable visitor goals and a low-risk way to preserve the active section across languages. Give a concise response under 110 words. Do not edit files.
```

### Response

```text
A visitor can:

1. Identify the student’s KBTU Information Systems program from the introduction.
2. Find both coursework projects from the main navigation.
3. Explain the problem each project addresses after reading its summary.
4. Identify the student’s contribution to each project.
5. Open a screenshot of each project that uses sample data and contains no private details.
6. Switch among Kazakh, Russian, and English while staying in the same section.

Use three static HTML pages with identical section IDs. Give each section language links targeting its counterpart, such as `../kk/index.html#projects`. Test all six language-switch directions from the projects section with JavaScript disabled.
```

### My evaluation

Used stable section IDs and static locale documents. Replaced the idea of sharing coursework screenshots with worked examples because those demonstrate the decision rules without exposing desktop details.

## Exchange 2

|                |                                                             |
|----------------|-------------------------------------------------------------|
| Phase          | implementation                                              |
| Tool and model | Gemini, model not displayed                                 |
| Date           | 2026-12-08                                                  |
| Context given  | Work only under TSIS01-work/tsis-01/site/ in this workspace |

### Prompt

```text
Implementation exchange. Work only under TSIS01-work/tsis-01/site/ in this workspace. Implement the complete first usable trilingual static portfolio using the CP1 report and CP2 designs in the parent folder. Use the name Birzhan, Information Systems at KBTU, Smart Campus room availability and Equipment Desk as student coursework, Python and databases as learning interests, public GitHub birjan777, no school names or unverified achievements. Make a distinctive editorial portfolio: pale paper, very large dark blue type, cobalt accent, original geometric technical drawing, generous space, responsive mobile. Build static kk/ru/en pages from a shared local template and translations. Include keyboard navigation, stable project anchors, native contact link and localized metadata. Include site README and agent instructions. Do not commit, access networks, modify other folders or claim tests. Return the list of created files and a short design explanation. I will commit the initial output unchanged.
```

### Response

```text
Created the trilingual portfolio in `TSIS01-work/tsis-01/site/`. The layout pairs large navy typography and cobalt accents with an original projector drawing. The root page opens in Kazakh.

Created files:

- `index.html`, `kk/index.html`, `ru/index.html`, `en/index.html`
- `assets/style.css`, `assets/equipment.svg`, `assets/language.js`
- `source/content.json`, `source/page.tmpl`, `source/build.py`
- `README.md`, `AGENTS.md`

The Equipment Desk example uses fictional projector quantities. Its rule still needs confirmation against the original assignment. The generated pages await testing.
```

### My evaluation

Preserved the initial output in commit 0f19132. Comparing the Equipment Desk card with the real SIS-06 decision function showed an invented inventory restriction, which prompted a separate correction.

## Exchange 3

|                |                                                                                                                                                                                                      |
|----------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Phase          | testing                                                                                                                                                                                              |
| Tool and model | Gemini , model not displayed                                                                                                                                                                         |
| Date           | 2026-12-08                                                                                                                                                                                           |
| Context given  | Its contract is three static UTF-8 language pages, shared section identifiers, a section-preserving language switch, two project case notes, GitHub contact, no contact fields, and a mobile layout  |

### Prompt

```text
Testing exchange for a KBTU personal portfolio. Its contract is three static UTF-8 language pages, shared section identifiers, a section-preserving language switch, two project case notes, GitHub contact, no contact fields, and a mobile layout. Propose realistic automated tests and name what those tests cannot establish. Keep your reply under 100 words. Do not modify any file.
```

### Response

```text
Serve the site locally. Use Playwright to check that all three pages load with UTF-8 encoding, declare the expected language and share the same unique section IDs. From each section, switch to both other languages and verify the destination URL fragment and visible section. Check each page for two project case notes, a GitHub contact link and no contact fields. At a 320-pixel viewport, verify that navigation works without horizontal overflow.

These tests cannot establish translation quality, project accuracy, GitHub account ownership or usability across all mobile devices.
```

### My evaluation

Used document checks for IDs, locale attributes, graph of internal links and asset existence. Kept separate browser checks and external hosting checks because passing a source inspection cannot establish live availability.

## Exchange 4

|                |                                                                                                                |
|----------------|----------------------------------------------------------------------------------------------------------------|
| Phase          | debugging                                                                                                      |
| Tool and model | Gemini , model not displayed                                                                                   |
| Date           | 2026-12-08                                                                                                     |
| Context given  | The first generated Equipment Desk project card says a stock of two projectors approves two and rejects three  |

### Prompt

```text
Debugging exchange. The first generated Equipment Desk project card says a stock of two projectors approves two and rejects three. The actual SIS-06 validation accepts exact tokens 1 through 4; valid quantity at open desk approves and at closed desk returns Desk closed. No stock changes. Diagnose the mismatch, give one replacement example in each language and an assertion to prevent regression. Answer under 110 words and do not modify files.
```

### Response

```text
The card invents an inventory limit. SIS-06 checks the quantity token and whether the desk is open.

- **English:** Request 3 projectors. An open desk approves the request. A closed desk returns `Desk closed`.
- **Қазақша:** 3 проектор сұраңыз. Пункт ашық болса, өтінімді мақұлдайды. Жабық болса, `Desk closed` жауабын береді.
- **Русский:** Запросите 3 проектора. Открытый пункт одобрит заявку. Закрытый вернёт `Desk closed`.

Regression check: assert that each rendered card contains its reviewed example. In SIS-06, assert that token `3` succeeds twice at an open desk and returns `Desk closed` at a closed desk.
```

### My evaluation

Confirmed the diagnosis against the original SIS-06 files. Corrected the advice by describing kits throughout because the actual input measures kits, and no particular equipment type is known.

## Exchange 5

| |                                 |
| --- |---------------------------------|
| Phase | refactoring                     |
| Tool and model | Gemini, model not displayed     |
| Date | 2026-12-08                      |
| Context given | The initial output is committed |

### Prompt

```text
Refactoring exchange. The initial output is committed. Edit only site/. Reuse the generator to add a genuine personal section in all locales: Birzhan plays dombyra, performed at school events and concerts, and participated in school debates. Make it a prominent navigable section that feels like a personal portfolio, using an original dombyra illustration as the hero in place of the projector. Keep both coursework case notes, correct Equipment Desk to 1–4 kits and open/closed desk, no inventory. Add a compact localized working kit-checker with quantity, open/closed status, validation, accessible output, no transmission or persistence. Ensure the link to test the feature is clear, no inaccurate privacy claims. Add a visible study stack (Python, PostgreSQL, Java, Git) and separate learning goals from accomplishments. No invented biography. Preserve maintainable shared templates. Do not commit. Give a short complete response on changes.
```

### Response

```text
Updated all three languages with a personal section on dombyra performances and school debates, an original dombyra illustration, and a study section distinguishing Python, PostgreSQL, Java and Git from future goals.

Equipment Desk now includes a local checker for requests of 1–4 kits, with open and closed desk states, input validation and an accessible result. It sends and stores no input.

Verified internal fragment links and JavaScript syntax. Browser testing remains pending. Changes are uncommitted.
```

### My evaluation

The personal text uses details supplied by the student in the conversation. Rebuilt the static pages and checked the project examples, control labels and localized messages in the generated output.

## Exchange 6

| |                                                                                                      |
| --- |------------------------------------------------------------------------------------------------------|
| Phase | review                                                                                               |
| Tool and model | Gemini, model not displayed                                                                          |
| Date | 2026-12-08                                                                                           |
| Context given | Read only the committed prototype 0f19132 from TSIS01-work using git show, plus its CP1 requirements |

### Prompt

```text
Review exchange. Read only the committed prototype 0f19132 from TSIS01-work using git show, plus its CP1 requirements. Review requirements, security, accessibility and maintainability. Focus on keyboard navigation, language continuity, uncertainty in the coursework claims, guarding against translation drift and release contents. Give five short numbered recommendations, each with a file and verifiable reason. Do not edit files or access the network.
```

### Response

```text
1. `site/source/page.tmpl` — Test AC-05 with Tab and Enter. Check that the skip link becomes visible, moves focus into the main content, and lets the next Tab reach a content link.
2. `site/assets/language.js` — Test all six language transitions from `#equipment-desk` after scrolling. Desktop project cards can share the same vertical position, so viewport detection alone cannot distinguish them.
3. `site/source/content.json` — Correct the Equipment Desk stock claim in all three languages. SIS-06 accepts quantity tokens `1`–`4` and checks whether the desk is open. Confirm the stated personal learning goal with the author.
4. `site/source/build.py` — Check that all locales have identical translation keys, then regenerate and compare all four HTML files with the committed versions. Template substitution can overlook extra keys.
5. `site/README.md` — Verify the release against its upload list and scan those files for credentials or trackers. The repository also contains generator inputs and contributor instructions outside the documented public release.
```

### My evaluation

Accepted explicit anchor priority, translation-key verification and checking the upload manifest. Reviewed the original decision rules against SIS-06. The original advice to add project screenshots was declined to keep the content focused on a functioning demonstration.

## Reflection drafting

The user asked Codex to write the 400–600 word post-launch reflection for section 10. Codex drafted the English text in report.md based on the recorded prototype review and the launch conversation. The author later described a classmate testing three tasks during development and giving feedback before launch. Codex revised sections 7.4 and 10 using that account.

Launch verification follow-up (9 December 2026). After the author supplied the checker output, Codex checked the live InfinityFree pages, saved browser screenshots and updated the test and release records in report sections 6, 7 and 9.
