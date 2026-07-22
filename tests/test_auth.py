import os
import pytest
from app import create_app

@pytest.fixture
def client():
    # Configura o ambiente de testes
    os.environ['FLASK_SECRET_KEY'] = 'chave-teste'
    app = create_app()
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_login_invalido(client):
    # Testa uma tentativa com senha errada
    resposta = client.post('/login', data={'login': 'Matheus', 'senha': '123'}, follow_redirects=True)
    assert 'inválidos' in resposta.data.decode('utf-8')

def test_login_valido(client):
    # Testa o login com as credenciais corretas do banco (seed)
    resposta = client.post('/login', data={'login': 'Matheus', 'senha': 'admin123'})
    # Status 302 significa que o login funcionou e o redirecionamento ocorreu
    assert resposta.status_code == 302