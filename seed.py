from app.models import init_db, criar_usuario

def popular_banco():
    print("Inicialização do banco de dados.")
    init_db()
    
    print("Criação do banco de dados.")
    # Credenciais do usuário de teste
    criar_usuario(
        username="Matheus", 
        email="matheus@example.com", 
        senha="admin123"
    )
    print("Banco de dados inicializado e populado com sucesso com os dados de teste!")

if __name__ == '__main__':
    popular_banco()