import time

from run_agent import AIAgent


class ErrorWithRetryAfter(Exception):
    retry_after = 6.0


class ErrorWithQuotaResetDelay(Exception):
    pass


def test_extract_api_error_context_uses_direct_retry_after_attribute():
    before = time.time()
    context = AIAgent._extract_api_error_context(ErrorWithRetryAfter("rate limited"))
    after = time.time()

    assert "reset_at" in context
    assert before + 6.0 <= context["reset_at"] <= after + 6.0
    assert context["message"] == "rate limited"


def test_extract_api_error_context_parses_quota_reset_delay_message():
    before = time.time()
    context = AIAgent._extract_api_error_context(
        ErrorWithQuotaResetDelay('RESOURCE_EXHAUSTED quotaResetDelay: "1500ms"')
    )
    after = time.time()

    assert "reset_at" in context
    assert before + 1.5 <= context["reset_at"] <= after + 1.5


def test_extract_api_error_context_parses_google_reset_after_message():
    before = time.time()
    context = AIAgent._extract_api_error_context(
        ErrorWithQuotaResetDelay("Your quota will reset after 11s.")
    )
    after = time.time()

    assert "reset_at" in context
    assert before + 11.0 <= context["reset_at"] <= after + 11.0
