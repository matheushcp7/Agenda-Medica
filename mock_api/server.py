from flask import Flask, jsonify

app = Flask(__name__)

# Mock para os agendamentos médicos
AGENDAMENTOS = [
    {
        "id": 1,
        "paciente": "Carlos Andrade",
        "cpf": "111.222.333-44",
        "medico": "Dr. João Silva",
        "especialidade": "Cardiologia",
        "data": "2026-07-24",
        "horario": "14:30",
        "convenio": "Unimed",
        "status": "Confirmado"
    },
    {
        "id": 2,
        "paciente": "Ana Souza",
        "cpf": "555.666.777-88",
        "medico": "Dra. Marta Lima",
        "especialidade": "Dermatologia",
        "data": "2026-07-24",
        "horario": "15:00",
        "convenio": "Particular",
        "status": "Aguardando"
    },
    {
        "id": 3,
        "paciente": "Roberto Vasconcelos Dias",
        "cpf": "999.888.777-66",
        "medico": "Dr. João Silva",
        "especialidade": "Cardiologia",
        "data": "2026-07-25",
        "horario": "09:00",
        "convenio": "Bradesco Saúde",
        "status": "Cancelado"
    }
]

@app.route('/agendamentos', methods=['GET'])
def get_agendamentos():
    return jsonify(AGENDAMENTOS)

if __name__ == '__main__':
    # Roda na porta 5001 para não dar conflito com a aplicação principal 5000
    app.run(host='0.0.0.0', port=5001, debug=True)