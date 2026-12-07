"""Autenticação didática segura com SQLite em memória."""

import getpass
import hashlib
import hmac
import secrets
import sqlite3

PBKDF2_ITERATIONS = 600_000
SALT_SIZE = 16
HASH_SIZE = 32
_HASH_NAME = "sha256"
_DUMMY_SALT = b"\x00" * SALT_SIZE
_DUMMY_HASH = b"\x00" * HASH_SIZE


def create_database():
    """Cria um banco de dados volátil para a sessão atual."""
    connection = sqlite3.connect(":memory:")
    connection.execute(
        """
        CREATE TABLE users (
            username TEXT PRIMARY KEY,
            password_salt BLOB NOT NULL,
            password_hash BLOB NOT NULL
        )
        """
    )
    return connection


def _derive_password_hash(password, salt):
    return hashlib.pbkdf2_hmac(
        _HASH_NAME,
        password.encode("utf-8"),
        salt,
        PBKDF2_ITERATIONS,
        dklen=HASH_SIZE,
    )


def register_user(connection, username, password):
    """Registra usuário com salt aleatório e hash PBKDF2-HMAC-SHA256."""
    if not isinstance(username, str) or not username:
        raise ValueError("O usuário deve ser um texto não vazio.")
    if not isinstance(password, str) or not password:
        raise ValueError("A senha deve ser um texto não vazio.")

    salt = secrets.token_bytes(SALT_SIZE)
    password_hash = _derive_password_hash(password, salt)
    connection.execute(
        "INSERT INTO users (username, password_salt, password_hash) "
        "VALUES (?, ?, ?)",
        (username, salt, password_hash),
    )
    connection.commit()


def login(connection, username, password):
    """Valida credenciais sem concatenar entradas em SQL."""
    if not isinstance(username, str) or not isinstance(password, str):
        return False

    row = connection.execute(
        "SELECT password_salt, password_hash FROM users WHERE username = ?",
        (username,),
    ).fetchone()

    if row is None:
        salt, expected_hash = _DUMMY_SALT, _DUMMY_HASH
    else:
        salt, expected_hash = row

    candidate_hash = _derive_password_hash(password, salt)
    hashes_match = hmac.compare_digest(candidate_hash, expected_hash)
    return row is not None and hashes_match


def main():
    connection = create_database()
    try:
        print("Cadastro temporário; os dados serão descartados ao encerrar.")
        username = input("Usuário: ")
        password = getpass.getpass("Senha: ")
        try:
            register_user(connection, username, password)
        except (ValueError, sqlite3.IntegrityError):
            print("Não foi possível cadastrar esse usuário.")
            return

        login_username = input("Usuário para login: ")
        login_password = getpass.getpass("Senha: ")
        if login(connection, login_username, login_password):
            print("Autenticação bem-sucedida.")
        else:
            print("Credenciais inválidas.")
    finally:
        connection.close()


if __name__ == "__main__":
    main()
