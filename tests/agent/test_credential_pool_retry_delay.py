import pytest

from agent.credential_pool import _extract_retry_delay_seconds


@pytest.mark.parametrize(
    ("message", "expected"),
    [
        ('quotaResetDelay: "1500ms"', 1.5),
        ("Retry after 6s", 6.0),
        ("Your quota will reset after 11s.", 11.0),
    ],
)
def test_extract_retry_delay_seconds_parses_google_quota_messages(message, expected):
    assert _extract_retry_delay_seconds(message) == expected
