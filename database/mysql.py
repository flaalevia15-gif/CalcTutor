# database/mysql.py
import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

def obter_conexao():
    """Cria e retorna uma conexão com o banco de dados MySQL."""
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )

def buscar_aluno_por_email(email):
    """Busca os dados de um aluno pelo e-mail institucional."""
    conexao = obter_conexao()
    cursor = conexao.cursor(dictionary=True)
    query = "SELECT * FROM alunos WHERE email = %s"
    cursor.execute(query, (email,))
    aluno = cursor.fetchone()
    cursor.close()
    conexao.close()
    return aluno

def cadastrar_aluno(nome, email, senha, curso):
    """Cadastra um novo aluno no sistema e retorna o ID gerado."""
    conexao = obter_conexao()
    cursor = conexao.cursor()
    query = "INSERT INTO alunos (nome, email, senha, curso) VALUES (%s, %s, %s, %s)"
    cursor.execute(query, (nome, email, senha, curso))
    conexao.commit()
    novo_id = cursor.lastrowid
    cursor.close()
    conexao.close()
    return novo_id

def buscar_historico_conversas(aluno_id):
    """Recupera todas as mensagens anteriores de um aluno específico."""
    conexao = obter_conexao()
    cursor = conexao.cursor(dictionary=True)
    query = "SELECT pergunta, resposta FROM conversas WHERE aluno_id = %s ORDER BY data_hora ASC"
    cursor.execute(query, (aluno_id,))
    historico = cursor.fetchall()
    cursor.close()
    conexao.close()
    return historico

def salvar_conversa(aluno_id, pergunta, resposta):
    """Salva o histórico de perguntas e respostas do chat."""
    conexao = obter_conexao()
    cursor = conexao.cursor()
    query = "INSERT INTO conversas (aluno_id, pergunta, resposta) VALUES (%s, %s, %s)"
    cursor.execute(query, (aluno_id, pergunta, resposta))
    conexao.commit()
    cursor.close()
    conexao.close()

def salvar_dificuldade(aluno_id, dados_ia):
    """Salva os dados de classificação analítica gerados pela IA."""
    conexao = obter_conexao()
    cursor = conexao.cursor()
    query = """
        INSERT INTO dificuldades (aluno_id, assunto, subassunto, nivel_dificuldade, tipo_duvida) 
        VALUES (%s, %s, %s, %s, %s)
    """
    cursor.execute(query, (
        aluno_id,
        dados_ia.get('assunto'),
        dados_ia.get('subassunto'),
        dados_ia.get('nivel_dificuldade'),
        dados_ia.get('tipo_duvida')
    ))
    conexao.commit()
    cursor.close()
    conexao.close()

def obter_dados_dashboard():
    """Busca as métricas reais do MySQL para o Dashboard do Professor."""
    conexao = obter_conexao()
    cursor = conexao.connector.cursor(dictionary=True) if hasattr(conexao, 'connector') else conexao.cursor(dictionary=True)
    
    # Total de dúvidas
    cursor.execute("SELECT COUNT(*) as total FROM dificuldades")
    total_duvidas = cursor.fetchone()['total']
    
    # Total de alunos atendidos
    cursor.execute("SELECT COUNT(DISTINCT aluno_id) as total FROM dificuldades")
    total_alunos = cursor.fetchone()['total']
    
    # Assuntos principais
    cursor.execute("SELECT assunto, COUNT(*) as qtd FROM dificuldades GROUP BY assunto ORDER BY qtd DESC")
    assuntos = cursor.fetchall()
    
    # Subassuntos críticos
    cursor.execute("SELECT subassunto, nivel_dificuldade, COUNT(*) as qtd FROM dificuldades GROUP BY subassunto, nivel_dificuldade ORDER BY qtd DESC LIMIT 5")
    subassuntos = cursor.fetchall()
    
    cursor.close()
    conexao.close()
    
    return {
        "total_duvidas": total_duvidas,
        "total_alunos": total_alunos,
        "assuntos": assuntos,
        "subassuntos": subassuntos
    }