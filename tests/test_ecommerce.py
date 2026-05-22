import sqlite3
from pathlib import Path
import pytest

# Definição dos caminhos absolutos para os bancos de dados usando pathlib
BASE_DIR = Path(__file__).resolve().parent.parent
DB_FILE = BASE_DIR / "teste.sqlite"
LOGS_DB_FILE = BASE_DIR / "log.sqlite"

@pytest.fixture(scope="function")
def db_produtos():
    if DB_FILE.exists(): # Verifica se o banco de dados de produtos existe
        DB_FILE.unlink()  # Remove o banco de dados de produtos se existir
    conn = sqlite3.connect(str(DB_FILE)) # Conecta ao banco de dados de produtos
    conn.execute('''
        CREATE TABLE produtos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            preco REAL NOT NULL
        )
    ''')
    conn.commit() # Salva as alterações

    yield conn # Fornece a conexão para os testes

    conn.close() # Fecha a conexão após os testes

@pytest.fixture(scope="session")
def db_logs():
    if LOGS_DB_FILE.exists(): # Verifica se o banco de dados de logs existe
        LOGS_DB_FILE.unlink()  # Remove o banco de dados de logs se existir
    conn = sqlite3.connect(str(LOGS_DB_FILE)) # Conecta ao banco de dados de logs
    conn.execute('''
        CREATE TABLE auditoria (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        evento TEXT NOT NULL
        )
    ''')

    conn.commit() # Salva as alterações

    yield conn # Fornece a conexão para os testes

    conn.close() # Fecha a conexão após os testes

def test_inserir_produto(db_produtos):
    db_produtos.execute(
        'INSERT INTO produtos (nome, preco) VALUES (?, ?)',
        ('sorvete', 10.00)
    )
    db_produtos.commit() # Salva as alterações

    row = db_produtos.execute(
        "SELECT nome, preco FROM produtos WHERE nome = 'sorvete'"
    ).fetchone()

    assert row[0] == 'sorvete'
    assert row[1] == 10.00

def test_banco_produtos_vazio(db_produtos):
    count = db_produtos.execute('SELECT COUNT(*) FROM produtos').fetchone()[0]

    assert count == 0

def test_registrar_log(db_logs):
    db_logs.execute(
        'INSERT INTO auditoria (evento) VALUES (?)',
        ('Produto inserido',)
    )
    db_logs.commit() # Salva as alterações

    row = db_logs.execute(
        "SELECT evento FROM auditoria WHERE evento = 'Produto inserido'"
    ).fetchone()

    assert row[0] == 'Produto inserido'

def test_logs_compartilhados(db_logs):
    count = db_logs.execute('SELECT COUNT(*) FROM auditoria').fetchone()[0]

    assert count >= 1