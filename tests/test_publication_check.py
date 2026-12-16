import unittest
from agent_toolkit.publication_check import restricted_path, has_secret_pattern

class PublicationTests(unittest.TestCase):
    def test_restricted_paths(self):
        for path in (".env", "sub/.env.local", "private/a.txt", "sample.pem", "credentials.json"):
            self.assertTrue(restricted_path(path))

    def test_public_paths(self):
        for path in (".env.example", "README.md", "agent_toolkit/plan.py"):
            self.assertFalse(restricted_path(path))

    def test_pattern(self):
        sample = b"gh" + b"p_" + b"x" * 30
        self.assertTrue(has_secret_pattern(sample))
        self.assertFalse(has_secret_pattern(b"fictional sample text"))
