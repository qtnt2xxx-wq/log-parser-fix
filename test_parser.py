import unittest
from parser import parse_log_line

class TestLogParser(unittest.TestCase):
    def test_parser(self):
        line = "2023-10-27 10:00:00 - INFO - System started"
        result = parse_log_line(line)
        self.assertEqual(result['level'], 'INFO')
        self.assertEqual(result['message'], 'System started')

if __name__ == "__main__":
    unittest.main()
