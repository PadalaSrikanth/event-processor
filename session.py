from collections import defaultdict

class SessionManager:
    def __init__(self):
        self.sessions = defaultdict(list)

    def add_event(self, event):
        sess_id = event.get("sess")
        if not sess_id:
            return
        self.sessions[sess_id].append(event)

    def summarize(self):
        summaries = []
        for sess_id, events in self.sessions.items():
            timestamps = [e["timestamp"] for e in events]
            users = {e.get("user") for e in events if "user" in e}
            ips = {e.get("ip") for e in events if "ip" in e}
            outcomes = [e.get("EVENT") for e in events if "EVENT" in e]

            final_outcome = "INCOMPLETE"
            if "AUTH_SUCCESS" in outcomes:
                final_outcome = "SUCCESS"
            elif "AUTH_FAIL" in outcomes:
                final_outcome = "FAILED"

            summaries.append({
                "session": sess_id,
                "first_ts": min(timestamps),
                "last_ts": max(timestamps),
                "users": list(users),
                "ips": list(ips),
                "outcome": final_outcome,
                "events": outcomes
            })
        return summaries
