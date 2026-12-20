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

    def test_examples(self):
        self.check([], '{}', '1 (unknown)')
        self.check([], 'bad', None)

if __name__ == '__main__':
    unittest.main()
