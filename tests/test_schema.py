import sqlite3
import unittest
from pathlib import Path


class SchemaTests(unittest.TestCase):
    def test_schema_creates_expected_tables_and_indexes(self):
        connection = sqlite3.connect(":memory:")
        try:
            schema = Path("schema.sql").read_text(encoding="utf-8")
            connection.executescript(schema)
            tables = {
                row[0]
                for row in connection.execute(
                    "SELECT name FROM sqlite_master WHERE type='table'"
                )
            }
            indexes = {
                row[0]
                for row in connection.execute(
                    "SELECT name FROM sqlite_master WHERE type='index'"
                )
            }
            self.assertTrue({"users", "messages", "tickets"} <= tables)
            self.assertIn("idx_messages_user_id", indexes)
            self.assertIn("idx_users_last_seen", indexes)
        finally:
            connection.close()


if __name__ == "__main__":
    unittest.main()
