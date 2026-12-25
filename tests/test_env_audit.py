import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import env_audit


class EnvAuditTests(unittest.TestCase):
    def test_parse_env(self):
        text = """
# comment
DATABASE_URL=postgres://localhost/db
export SECRET_KEY="abc123"
EMPTY=
QUOTED='single'
NO_EQUALS
"""
        self.assertEqual(
            env_audit.parse_env(text),
            {
                "DATABASE_URL": "postgres://localhost/db",
                "SECRET_KEY": "abc123",
                "EMPTY": "",
                "QUOTED": "single",
            },
        )

    def test_audit_lists_missing_extra_and_empty(self):
        template = {"A": "1", "B": "2", "C": ""}
        env = {"A": "1", "C": "", "D": "4"}
        missing, extra, empty = env_audit.audit(template, env)
        self.assertEqual(missing, ["B"])
        self.assertEqual(extra, ["D"])
        self.assertEqual(empty, ["C"])

    def test_cli_exit_code(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            example = tmp_path / ".env.example"
            env = tmp_path / ".env"
            example.write_text("A=1\nB=2\n", encoding="utf-8")
            env.write_text("A=1\n", encoding="utf-8")
            self.assertEqual(env_audit.main([str(example), str(env)]), 1)
            env.write_text("A=1\nB=2\n", encoding="utf-8")
            self.assertEqual(env_audit.main([str(example), str(env)]), 0)


if __name__ == "__main__":
    unittest.main()
