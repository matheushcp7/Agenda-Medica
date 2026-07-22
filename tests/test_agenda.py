import os
import pytest
import requests
from unittest.mock import patch
from app import create_app

@pytest.fixture
def client():
    os.environ['FLASK_SECRET_KEY'] = 'chave-teste'
    app = create_app()
    app.config['TESTING'] = True
    with app.test_client() as client:
        # Simula um usuário logado acessando a agenda
        with client.session_transaction() as sess:
            sess['user_id'] = 1
            sess['username'] = 'Matheus'
        yield client

# Intercepta a requisição da rota para forçar um erro
@patch('app.routes.requests.get')
def test_falha_api(mock_get, client):
    # Força a simulação de uma falha de conexão (API fora do ar)
    mock_get.side_effect = requests.exceptions.ConnectionError()
    
    resposta = client.get('/', follow_redirects=True)
    # Verifica se a mensagem de erro amigável foi exibida ao usuário
    assert 'temporariamente indisponível' in resposta.data.decode('utf-8')