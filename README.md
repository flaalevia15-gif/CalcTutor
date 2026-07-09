# 📚 CalcTutor para Fatecanos

O **CalcTutor** é um chatbot educacional desenvolvido para auxiliar estudantes da Fatec no aprendizado da disciplina de Cálculo. Utilizando Inteligência Artificial Generativa por meio da API da Azure OpenAI, o sistema fornece explicações didáticas, contextualizadas e adaptadas às dúvidas dos alunos, além de gerar informações analíticas que auxiliam professores na identificação das principais dificuldades de aprendizagem.

O projeto foi desenvolvido como atividade prática do curso **Inteligências Artificiais Generativas Aplicadas à Programação – ChatGPT**.

---

## ✨ Funcionalidades

### Área do Aluno
- Cadastro e autenticação de usuários;
- Chat inteligente especializado em Cálculo;
- Respostas contextualizadas utilizando o histórico da conversa;
- Armazenamento das conversas em banco de dados;
- Atendimento restrito aos conteúdos da disciplina.

### Área do Professor
- Dashboard com métricas das interações dos alunos;
- Quantidade de dúvidas registradas;
- Total de alunos atendidos;
- Assuntos mais recorrentes;
- Identificação dos subassuntos com maior nível de dificuldade.

---

## 🧠 Inteligência Artificial

O projeto utiliza modelos de IA Generativa através da **Azure OpenAI**, desempenhando duas funções principais:

### Tutor Inteligente
Responsável por responder às dúvidas dos alunos utilizando uma persona especializada em Cálculo, explicando conceitos passo a passo e mantendo o contexto das conversas anteriores.

### Classificador de Dificuldades
Após cada interação, um segundo modelo de IA classifica automaticamente a dúvida do aluno em:

- Assunto
- Subassunto
- Nível de dificuldade
- Tipo de dúvida (conceitual ou prática)

Essas informações alimentam o dashboard do professor.

---

## 🛠 Tecnologias utilizadas

- Python
- Flask
- Azure OpenAI API
- MySQL
- HTML5
- CSS3
- JavaScript
- Jinja2
- Python Dotenv

---

## 📂 Estrutura do projeto

```
CalcTutor/
│
├── chatbot/
│   ├── responder.py
│   ├── classificador.py
│   └── prompts.py
│
├── database/
│   └── mysql.py
│
├── static/
│   ├── css/
│   ├── js/
│   └── img/
│
├── templates/
│   ├── aluno.html
│   ├── professor.html
│   └── login.html
│
├── sql/
│   └── calctutor.sql
│
├── app.py
├── treinamento.jsonl
└── requirements.txt
```

---

## ⚙️ Como executar

### 1. Clone o repositório

```bash
git clone https://github.com/seuusuario/calctutor.git
```

### 2. Entre na pasta

```bash
cd calctutor
```

### 3. Crie um ambiente virtual

Windows

```bash
python -m venv venv
venv\Scripts\activate
```

Linux/Mac

```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Instale as dependências

```bash
pip install -r requirements.txt
```

### 5. Configure as variáveis de ambiente

Crie um arquivo `.env` contendo:

```env
AZURE_OPENAI_ENDPOINT=
AZURE_OPENAI_API_KEY=
AZURE_OPENAI_DEPLOYMENT=

DB_HOST=
DB_USER=
DB_PASSWORD=
DB_NAME=

SECRET_KEY=
```

### 6. Importe o banco de dados

Execute o script presente em:

```
sql/calctutor.sql
```

### 7. Execute a aplicação

```bash
python app.py
```

---

## 🎯 Objetivo do projeto

O CalcTutor busca tornar o estudo de Cálculo mais acessível por meio de Inteligência Artificial Generativa, oferecendo suporte personalizado aos estudantes e fornecendo dados que permitam aos professores identificar padrões de dificuldade da turma, contribuindo para a melhoria do processo de ensino-aprendizagem.

---

## 📌 Possíveis melhorias futuras

- Autenticação segura com hash de senhas;
- Upload de listas de exercícios;
- Geração automática de planos de estudo;
- Dashboard com gráficos interativos;
- Histórico pesquisável das conversas;
- Suporte a novas disciplinas.

---

## 👩‍💻 Desenvolvido por

**Flávia Alessandra**

Projeto desenvolvido durante o curso **Inteligências Artificiais Generativas Aplicadas à Programação – ChatGPT**.
