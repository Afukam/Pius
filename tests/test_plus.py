import unittest
from unittest.mock import patch, Mock
import argparse
import Plus


class TargetValidationTests(unittest.TestCase):
    def test_accepts_private_and_loopback(self):
        self.assertEqual(Plus.validate_target("192.168.10.2"), "192.168.10.2")
        self.assertEqual(Plus.validate_target("127.0.0.1"), "127.0.0.1")

    def test_rejects_public_ip_and_hostname(self):
        with self.assertRaises(argparse.ArgumentTypeError):
            Plus.validate_target("8.8.8.8")
        with self.assertRaises(argparse.ArgumentTypeError):
            Plus.validate_target("example.com")


class NmapExecutionTests(unittest.TestCase):
    @patch("Plus.shutil.which", return_value="/usr/bin/nmap")
    @patch("Plus.subprocess.run")
    def test_runs_without_shell_and_returns_exit_code(self, run, which):
        run.return_value = Mock(returncode=0)
        self.assertEqual(Plus.run_nmap("192.168.10.2", "service"), 0)
        args, kwargs = run.call_args
        self.assertIsInstance(args[0], list)
        self.assertFalse(kwargs.get("shell", False))
        self.assertIn("192.168.10.2", args[0])

    @patch("Plus.shutil.which", return_value=None)
    def test_missing_nmap_returns_127(self, which):
        self.assertEqual(Plus.run_nmap("127.0.0.1"), 127)


if __name__ == "__main__":
    unittest.main()
