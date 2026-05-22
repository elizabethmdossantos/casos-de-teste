import sqlite3
from pathlib import Path
import pytest

# Definição dos caminhos absolutos para os bancos de dados usando pathlib
BASE_DIR = Path(__file__).resolve().parent.parent
DB_FILE = BASE_DIR / "teste.sqlite"
LOGS_DB_FILE = BASE_DIR / "log.sqlite"

@pytest.fixture(scope='session')
def db_session():
    if LOGS_DB_FILE.exists(): # Verifica se o banco de dados de logs existe
        LOGS_DB_FILE.unlink()  # Remove o banco de dados de logs se existir
    conn = sqlite3.connect(str(LOGS_DB_FILE))
    conn.execute('CREATE TABLE logs (id INTEGER PRIMARY KEY, msg TEXT)')
    conn.commit()

    yield conn

    conn.close()

def test_log_a(db_session):
    db_session.execute('INSERT INTO logs (msg) VALUES (?)', ('evento a',))
    db_session.commit()

    row = db_session.execute("SELECT msg FROM logs WHERE msg = 'evento a'", ).fetchone()
    assert row[0] == 'evento a'

def test_log_b(db_session):
    count = db_session.execute('SELECT COUNT(*) FROM logs').fetchone()[0]

    assert count >= 1

@pytest.fixture(scope='session')
def db_usuarios():
    if DB_FILE.exists(): # Verifica se o banco de dados de usuários existe
        DB_FILE.unlink()  # Remove o banco de dados de usuários se existir
    conn = sqlite3.connect(str(DB_FILE)) # Conecta ao banco de dados de usuários
    conn.execute('''
        CREATE TABLE usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            ativo INTEGER DEFAULT 1
        )
    ''')
    conn.commit() # Salva as alterações

    yield conn # Fornece a conexão para os testes

    conn.close() # Fecha a conexão após os testes

def test_inserir_novo_usuario(db_usuarios):
    db_usuarios.execute(
        'INSERT INTO usuarios (nome, email) VALUES (?, ?)',
        ('Elizabeth', 'elizabeth@email.com')
        )
    db_usuarios.commit() # Salva as alterações

    row = db_usuarios.execute(
        'SELECT nome, email FROM usuarios WHERE email = ?',
        ('elizabeth@email.com',)
    ).fetchone() # Busca o usuário recém-inserido

    assert row[0] == 'Elizabeth'
    assert row[1] == 'elizabeth@email.com'
