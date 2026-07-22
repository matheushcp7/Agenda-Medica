# Usa uma imagem oficial do Python, versão slim para ser mais leve
FROM python:3.11-slim

# Define o diretório de trabalho dentro do contêiner
WORKDIR /app

# Copia o arquivo de dependências e instala
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copia todo o restante do código do projeto para o contêiner
COPY . .

# Executa o script para criar o banco de dados e o usuário de teste
RUN python seed.py

# Expõe a porta que o Flask vai rodar
EXPOSE 5000

# Comando padrão ao iniciar o contêiner
CMD ["python", "run.py"]