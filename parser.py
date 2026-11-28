import re

def parse_log_line(line):
    pattern = r'(?P<timestamp>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) - (?P<level>\w+) - (?P<message>.*)'
    match = re.match(pattern, line)
    if match:
        return match.groupdict()
    return None
