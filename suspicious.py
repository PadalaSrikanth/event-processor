def detect_suspicious(summaries, fail_threshold):
    suspicious = []
    for s in summaries:
        fails = sum(1 for e in s["events"] if e == "AUTH_FAIL")
        success = "AUTH_SUCCESS" in s["events"]
        if fails > fail_threshold and success:
            suspicious.append({"session": s["session"], "reason": "Too many failures before success"})
        if len(s["ips"]) > 1 and fails > 0:
            suspicious.append({"session": s["session"], "reason": "Failures from multiple IPs"})
    return suspicious
