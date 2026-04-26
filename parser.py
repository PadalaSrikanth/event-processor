import datetime

def parse_line(line):
    try:
        parts = [p.strip() for p in line.split("|")]
        timestamp = parts[0]
        data = {"timestamp": timestamp}
        for kv in parts[1:]:
            if "=" in kv:
                k, v = kv.split("=", 1)
                data[k.strip()] = v.strip()
        return data
    except Exception as e:
        print(f"Malformed line: {line} ({e})")
        return None
