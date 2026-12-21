import json
import pathlib
import subprocess
import sys
import unittest

SCRIPT = pathlib.Path(__file__).with_name('journal-count.py')

class Cases(unittest.TestCase):
    def check(self, args, data, expected):
        result = subprocess.run([sys.executable, SCRIPT, *args], input=data,
                                capture_output=True, text=True)
        if expected is None:
            self.assertNotEqual(result.returncode, 0)
        else:
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout.strip(), expected)

    def test_regression(self):
        self.check([], '{"_SYSTEMD_UNIT":"user@1000.service","_SYSTEMD_USER_UNIT":"pipewire.service"}\n'
                       '{"_SYSTEMD_UNIT":"user@1000.service","_SYSTEMD_USER_UNIT":"dbus.service"}',
                   '1 pipewire.service\n1 dbus.service')

    def test_help(self):
        for flag in ("-h", "--help"):
            with self.subTest(flag=flag):
                result = subprocess.run(
                    [sys.executable, SCRIPT, flag], input="invalid input",
                    capture_output=True, text=True, timeout=5,
                )
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIn(f"Usage: python3 {SCRIPT.name}", result.stdout)
                self.assertIn("Example:", result.stdout)
                self.assertEqual(result.stderr, "")

    def test_input_boundaries(self):
        self.check([], '{"SYSLOG_IDENTIFIER":"a\\nb"}', '1 a\\nb')
        self.check([], '{"SYSLOG_IDENTIFIER":"a\\\\nb"}', '1 a\\\\nb')

    def test_json_lines(self):
        args = ['--jsonl']
        result = subprocess.run(
            [sys.executable, SCRIPT, *args], input='{"SYSLOG_IDENTIFIER":"a\\nb"}',
            capture_output=True, text=True, timeout=5,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        rows = [json.loads(line) for line in result.stdout.splitlines()]
        expected = [{'identifier': 'a\nb', 'count': 1}]
        self.assertEqual(rows, expected)

    def test_examples(self):
        self.check([], '{}', '1 (unknown)')
        self.check([], 'bad', None)

if __name__ == '__main__':
    unittest.main()
