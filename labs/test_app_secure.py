import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

import app_secure
from app_secure import create_database, login, register_user


class SecureAuthenticationTests(unittest.TestCase):
    def setUp(self):
        self.connection = create_database()
        self.username = "aluna_demo"
        self.password = "senha_teste_123"
        register_user(self.connection, self.username, self.password)

    def tearDown(self):
        self.connection.close()

    def test_authenticates_with_valid_credentials(self):
        self.assertTrue(login(self.connection, self.username, self.password))

    def test_rejects_incorrect_password(self):
        self.assertFalse(login(self.connection, self.username, "senha_incorreta"))

    def test_rejects_nonexistent_user(self):
        self.assertFalse(login(self.connection, "nao_existe", self.password))

    def test_treats_special_characters_as_input_data(self):
        special_username = "aluna' OR '1'='1 --"
        special_password = "p@ss'; DROP TABLE users; --"
        register_user(self.connection, special_username, special_password)

        self.assertTrue(login(self.connection, special_username, special_password))
        self.assertFalse(login(self.connection, self.username, "' OR '1'='1 --"))
        user_count = self.connection.execute("SELECT COUNT(*) FROM users").fetchone()[0]
        self.assertEqual(user_count, 2)

    def test_database_does_not_store_password_in_plaintext(self):
        columns = {
            row[1]
            for row in self.connection.execute("PRAGMA table_info(users)").fetchall()
        }
        self.assertNotIn("password", columns)

        row = self.connection.execute(
            "SELECT username, password_salt, password_hash FROM users WHERE username = ?",
            (self.username,),
        ).fetchone()
        self.assertIsNotNone(row)
        stored_bytes = b"".join(
            value if isinstance(value, bytes) else str(value).encode("utf-8")
            for value in row
        )
        self.assertNotIn(self.password.encode("utf-8"), stored_bytes)
        self.assertEqual(len(row[1]), 16)
        self.assertEqual(len(row[2]), 32)

    def test_program_output_does_not_include_passwords(self):
        password = "senha_confidencial_de_teste"
        output = StringIO()
        with (
            patch("builtins.input", side_effect=["usuario_cli", "usuario_cli"]),
            patch("getpass.getpass", side_effect=[password, password]),
            redirect_stdout(output),
        ):
            app_secure.main()

        self.assertIn("Autenticação bem-sucedida.", output.getvalue())
        self.assertNotIn(password, output.getvalue())


if __name__ == "__main__":
    unittest.main()
