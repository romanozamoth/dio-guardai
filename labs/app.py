"""Demonstração didática de autenticação com SQLite em memória.

A consulta concatenada é montada apenas para visualização e nunca executada.
O login funcional usa parâmetros SQL para manter a simulação segura.
"""

import sqlite3

DEMO_USERNAME = "aluna_demo"
DEMO_PASSWORD = "senha_teste_123"


def create_demo_database():
    """Cria um banco em memória e cadastra uma usuária fictícia."""
    connection = sqlite3.connect(":memory:")
    connection.execute(
        "CREATE TABLE users (username TEXT PRIMARY KEY, password TEXT NOT NULL)"
    )
    connection.execute(
        "INSERT INTO users (username, password) VALUES (?, ?)",
        (DEMO_USERNAME, DEMO_PASSWORD),
    )
    connection.commit()
    return connection


def login(connection, username, password):
    """Autentica com consulta parametrizada; retorna True ou False."""
    row = connection.execute(
        "SELECT username FROM users WHERE username = ? AND password = ?",
        (username, password),
    ).fetchone()
    return row is not None


def build_unsafe_query_preview(username, password):
    """Monta uma consulta concatenada para inspeção, sem executá-la."""
    return (
        "SELECT username FROM users WHERE username = '"
        + username
        + "' AND password = '"
        + password
        + "'"
    )


def main():
    connection = create_demo_database()
    try:
        print("Login válido:", login(connection, DEMO_USERNAME, DEMO_PASSWORD))
        print("Senha incorreta:", login(connection, DEMO_USERNAME, "senha_errada"))
        print("\nPrévia didática (não executada):")
        print(build_unsafe_query_preview(DEMO_USERNAME, DEMO_PASSWORD))
        print("\nA prévia é apenas texto; o login real usa parâmetros SQL.")
    finally:
        connection.close()


if __name__ == "__main__":
    main()
