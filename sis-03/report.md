# SIS #03 — Report: Smart Campus Room Availability Checker

 
## 1. Setup and reuse

| Item                    | Value                                       |
|-------------------------|---------------------------------------------|
| Coding assistant (tool) | Codex |
| Coding assistant model  | not displayed                               |
| Bolt.new model          | not displayed                               |
| Bolt project link       | https://smart-campus-room-av-yexv.bolt.host |
| Language                | Python                                      |
| Path                    | A                                           |
| Python v1 from          | week-05                                     |
| Web v1 from             | week-06                                     |

The archived Week 05 report identifies Gemini 3.6 Flash as the original Python assistant. The original files and Week 06 v1 screenshot were copied unchanged. The final page starts from that export. The Python suite starts from the eighteen Week 05 tests.

## 2. Baseline — before any new AI exchange

*The worked cases below show the expected results from the rules.*

### 2.1 Scope in my own words

**Scope:** A student selects a room and enters a start and end time to see whether the room is free. The Python function and the page use the same rules. The page uses fictional bookings and only checks availability. Creating reservations, signing in, taking payments and connecting to a backend, database or external API are outside the scope.

### 2.2 The acceptance criteria in my own words

| AC | In my own words |
| --- | --- |
| AC1 | Enter start and end as whole minutes after midnight. Start must be later than the current minute and earlier than end. Both times must fit within the day, with 1440 allowed as the end. |
| AC2 | A request can last up to 120 minutes. Exactly two hours is allowed. |
| AC3 | A blocked room is unavailable for every time slot. |
| AC4 | Check every existing booking for the selected room. Two bookings can meet at the same minute because the first booking ends just as the next one starts. Any shared time makes the room unavailable. |
| AC5 | Show a clear Available or Unavailable result. Running a check must leave the existing bookings unchanged. |
| AC6 | Explain which input needs fixing and why. On a phone, the student should be able to enter both times, run the check and read the result. |

### 2.3 Likely failure points

| # | Failure point | AC | How I will check it |
| --- | --- | --- | --- |
| 1 | The overlap check might reject a slot that starts exactly when another booking ends. | AC4 | With a booking from 600 to 660, compare requests 660–720 and 659–720. Only the second shares a minute. |
| 2 | The duration check might reject exactly two hours. | AC2 | In a free room, compare 720–840 with 720–841. Expect Available for 120 minutes and Unavailable for 121. |

### 2.4 The contract

`can_book(start, end, now, blocked, existing)`

| Parameter | Meaning | Type and allowed values |
| --- | --- | --- |
| `start` | First minute of the requested slot | Integer from 0 to 1439. A valid request needs start > now. |
| `end` | Minute when the requested slot ends | Integer from 1 to 1440. A valid request needs end > start and end − start ≤ 120. |
| `now` | Current minute on the same day | Integer from 0 to 1439, assumed valid. |
| `blocked` | Whether the selected room is closed to all requests | Boolean. True means the room is blocked. |
| `existing` | Bookings already recorded for this room | List of (start, end) integer pairs. Each pair includes its start and excludes its end. An empty list means the room has no bookings. |
| returns | Whether the requested slot is available | Boolean. True only if AC1–AC4 all pass, otherwise False. The call preserves the supplied bookings. |

### 2.5 Initial assumptions and manual checks

**Assumptions:**

1. All times refer to the same day. Minute 1440 marks the end of that day.
2. The caller supplies a valid current minute and valid existing intervals for the selected room. The list may be empty.

**Checked manually:**

- With now = 540, an open room and an existing booking of 600–660, a request for 660–720 starts at the first free minute and lasts 60 minutes. Its expected result is Available. Moving the start to 659 creates one minute of overlap, so the expected result becomes Unavailable.
- With the same setup, 720–840 lasts exactly 120 minutes and starts after the booking ends. Its expected result is Available. Moving the end to 841 gives 121 minutes, so the expected result becomes Unavailable.

## 3. Python v1 review

| Branch in v1 (quoted) | AC | Satisfies it? | Why |
| --- | --- | --- | --- |
| `if blocked:` | AC3 | Yes | Every blocked request exits before any time checks. |
| `if not (0 <= start < end <= 1440 and start > now):` | AC1 | Partly | Bounds and order work for whole minutes. The actual call with start 660.5 returned True. |
| `if (end - start) > 120:` | AC2 | Yes | 120 passes this check and 121 fails. |
| `for e_start, e_end in existing:` | AC4 | Yes | The loop checks each supplied interval until a conflict is found. |
| `if max(start, e_start) < min(end, e_end):` | AC4 | Yes | Touching endpoints produce equality. A positive intersection returns False. |
| `return True` | AC5 | Yes | The success path returns a boolean without modifying any input. |

## 4. Prototype v1 in Bolt.new

**Prompt as sent:**

~~~~text
Build a small responsive Smart Campus Room Availability Checker. Requirements: AC1: Accept a candidate interval only when 0 ≤ start < end ≤ 1440 and start is after the supplied current time. AC2: Reject a booking longer than 120 minutes. AC3: Reject the request when the selected room is blocked. AC4: Reject any interval that overlaps an existing booking; touching endpoints are allowed. AC5: Show a clear Available / Unavailable decision without changing the existing booking data. AC6: The page remains usable at desktop and narrow/mobile width and gives understandable validation feedback. Use fictional sample data only. Keep the implementation simple and within one-page scope. Do not add authentication, backend services, analytics, or unrelated features. After building, briefly list the main files/components you created.
~~~~

| Generated file or component | Path | Its role |
| --- | --- | --- |
| App | src/App.tsx | Coordinates room selection, the clock, candidate times and the result. |
| Controls | src/components/Controls.tsx | Provides the range slider and native time fields. |
| ResultPanel | src/components/ResultPanel.tsx | Renders the decision and individual validation messages. |
| Rules | src/utils.ts | Checks the selected room and collects violations. |

**What v1 does:** The exported page displays a fictional schedule, checks a selected interval and shows the outcome. The two native time fields cannot express an end at 24:00. The component names above were verified against the exported tree.

## 5. Test cases — executed on both artifacts

| Case | Name | Input | Expected | Python v1 | Python final | Page v1 | Page final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| T1 | Touching | 660–720 | Available | True | True | Available | Available |
| T2 | Overlap | 630–690 | Unavailable | False | False | Unavailable | Unavailable |
| T3 | Blocked | 660–720, blocked | Unavailable | False | False | Unavailable | Unavailable |
| T4 | Exactly 120 min | 720–840 | Available | True | True | Available | Available |
| T5 | 121 min | 720–841 | Unavailable | False | False | Unavailable | Unavailable |
| T6 | Starts now | 540–570 | Unavailable | False | False | Unavailable | Unavailable |
| T7 | Reversed | 720–660 | Unavailable | False | False | Unavailable | Unavailable |
| T8 | Ends at midnight | 1380–1440 | Available | True | True | Not testable | Available |
| T9 | Past midnight | 1380–1441 | Unavailable | False | False | Not testable | Unavailable |
| T10 | Second booking | 720–780, existing (600–660), (700–760) | Unavailable | False | False | Not testable | Unavailable |
| T11 | Same check twice | 660–720, twice | Available | True | True | Available | Available |
| T12 | Narrow screen | T1 at ~375 px wide | Available | n/a | n/a | Available | Available |

Both pages were run in Chrome. T12 used a 375 × 812 viewport. The original rooms contain extra sample bookings. T4 and T5 used Engineering Hall. The original page cannot enter T8 or T9 and has no matching T10 fixture. T11 records the second click.

Separate component check: the actual time converters, availability functions and React result panels were executed for T1–T11 with the specified fixture. Both panels rendered, in order, Available, Unavailable, Unavailable, Available, Unavailable, Unavailable, Unavailable, Available, Unavailable, Unavailable, Available. This test supplied the times directly, so the original native input limitation is visible only at the form boundary.

## 6. Traceability

| AC | Implementation / file | Test input | Expected | v1 actual | Final actual |
| --- | --- | --- | --- | --- | --- |
| AC1 | booking.py; src/utils.ts; Controls.tsx | T6–T9; fractional start | Reject now, reversed, past midnight and fractions. Allow end at 1440. | Python passes T6–T9 but accepts 660.5. Native end input excludes midnight. | Python passes all five. Final parser accepts 24:00 and rejects 24:01. |
| AC2 | booking.py; src/utils.ts | T4, T5 | Accept 120; reject 121. | Python and result panel match. | Python and result panel match. |
| AC3 | booking.py; src/utils.ts | T3 | Reject blocked room. | False; panel Unavailable. | False; panel Unavailable. |
| AC4 | booking.py; src/utils.ts | T1, T2, T10 | Allow touching; reject both conflicts. | True, False, False; panel matched. | True, False, False; panel matched. |
| AC5 | booking.py; ResultPanel.tsx | T11 and immutability tests | Same answer twice; preserve input. | Second Python call True; panel Available. | Second call True; mutation tests green. |
| AC6 | Controls.tsx; ResultPanel.tsx | T9, T12 | Explain invalid end; fit 375 px. | Native end control excludes 24:01. | Specific end-time feedback. See section 5 for phone verification. |

## 7. Issue log

| # | Issue | Reproduction | Priority | Prompt / change | Retest result |
| --- | --- | --- | --- | --- | --- |
| 1 | End field cannot represent midnight | T8: try to express 23:00–24:00 in the native end field. | High | B4 requested a midnight end and clear rejection of 24:01. The final end field accepts HH:MM and the parser recognizes the 24:00 endpoint. | The final panel rendered Available for T8 and Unavailable for T9. |
| 2 | Fractional candidate minutes pass v1; a string end raises TypeError | AC1: call with 660.5–720 or 660–"720". | High | B4 requested integer-only candidate minutes and regression tests. Both candidate types are now checked before comparisons. | The Python suite passes the added type tests. |

**Before / after:** The target captures for issue 1 are `evidence/before-1.png` and `evidence/after-1.png`. Chrome captured both end fields.

Additional Safari captures show the original [23:00–23:59 result](evidence/safari/before-1.jpg), the repaired [23:00–24:00 result](evidence/safari/after-1.jpg), and the [11:00–12:00 result at 375 CSS pixels](evidence/safari/final-narrow.jpg). The third image includes the desktop Safari window around the narrow page. The twelve-case browser table above records the Chrome run.

## 8. Critique decisions

| # | AI claim or recommendation | How I verified it | Decision | Reason (AC or case) |
| --- | --- | --- | --- | --- |
| 1 | Python v1 accepts fractional minutes. | Ran 660.5–720 with now 540 and a 600–660 booking. v1 returned True. | accept | AC1 requires whole minutes; the repaired function rejects the candidate. |
| 2 | Provide an explicit way to select 24:00. | Inspected the native end field and ran both midnight boundaries through the final parser and panel. | modify | Use one labelled text end field for both T8 and T9. It can also explain malformed entries. |
| 3 | Keep endpoints that only touch available. | Checked T1 against T2; both Python versions returned True then False. | accept | Strict overlap allows a new slot to start exactly when the previous one ends. |

## 9. Coding-agent analysis

### 9.1 The loop

| Step | What happened in this assignment |
| --- | --- |
| User goal | Prepare an instructor reference for both implementations. |
| Model / plan | Reuse both original artifacts and check boundary behaviour. |
| Tool call | Ran can_book on fractional and string candidate inputs. |
| Observation | v1 accepted the fraction and raised TypeError on the string. |
| Next step | Repair the input guard and rerun the Python suite. |
| Human review | The requester authorized an instructor example. Independent human acceptance of the repairs is unrecorded. |

### 9.2 Context, tools and permissions

| Tool | Context it used | Tools or permissions | Observed or assumed |
| --- | --- | --- | --- |
| Codex | Local Git checkout and Python sources | Local read, write and test execution | Observed |
| GitHub connector | Target repository and branch | Branch creation returned HTTP 403 | Observed |
| Bolt.new | Historical prompt and fictional room data | Its internal generation steps were not recorded | Assumed |

### 9.3 Checkpoint and dependability

**Safety checkpoint:** Before running the exported project, the assistant inspected its package scripts, dependencies and source. It kept the originals separate from the working copy and built temporary copies outside the submission folders.

**Reliability, security, responsibility:** A successful build establishes that the app compiles. The fixed cases exercise booking decisions, while a browser run also exercises field constraints and the responsive layout. Keeping the prototype local limits what it can access. The person publishing the work still needs to verify its screenshots, review its declared limitations and decide whether the evidence supports its claims.

## 10. Reflection

Instructor example. The Python function and the Bolt page exposed different mistakes. A fractional start passed the original Python checks because the comparisons also work on decimal numbers. A small test reproduced the mistake without any setup beyond the existing booking. The page had a different usability problem. Its rules could accept an interval ending at minute 1440, but its native time field stopped at 23:59. Testing the rules alone would have missed that gap.

The review suggested giving midnight an explicit control. The repair used one labelled end field so the same control could explain an invalid entry such as 24:01. The original export also listed an unused backend client. Removing it reduced the dependencies required by a local demonstration. Before publishing, a reviewer should check what the build scripts execute and confirm the layout on a phone. The next improvement would be a keyboard-only check of the end field, the submit button and the result message.

## 11. Appendix A — AI exchanges

The Week 05 plan response and the original Python file survive. A complete Python generation chat was unavailable. The Generate exchange below is the archived Bolt exchange.

### B1

- **Tool:** Gemini
- **Model:** Gemini 3.6 Flash
- **Date:** 2026-10-06
- **Stage:** Plan
- **Source:** week-05

**Prompt:**

Original prompt not available. The archived Week 05 report preserves the plan response below.

**Response:**

~~~~text
### Implementation Plan for `can_book`

#### 1. Explicit Assumptions

* **Time Scale & Types:** All time values (`start`, `end`, `now`) are integers representing minutes since midnight ($0$ to $1440$).
* **Data Structures:** `existing` is a sequence (list or tuple) containing valid `(e_start, e_end)` integer tuples for active bookings. `blocked` is a boolean.
* **Mutability:** The function must not modify input data structures (e.g., `existing`).

---

#### 2. Ordered Logic Checks

1. **AC3 Check (Block State):**
* If `blocked` is `True`, immediately return `False`.


2. **AC1 Check (Valid Time Range & Future Booking):**
* Check bounds: $0 \le \text{start} < \text{end} \le 1440$.
* Check start time relative to current time: $\text{start} > \text{now}$.
* If any of these fail, return `False`.


3. **AC2 Check (Duration Limit):**
* Check duration: $(\text{end} - \text{start}) \le 120$.
* If exceeded, return `False`.


4. **AC4 Check (Overlap Detection):**
* Iterate through each `(e_start, e_end)` in `existing`.
* Overlap exists if $\max(\text{start}, \text{e\_start}) < \min(\text{end}, \text{e\_end})$.
* If an overlap is found, return `False`.


5. **AC5 Check (Success):**
* If all previous checks pass without returning, return `True`.



---

#### 3. Boundary Test Cases

| Case ID | Scenario / Boundary | Inputs (`start`, `end`, `now`, `blocked`, `existing`) | Expected | Target Vulnerability |
| --- | --- | --- | --- | --- |
| **B1** | Immediate start after `now` | `start=601`, `end=660`, `now=600`, `False`, `[]` | `True` | Checks if strict inequality $\text{start} > \text{now}$ is enforced vs. $\ge$. |
| **B2** | Same-minute booking | `start=600`, `end=660`, `now=600`, `False`, `[]` | `False` | Catching invalid `start == now` attempts. |
| **B3** | Maximum allowed duration | `start=100`, `end=220`, `now=0`, `False`, `[]` | `True` | Boundary condition $(\text{end} - \text{start}) = 120$. |
| **B4** | Exceeding duration by 1 min | `start=100`, `end=221`, `now=0`, `False`, `[]` | `False` | Over-duration handling ($121$ minutes). |
| **B5** | End of day limit | `start=1320`, `end=1440`, `now=1200`, `False`, `[]` | `True` | Validating maximum possible boundary ($\text{end} = 1440$). |
| **B6** | Out of bounds end time | `start=1330`, `end=1441`, `now=1200`, `False`, `[]` | `False` | Validating boundary upper limit ($\text{end} > 1440$). |
| **B7** | Endpoint touching (Before) | New: `(500, 600)`, Existing: `[(600, 700)]` | `True` | Validating that touching endpoints ($\text{end} = \text{e\_start}$) do not count as overlap. |
| **B8** | Endpoint touching (After) | New: `(700, 800)`, Existing: `[(600, 700)]` | `True` | Validating that touching endpoints ($\text{start} = \text{e\_end}$) do not count as overlap. |
| **B9** | Partial overlap (1 min) | New: `(599, 660)`, Existing: `[(600, 700)]` | `False` | Off-by-one interval inclusion errors. |
| **B10** | Existing interval inside | New: `(500, 700)`, Existing: `[(550, 650)]` | `False` | Enclosing interval check failures. |
~~~~

### B2

- **Tool:** Bolt.new
- **Model:** not displayed
- **Date:** 2026-10-16
- **Stage:** Generate
- **Source:** week-06

**Prompt:**

~~~~text
Build a small responsive Smart Campus Room Availability Checker. Requirements: AC1: Accept a candidate interval only when 0 ≤ start < end ≤ 1440 and start is after the supplied current time. AC2: Reject a booking longer than 120 minutes. AC3: Reject the request when the selected room is blocked. AC4: Reject any interval that overlaps an existing booking; touching endpoints are allowed. AC5: Show a clear Available / Unavailable decision without changing the existing booking data. AC6: The page remains usable at desktop and narrow/mobile width and gives understandable validation feedback. Use fictional sample data only. Keep the implementation simple and within one-page scope. Do not add authentication, backend services, analytics, or unrelated features. After building, briefly list the main files/components you created.
~~~~

**Response:**

~~~~text
The exported project contains the following files and components:
- src/App.tsx — main application interface.
- src/components/RoomChecker.tsx — room selection and availability-checking interface.
- src/components/Timeline.tsx — visual representation of availability.
- Other files under src/ — supporting components and application logic.
- package.json — project dependencies and scripts.
- index.html — application HTML entry point.
~~~~
 

### B3

- **Tool:** Gemini
- **Model:** not displayed
- **Date:** 2026-12-09
- **Stage:** Critique
- **Source:** this SIS

**Prompt:**

~~~~text
Review the SIS03-work/sis-03/code/original/booking_v1.py function and web/original/ page against AC1–AC6. In a short English response, name three concrete findings or recommendations and a way to verify each. Read only, do not edit. Consider fractional minutes, midnight input, and endpoint overlap.
~~~~

**Response:**

~~~~text
1. **AC1 — Python accepts fractional minutes.** `can_book(660.5, 720, 540, False, [(600, 660)])` returned `True`. Add an integer check for the requested start and end, then rerun this call expecting `False`.
2. **AC1 and AC6 — the page cannot express the end of the day.** The end field uses `type="time"`, whose latest whole-minute value is `23:59`. Give users an explicit way to select `24:00` as the end. Verify that `23:00–24:00` displays `Available` for an open room with no late booking.
3. **AC4 — preserve the strict overlap comparison.** Both implementations allow touching endpoints. Test against a `600–660` booking: `660–720` should be available, while `659–720` should be unavailable. Changing the comparison to reject equality would break the first case.
~~~~

### B4

- **Tool:** Gemini
- **Model:** not displayed
- **Date:** 2026-12-09
- **Stage:** Repair
- **Source:** this SIS

**Prompt:**

~~~~text
Repair only SIS03-work/sis-03/code/booking.py, code/test_booking.py and web/final/. Reject fractional and non-integer Python candidate minutes and add direct boundary, immutability and second-booking tests. In the page support end 24:00 and understandable rejection of 24:01, keep start strict and preserve endpoint overlap. Give the included sample rooms exact fixtures for the twelve cases (open with 600–660, blocked with that booking, and another open room with both 600–660 and 700–760). Keep the original visual design, improve phone-width form usability and associate labels. Remove unused Supabase dependency using /tmp/sis03bir/build/package.json and package-lock.json as the offline-installed versions. No commits. Reply in concise English describing changes and tests you actually ran.
~~~~

**Response:**

~~~~text
The Python checker now rejects fractional and non-integer candidate minutes. All 22 unit tests passed, including checks for a conflict with the second booking and repeated calls that preserve the input list.

The page accepts `24:00` as an end time and explains how to correct `24:01`. The time controls have associated labels and stack on narrow screens. Three sample rooms cover the required booking fixtures. I removed the unused Supabase dependency. TypeScript checking and the production build both passed.
~~~~

## 12. Appendix B — Test output

### 12.1 Your suite

~~~~text
test_blocked_room_is_rejected (test_booking.BookingTests.test_blocked_room_is_rejected) ... ok
test_boolean_is_not_a_minute (test_booking.BookingTests.test_boolean_is_not_a_minute) ... ok
test_candidate_minutes_must_be_integers (test_booking.BookingTests.test_candidate_minutes_must_be_integers) ... ok
test_check_preserves_unsorted_booking_order (test_booking.BookingTests.test_check_preserves_unsorted_booking_order) ... ok
test_empty_existing_bookings (test_booking.BookingTests.test_empty_existing_bookings) ... ok
test_end_after_1440_is_rejected (test_booking.BookingTests.test_end_after_1440_is_rejected) ... ok
test_end_at_1440_is_allowed (test_booking.BookingTests.test_end_at_1440_is_allowed) ... ok
test_end_past_midnight_even_with_short_duration (test_booking.BookingTests.test_end_past_midnight_even_with_short_duration) ... ok
test_exactly_two_hours_is_allowed (test_booking.BookingTests.test_exactly_two_hours_is_allowed) ... ok
test_existing_booking_inside_request_is_rejected (test_booking.BookingTests.test_existing_booking_inside_request_is_rejected) ... ok
test_existing_bookings_are_unchanged (test_booking.BookingTests.test_existing_bookings_are_unchanged) ... ok
test_existing_bookings_unchanged_after_overlap_check (test_booking.BookingTests.test_existing_bookings_unchanged_after_overlap_check) ... ok
test_over_two_hours_is_rejected (test_booking.BookingTests.test_over_two_hours_is_rejected) ... ok
test_partial_overlap_is_rejected (test_booking.BookingTests.test_partial_overlap_is_rejected) ... ok
test_repeated_checks_preserve_existing_bookings (test_booking.BookingTests.test_repeated_checks_preserve_existing_bookings) ... ok
test_request_inside_existing_booking_is_rejected (test_booking.BookingTests.test_request_inside_existing_booking_is_rejected) ... ok
test_reversed_interval_is_rejected (test_booking.BookingTests.test_reversed_interval_is_rejected) ... ok
test_same_interval_as_existing_booking_is_rejected (test_booking.BookingTests.test_same_interval_as_existing_booking_is_rejected) ... ok
test_second_booking_can_block_request (test_booking.BookingTests.test_second_booking_can_block_request) ... ok
test_start_before_clock_with_end_in_future (test_booking.BookingTests.test_start_before_clock_with_end_in_future) ... ok
test_start_before_day_is_rejected (test_booking.BookingTests.test_start_before_day_is_rejected) ... ok
test_start_must_be_after_now_at_day_end (test_booking.BookingTests.test_start_must_be_after_now_at_day_end) ... ok
test_starting_at_now_is_rejected (test_booking.BookingTests.test_starting_at_now_is_rejected) ... ok
test_touching_end_is_allowed (test_booking.BookingTests.test_touching_end_is_allowed) ... ok
test_zero_length_booking_is_rejected (test_booking.BookingTests.test_zero_length_booking_is_rejected) ... ok

----------------------------------------------------------------------
Ran 25 tests in 0.000s

OK
~~~~

### 12.2 Path B only — three faults you planted

Path A uses the supplied mutation checker.

## 13. Remaining limitations and known fails

| Check ID or limitation | Why it stays | What I would do next |
| --- | --- | --- |
| Baseline and reflection | Instructor examples written with AI. The first commit contains the template; the completed example is in the second commit. | Use these examples for teaching. |
| X2, X5 | The Week 05 generation transcript and original plan prompt were unavailable. The preserved Bolt reply also falls below the checker’s 60-word threshold. | Attach the original chat only if recovered. |
| PR | Publication depends on GitHub write access. | Push sis-03 and keep its pull request open. |
