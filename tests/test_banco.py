import sqlite3
from pathlib import Path
import pytest

BASE_DIR = Path(__file__).resolve().parent.parent
DB_FILE = BASE_DIR / "teste.sqlite"
LOGS_DB_FILE = BASE_DIR / "log.sqlite"

@pytest.fixture
def conexao_db():
    if DB_FILE.exists():
        DB_FILE.unlink()  # Remove o arquivo de banco de dados se ele existir
    conn = sqlite3.connect(str(DB_FILE))
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            ativo INTERGER DEFAULT 1
        )
    ''')

    conn.commit()

    yield conn # o setup termina aqui, entrega o recurso ao teste

    conn.close() # o teardown acontece aqui, após o teste ser executado
    # arquivo teste.sqlite permanece no disco

def test_inserir_usuario(conexao_db):
    cursor = conexao_db.cursor()
    cursor.execute("INSERT INTO usuarios (nome, email) VALUES (?, ?)", ('João', 'joao@example.com'))
    conexao_db.commit()

    cursor.execute('SELECT nome FROM usuarios WHERE email = ?', ('joao@example.com',))
    row = cursor.fetchone()

    assert row[0] == 'João'

def test_banco_comeca_vazio(conexao_db):
    cursor = conexao_db.cursor()
    cursor.execute('SELECT COUNT(*) FROM usuarios')
    total = cursor.fetchone()[0]

    assert total == 0

@pytest.fixture(scope='session')
def db_session():
    if LOGS_DB_FILE.exists():
        LOGS_DB_FILE.unlink()
    conn = sqlite3.connect(str(LOGS_DB_FILE))
    conn.execute('''CREATE TABLE logs (id INTEGER PRIMARY KEY, msg TEXT)''')
    conn.commit()

    yield conn
    
    conn.close()

def test_log_a(db_session):
    db_session.execute("INSERT INTO logs (msg) VALUES (?)", ('Mensagem de log 1',))
    db_session.commit()

def test_log_b(db_session):
    db_session.execute("INSERT INTO logs (msg) VALUES (?)", ('Mensagem de log 2',))
    db_session.commit()