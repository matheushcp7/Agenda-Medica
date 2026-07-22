import os
from flask import Flask
from dotenv import load_dotenv

def create_app():
    # Carrega as variáveis do arquivo .env
    load_dotenv()
    
    app = Flask(__name__)
    
    
    app.config['SECRET_KEY'] = os.getenv('FLASK_KEY')
    
    # Importa e registra as rotas
    from app.routes import bp
    app.register_blueprint(bp)
    
    return app