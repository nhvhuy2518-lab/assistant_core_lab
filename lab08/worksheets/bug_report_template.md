# BUG-<number>: <short title>

**Found by:** <name / team>   **Date:** <date>   **Severity:** blocker / major / minor
**Where:** UI / API / retrieval / AI / data / security

## Steps to reproduce
1.
2.

## Expected

## Actual (paste the exact output or error)

## Evidence
log lines, screenshot, failing test name

## Cause (after investigation)

## Fix (commit / PR link) and regression test name
# BUG-W7-1: Incorrect thesis registration requirement

**Found by:** Minh -- Week 7 **Date:** 22 Nov 2026 **Severity:** major
**Where:** retrieval

## Steps to reproduce

1.  Ask the assistant: "Can I register my thesis with 118 credits?"
2.  Observe the assistant's response.

## Expected

The assistant should explain that thesis registration requires at least
110 accumulated credits and thesis advisor approval.

## Actual (paste the exact output or error)

The assistant returned:

"Based on 'Graduation Requirements': Students must complete at least 135
credits with a minimum GPA of 2.0 to graduate."

This describes graduation requirements instead of thesis registration
requirements.

## Evidence

-   Week 7 usability observation recorded by Minh.
-   Regression test:
    `test_thesis_registration_returns_110_credit_requirement`
-   Initial test result: FAILED because the answer contained 135 credits
    instead of 110.
-   After the fix: PASSED.

## Cause (after investigation)

The original `Handbook.search()` used simple word intersection. Common
words and overlapping keywords caused the graduation rule to be selected
instead of the thesis registration rule.

## Fix (commit / PR link) and regression test name

Improved keyword normalization, removed common irrelevant words, and
improved handbook rule matching in `src/assistant_core/knowledge.py`.

Regression test:
`test_thesis_registration_returns_110_credit_requirement`

Commit / PR link: Pending

------------------------------------------------------------------------

# BUG-W7-2: Irrelevant answer for lost student card question

**Found by:** Minh -- Week 7 **Date:** 22 Nov 2026 **Severity:** major
**Where:** retrieval

## Steps to reproduce

1.  Ask the assistant: "Where can I replace my lost student card?"
2.  Observe the assistant's response.

## Expected

The assistant should provide the responsible office or clearly indicate
that the information is unavailable.

## Actual (paste the exact output or error)

During Week 7 usability testing, the assistant returned graduation
requirement information unrelated to the lost student card question. The
exact response was not included in the Week 7 observation notes.

## Evidence

-   Week 7 usability observation recorded by Minh.
-   Regression test:
    `test_lost_student_card_does_not_return_unrelated_graduation_rule`
-   Current regression test result: PASSED.

## Cause (after investigation)

The Week 7 observation indicates that an unrelated handbook answer was
displayed. The exact historical cause has not been independently
reproduced from the current code.

## Fix (commit / PR link) and regression test name

The current implementation returns an UNKNOWN response when no relevant
handbook rule is found. This behavior is verified by the regression
test; no separate code change for this issue is claimed in Lab 8.

Regression test:
`test_lost_student_card_does_not_return_unrelated_graduation_rule`

Commit / PR link: Pending

------------------------------------------------------------------------

# BUG-W7-3: Missing answer relevance reminder in UI

**Found by:** Minh -- Week 7 **Date:** 22 Nov 2026 **Severity:** minor
**Where:** UI

## Steps to reproduce

1.  Ask a question through the assistant UI.
2.  Observe the displayed assistant answer.
3.  Check whether the interface reminds users to verify answer
    relevance.

## Expected

The UI should display a visible reminder encouraging users to verify
answers and report incorrect or irrelevant information.

## Actual (paste the exact output or error)

During Week 7 testing, the UI did not prominently remind users to verify
whether the assistant's answer addressed their question.

## Evidence

-   Week 7 usability observation recorded by Minh.
-   Regression test:
    `test_ui_contains_reminder_to_verify_answer_relevance`
-   Current regression test result: PASSED.
-   The reminder is currently present in `ui/app.py`.

## Cause (after investigation)

The Week 7 observation identifies a usability gap: users were not
clearly prompted to verify answer relevance. The exact historical UI
implementation state is described in the Week 7 notes.

## Fix (commit / PR link) and regression test name

A visible reminder is present below assistant answers, encouraging users
to verify information, use feedback buttons, or contact the Training
Office. This was recorded as the Week 7 UI change and is now protected
by a regression test.

Regression test: `test_ui_contains_reminder_to_verify_answer_relevance`

Commit / PR link: Pending
