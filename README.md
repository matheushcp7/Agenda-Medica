# Agenda Médica

## Descrição da Solução

A Agenda Médica é uma aplicação web desenvolvida em Python (Flask) para gerenciar e visualizar agendamentos médicos de forma simples e eficiente. O sistema exige autenticação de usuários via banco de dados SQLite, consome dados de uma API externa (simulada localmente) e exibe as informações em uma tabela dinâmica com filtros instantâneos. A aplicação é resiliente e possui tratamento de erros e logs para quedas de conexão, credenciais inválidas e dados incompletos.

## Tecnologias Utilizadas

- Backend: Python, Flask, Werkzeug (para hashing de senhas)
- Banco de Dados: SQLite
- Frontend: HTML5, CSS3, Bootstrap 5, JavaScript
- Tabela Dinâmica: Tabulator JS
- Infraestrutura: Docker, Docker Compose
- Testes: Pytest, Unittest (Mocking)
- Outros: Requests, Python-dotenv, Logging

## Instruções para Executar com Docker

Certifique-se de ter o Docker e o Docker Compose instalados na sua máquina. Caso não tenha, baixe e instale o Docker Desktop (que já inclui o Compose) pelo site oficial: [https://www.docker.com/products/docker-desktop/](https://www.docker.com/products/docker-desktop/)

1. Abra o terminal em sua IDE e clone o repositório:

   ```bash
   # 1. Clone o repositório
   git clone https://github.com/matheushcp7/Agenda-Medica

   # 2. Acesse a pasta do projeto
   cd Agenda-Medica

   ```

2. Crie o arquivo de variáveis de ambiente:

   ```bash
   # Crie um arquivo chamado .env na raiz do projeto. Para gerar uma chave segura, rode o comando abaixo no seu terminal:
   python -c "import secrets; print(secrets.token_hex(16))"
   #Copie o código gerado e insira no arquivo .env da seguinte forma:
   FLASK_KEY = "Cole o código gerado aqui"
   ```

3. Inicie a aplicação e a API simulada:
   No terminal, execute o comando abaixo:
   docker compose up --build
4. Acesse a aplicação:

- App Principal: http://localhost:5000
- API Mockada: http://localhost:5001/agendamentos

## Credenciais do Usuário de Teste

O banco de dados (SQLite) é criado e populado automaticamente ao iniciar o Docker, contendo o seguinte usuário de acesso:

- Usuário: Matheus
- E-mail: matheus@example.com
- Senha: admin123

## Exemplos de Uso da Aplicação

1. Login com Falha e Sucesso: Insira uma senha errada para verificar o feedback visual de erro. Em seguida, utilize as credenciais de teste para acessar o sistema.
2. Filtro Rápido (Client-side): Na tela da agenda, digite um CPF, o nome de um médico ou de um paciente na barra superior. A tabela (Tabulator) filtrará os resultados em tempo real, sem recarregar a página.
3. Tratamento de API Indisponível: Se o serviço da API falhar (ou o contêiner for parado), a tela não quebra. O usuário recebe um aviso amigável de que a agenda está indisponível, enquanto o backend registra o erro técnico nos logs.

## Decisões Técnicas e Eventuais Limitações

- Arquitetura de Contêineres: A aplicação web e a API simulada rodam em serviços separados no Docker Compose. Isso simula um ambiente de microsserviços real e permite testar as regras de resiliência e indisponibilidade.
- Validação de Dados: Implementei uma validação no backend que descarta agendamentos com campos obrigatórios ausentes, gerando um log de aviso (warning) sem interromper a experiência do usuário.
- Busca e Ordenação: A filtragem dos dados acontece direto na tela do usuário (no front-end). Com isso, a navegação fica super rápida e a aplicação não precisa ficar consultando o servidor a todo momento.
- Limitação de Banco de Dados: O projeto utiliza SQLite para simplificar a execução do desafio técnico sem exigir configurações complexas de infraestrutura. Em um cenário real de produção com alta concorrência, a recomendação seria a migração para PostgreSQL ou MySQL.
