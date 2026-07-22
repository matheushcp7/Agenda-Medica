import sqlite3
import logging
from werkzeug.security import generate_password_hash, check_password_hash

# Configuração básica do logger para o backend
logging.basicConfig(level=logging.ERROR, format='%(asctime)s - %(levelname)s - %(message)s')

DB_PATH = 'database/agenda.db'

# Função para obter a conexão com o banco de dados
def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

# Função para inicializar o banco de dados
def init_db():
    conn = get_db_connection()
    with open('database/schema.sql', 'r') as f:
        conn.executescript(f.read())
    conn.commit()
    conn.close()

# Função para criar um novo usuário
def criar_usuario(username, email, senha):
    senha_hash = generate_password_hash(senha)
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            'INSERT INTO usuarios (username, email, senha_hash) VALUES (?, ?, ?)',
            (username, email, senha_hash)
        )
        conn.commit()
    except sqlite3.IntegrityError as e:
        # Log de aviso para tentativas de criar usuários com username ou email já existentes
        logging.warning(f"Tentativa de criar usuário existente ({username}/{email}): {e}")
        return False  
    finally:
        conn.close()

# Função para buscar um usuário pelo login (username ou email)
def buscar_usuario_por_login(login):
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        user = cursor.execute(
            'SELECT * FROM usuarios WHERE username = ? OR email = ?', 
            (login, login)
        ).fetchone()
        conn.close()
        return user
    except Exception as e:
        # Log do erro da busca do usuário no banco de dados
        logging.error(f"Erro ao buscar usuário no banco de dados: {e}")
        # Retorna None em caso de erro para evitar que a aplicação quebre
        return None 