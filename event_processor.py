import argparse
import json
import sys
from parser import parse_line
from session import SessionManager
from suspicious import detect_suspicious

def main():
    parser = argparse.ArgumentParser(description="Event Processor CLI")
    parser.add_argument("--input", required=True, help="Input log file")
    parser.add_argument("--fail-threshold", type=int, default=3, help="Failure threshold")
    parser.add_argument("--output", required=True, help="Output JSON file")
    args = parser.parse_args()

    sessions = SessionManager()
    malformed_count = 0

    with open(args.input, "r") as f:
        for line in f:
            event = parse_line(line.strip())
            if event is None:
                malformed_count += 1
                continue
            sessions.add_event(event)

    summaries = sessions.summarize()
    suspicious = detect_suspicious(summaries, args.fail_threshold)

    # Write JSON output
    with open(args.output, "w") as out:
        json.dump({"sessions": summaries, "suspicious": suspicious}, out, indent=2)

    # Human-readable summary
    print(f"Total sessions: {len(summaries)}")
    print(f"Suspicious sessions: {len(suspicious)}")
    print(f"Malformed lines: {malformed_count}")

if __name__ == "__main__":
    sys.exit(main())
