from suspicious import detect_suspicious

def test_too_many_failures_before_success():
    summaries = [{
        "session": "ab12",
        "events": ["AUTH_FAIL", "AUTH_FAIL", "AUTH_FAIL", "AUTH_SUCCESS"],
        "ips": ["10.0.0.1"],
    }]
    suspicious = detect_suspicious(summaries, fail_threshold=2)
    assert suspicious[0]["reason"] == "Too many failures before success"

def test_failures_from_multiple_ips():
    summaries = [{
        "session": "xy77",
        "events": ["AUTH_FAIL", "AUTH_FAIL"],
        "ips": ["10.0.0.1", "10.0.0.2"],
    }]
    suspicious = detect_suspicious(summaries, fail_threshold=3)
    assert suspicious[0]["reason"] == "Failures from multiple IPs"

def test_no_suspicious_activity():
    summaries = [{
        "session": "ok01",
        "events": ["AUTH_SUCCESS"],
        "ips": ["10.0.0.1"],
    }]
    suspicious = detect_suspicious(summaries, fail_threshold=3)
    assert suspicious == []
