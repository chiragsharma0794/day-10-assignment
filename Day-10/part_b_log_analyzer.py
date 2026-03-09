from collections import Counter, defaultdict


logs = [
    "2026-03-06 10:00:00,123 - INFO - auth - User login successful",
    "2026-03-06 10:01:00,456 - ERROR - payment - Payment failed",
    "2026-03-06 10:02:00,789 - WARNING - inventory - Low stock alert",
    "2026-03-06 10:03:00,111 - ERROR - payment - Payment failed",
    "2026-03-06 10:04:00,222 - INFO - search - Search completed",
    "2026-03-06 10:05:00,333 - CRITICAL - server - Server crashed",
    "2026-03-06 10:06:00,444 - ERROR - auth - Invalid password",
    "2026-03-06 10:07:00,555 - INFO - inventory - Stock updated",
    "2026-03-06 10:08:00,666 - WARNING - payment - Slow transaction",
    "2026-03-06 10:09:00,777 - ERROR - payment - Payment failed",
    "2026-03-06 10:10:00,888 - INFO - auth - User logout successful",
    "2026-03-06 10:11:00,999 - ERROR - inventory - Stock sync failed"
]


def parse_log_line(line: str) -> dict:
    """Parse one simulated log line into a dictionary."""
    parts = line.split(" - ", 3)
    if len(parts) != 4:
        return {}

    return {
        "timestamp": parts[0],
        "level": parts[1],
        "module": parts[2],
        "message": parts[3]
    }


def analyze_logs(log_lines: list[str]) -> dict:
    """Analyze logs using Counter and defaultdict."""
    parsed_logs = []
    error_messages = Counter()
    module_counts = Counter()
    level_distribution = Counter()
    errors_by_module = defaultdict(list)

    for line in log_lines:
        entry = parse_log_line(line)
        if not entry:
            continue

        parsed_logs.append(entry)

        level = entry.get("level", "")
        module = entry.get("module", "unknown")
        message = entry.get("message", "")

        module_counts[module] += 1
        level_distribution[level] += 1

        if level in {"ERROR", "CRITICAL"}:
            error_messages[message] += 1
            errors_by_module[module].append(message)

    total_entries = len(parsed_logs)
    total_errors = sum(1 for entry in parsed_logs if entry.get("level") in {"ERROR", "CRITICAL"})
    error_rate = round((total_errors / total_entries) * 100, 2) if total_entries else 0.0

    summary = {
        "total_entries": total_entries,
        "error_rate": error_rate,
        "top_errors": error_messages.most_common(3),
        "busiest_module": module_counts.most_common(1)[0][0] if module_counts else None,
        "most_active_modules": module_counts.most_common(),
        "level_distribution": dict(level_distribution),
        "errors_by_module": dict(errors_by_module),
        "parsed_logs": parsed_logs
    }

    return summary


if __name__ == "__main__":
    result = analyze_logs(logs)

    print("Parsed logs:")
    for item in result["parsed_logs"]:
        print(item)

    print()
    print("Top errors:")
    print(result["top_errors"])

    print()
    print("Most active modules:")
    print(result["most_active_modules"])

    print()
    print("Level distribution:")
    print(result["level_distribution"])

    print()
    print("Errors grouped by module:")
    print(result["errors_by_module"])

    print()
    print("Summary:")
    print({
        "total_entries": result["total_entries"],
        "error_rate": result["error_rate"],
        "top_errors": result["top_errors"],
        "busiest_module": result["busiest_module"]
    })

    print()
    print("Logging note:")
    print("In a real application, Python logging format is configured using logging.basicConfig or custom handlers.")