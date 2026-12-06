"""Lab 8 Part E: Week-7 regression tests."""

from pathlib import Path

from assistant_core.models import Message


def test_thesis_registration_returns_110_credit_requirement(service):
    """A thesis question must not return the 135-credit graduation rule."""
    result = service.handle(Message(text="Can I register my thesis with 118 credits?"))

    assert "110" in result.answer
    assert "135" not in result.answer


def test_lost_student_card_does_not_return_unrelated_graduation_rule(service):
    """An unsupported student-card question must not return graduation rules."""
    result = service.handle(Message(text="Where can I replace my lost student card?"))

    assert "135 credits" not in result.answer
    assert "110" not in result.answer
    assert (
        result.intent.value == "unknown"
        or "don't know" in result.answer.lower()
        or "not found" in result.answer.lower()
    )


def test_ui_contains_reminder_to_verify_answer_relevance():
    """The UI must remind users to verify whether an answer is relevant."""
    app_path = Path(__file__).resolve().parents[1] / "ui" / "app.py"
    app_source = app_path.read_text(encoding="utf-8")

    assert "Please verify that this answer addresses your question." in app_source
    assert "incorrect or irrelevant" in app_source
    assert "Training Office" in app_source


def test_intentional_h1_failure():
    assert 1 == 2

