import unittest
from main import analyze


class Tests(unittest.TestCase):
    def test_safe(self):
        self.assertEqual(analyze("raise Exception()\nimport os")["standard"], {"os":[2]})

    def test_nested(self):
        self.assertEqual(analyze("def f():\n import xyz.foo")["candidates"], {"xyz":[2]})

    def test_syntax(self):
        self.assertRaises(ValueError, analyze, "import")
