from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from werkzeug.security import check_password_hash
from app.models import buscar_usuario_por_login
import requests
import logging

bp = Blueprint('main', __name__)

@bp.route('/')
def index():
    if 'user_id' not in session:
        return redirect(url_for('main.login'))
    
    agendamentos = []
    try:
        # Tenta buscar os dados com limite de tempo
        resposta = requests.get('http://api:5001/agendamentos', timeout=5)
        resposta.raise_for_status() # Dispara exceção se o status HTTP for de erro (ex: 500)
        
        dados_api = resposta.json()
        campos_obrigatorios = ['paciente', 'cpf', 'medico', 'especialidade', 'data', 'horario', 'convenio', 'status']
        agendamentos = []
        
        for item in dados_api:
            # Verifica se todos os campos obrigatórios estão no dicionário do agendamento
            if all(campo in item for campo in campos_obrigatorios):
                agendamentos.append(item)
            else:
                logging.warning(f"Agendamento ignorado por falta de campos obrigatórios: {item}")
        
        # Trata resposta vazia
        if not agendamentos:
            flash("Nenhum agendamento encontrado no momento.", "warning")
            
    except requests.exceptions.RequestException as e:
        # Log técnico detalhado (API indisponível, timeout, etc)
        logging.error(f"Falha de conexão com a API de agendamentos: {e}")
        # Mensagem pro usuario final (sem detalhes técnicos)
        flash("A agenda está temporariamente indisponível. Tente novamente mais tarde.", "danger")
        
    except ValueError as e:
        # Log para falha na leitura do JSON (resposta inválida)
        logging.error(f"Erro ao decodificar resposta da API: {e}")
        flash("Erro interno ao carregar os dados da agenda.", "danger")
        
    return render_template('index.html', user=session.get('username'), agendamentos=agendamentos)

# Rotas de autenticação 
@bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        login_input = request.form.get('login')
        senha_input = request.form.get('senha')
        
        usuario = buscar_usuario_por_login(login_input)
        
        if usuario and check_password_hash(usuario['senha_hash'], senha_input):
            session['user_id'] = usuario['id']
            session['username'] = usuario['username']
            return redirect(url_for('main.index'))
        else:
            flash('Usuário/E-mail ou senha inválidos.', 'danger')
            
    return render_template('login.html')

@bp.route('/logout')
def logout():
    session.clear()
    flash('Você saiu do sistema.', 'info')
    return redirect(url_for('main.login'))