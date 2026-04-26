from parser import parse_line

def test_valid_line():
    line = "2026-04-20T10:01:03Z | sess=ab12 | user=jdoe | ip=10.12.4.7 | EVENT=AUTH_FAIL"
    event = parse_line(line)
    assert event["sess"] == "ab12"
    assert event["user"] == "jdoe"
    assert event["EVENT"] == "AUTH_FAIL"

def test_malformed_line():
    line = "bad line without separators"
    assert parse_line(line) is None
