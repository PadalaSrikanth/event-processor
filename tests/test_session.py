import pytest
from session import SessionManager

def test_add_event_and_summarize_success():
    sm = SessionManager()
    sm.add_event({"timestamp": "2026-04-20T10:01:03Z", "sess": "ab12", "EVENT": "AUTH_FAIL", "ip": "10.0.0.1"})
    sm.add_event({"timestamp": "2026-04-20T10:03:55Z", "sess": "ab12", "EVENT": "AUTH_SUCCESS", "user": "jdoe"})

    summaries = sm.summarize()
    assert len(summaries) == 1
    s = summaries[0]
    assert s["session"] == "ab12"
    assert s["outcome"] == "SUCCESS"
    assert "jdoe" in s["users"]
    assert "10.0.0.1" in s["ips"]
    assert s["first_ts"] == "2026-04-20T10:01:03Z"
    assert s["last_ts"] == "2026-04-20T10:03:55Z"

def test_session_without_success():
    sm = SessionManager()
    sm.add_event({"timestamp": "2026-04-20T10:15:22Z", "sess": "xy77", "EVENT": "AUTH_FAIL"})
    summaries = sm.summarize()
    assert summaries[0]["outcome"] == "FAILED"
