from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from werkzeug.security import check_password_hash
from app.models import buscar_usuario_por_login
import requests

bp = Blueprint('main', __name__)

@bp.route('/')
def index():
    if 'user_id' not in session:
        return redirect(url_for('main.login'))
    
    agendamentos = []
    try:
        resposta = requests.get('http://127.0.0.1:5001/agendamentos', timeout=5)
        if resposta.status_code == 200:
            agendamentos = resposta.json()
    except Exception as e:
        print(f"Erro ao conectar na API: {e}")
        
    return render_template('index.html', user=session.get('username'), agendamentos=agendamentos)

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