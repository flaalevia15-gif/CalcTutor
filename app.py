# app.py
import os
from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from dotenv import load_dotenv

# Importações dos nossos módulos customizados
from chatbot.responder import gerar_resposta_tutor
from chatbot.classificador import classificar_duvida
from database.mysql import (
    salvar_conversa, 
    salvar_dificuldade, 
    buscar_aluno_por_email, 
    cadastrar_aluno, 
    buscar_historico_conversas,
    obter_dados_dashboard
)

load_dotenv()
app = Flask(__name__)

# CHAVE SECRETA OBRIGATÓRIA: Necessária para o Flask conseguir ativar o uso de Session/Cookies
app.secret_key = os.getenv("SECRET_KEY", "chave_secreta_para_sessoes_fatec_123")

@app.route('/')
def login(): 
    return render_template('login.html')

@app.route('/autenticar', methods=['POST'])
def autenticar():
    perfil = request.form.get('perfil')
    email = request.form.get('email')
    senha = request.form.get('senha')
    
    if perfil == 'professor':
        if int(senha == 'admin_123') if senha.isdigit() else (senha == 'admin_123'):
            session['usuario'] = {'nome': 'Professor/Monitor', 'perfil': 'professor'}
            return redirect(url_for('professor'))
        else:
            return render_template('login.html', erro="Senha de Administrador incorreta!")
            
    elif perfil == 'aluno':
        aluno = buscar_aluno_por_email(email)
        if aluno:
            if aluno['senha'] == senha:
                # Salva os dados do aluno logado na Session do Servidor
                session['usuario'] = {
                    'id': aluno['id'], 
                    'nome': aluno['nome'], 
                    'curso': aluno['curso'], 
                    'perfil': 'aluno'
                }
                return redirect(url_for('chat'))
            else:
                return render_template('login.html', erro="Senha incorreta para este aluno!")
        else:
            # Fluxo automático para Aluno Novo (Opção B)
            session['cadastro_pendente'] = {'email': email, 'senha': senha}
            return render_template('login.html', precisa_cadastro=True, email=email)

@app.route('/completar_cadastro', methods=['POST'])
def completar_cadastro():
    nome = request.form.get('nome')
    curso = request.form.get('curso')
    dados_pendentes = session.get('cadastro_pendente')
    
    if dados_pendentes:
        novo_id = cadastrar_aluno(nome, dados_pendentes['email'], dados_pendentes['senha'], curso)
        session['usuario'] = {'id': novo_id, 'nome': nome, 'curso': curso, 'perfil': 'aluno'}
        session.pop('cadastro_pendente', None)
        return redirect(url_for('chat'))
    return redirect(url_for('login'))

@app.route('/chat')
def chat():
    # Barreira de segurança: impede que usuários não logados acessem a URL direto
    if 'usuario' not in session or session['usuario']['perfil'] != 'aluno':
        return redirect(url_for('login'))
        
    # Busca no MySQL todas as conversas que esse aluno específico já teve antes
    historico_banco = buscar_historico_conversas(session['usuario']['id'])
    
    # Renderiza a página enviando os dados do usuário e a lista com o histórico
    return render_template('aluno.html', usuario=session['usuario'], historico=historico_banco)

@app.route('/professor')
def professor():
    if 'usuario' not in session or session['usuario']['perfil'] != 'professor':
        return redirect(url_for('login'))
        
    dados_dash = obter_dados_dashboard()
    return render_template('professor.html', dados=dados_dash)

@app.route('/enviar_mensagem', methods=['POST'])
def enviar_mensagem():
    if 'usuario' not in session or session['usuario']['perfil'] != 'aluno':
        return jsonify({'erro': 'Não autorizado'}), 403
        
    dados = request.get_json()
    pergunta_aluno = dados.get('mensagem')
    aluno_id = session['usuario']['id'] # Pega o ID seguro do aluno que está na sessão

    if not pergunta_aluno:
        return jsonify({'erro': 'Mensagem vazia.'}), 400

    try:
        # AJUSTE DA MEMÓRIA: Resgata o histórico do banco para passar como contexto para a IA
        historico_contexto = buscar_historico_conversas(aluno_id)

        # 1. Passa a nova dúvida JUNTO com o histórico passado para gerar a resposta contextualizada
        resposta_tutor = gerar_resposta_tutor(pergunta_aluno, historico_contexto)
        salvar_conversa(aluno_id, pergunta_aluno, resposta_tutor)

        # 2. Inteligência de Dados: Classifica e armazena os gargalos de aprendizado
        dados_classificacao = classificar_duvida(pergunta_aluno)
        salvar_dificuldade(aluno_id, dados_classificacao)

        return jsonify({'resposta': resposta_tutor})

    except Exception as e:
        print(f"Erro no fluxo: {e}")
        return jsonify({'erro': 'Erro interno ao processar requisição.'}), 500

@app.route('/sair')
def sair():
    session.clear() # Limpa os cookies de sessão ao deslogar
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)