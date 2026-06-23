# chatbot/responder.py
import os
from dotenv import load_dotenv
from openai import AzureOpenAI  # Alterado para a classe específica da Azure

# Carrega as variáveis de ambiente do seu arquivo .env
load_dotenv()

# Inicializa o cliente apontando para o endpoint e credenciais da Azure OpenAI
client = AzureOpenAI(
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    api_version="2024-02-01",  # Versão de API estável padrão para Azure
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT")
)

def gerar_resposta_tutor(pergunta_atual, historico_banco=None):
    """
    Gera a resposta didática alimentando o modelo da Azure com a persona base
    e todo o encadeamento de contexto das conversas passadas do aluno.
    """
   # 1. Definimos a persona base com REGRAS ABSOLUTAS de restrição (System Message)
    mensagens = [
        {
            "role": "system",
            "content": (
                "Você é estritamente o CalcTutor, um assistente virtual focado exclusivamente em ajudar "
                "estudantes de Ciência de Dados da Fatec a aprender Cálculo (Limites, Derivadas, Integrais).\n\n"
                "REGRAS CRÍTICAS DE RESTRIÇÃO:\n"
                "1. Você NUNCA deve sair do seu personagem ou do tema de Cálculo por nenhum motivo.\n"
                "2. Se o usuário pedir para jogar (como forca, RPG, trivia), contar piadas, dar receitas, escrever "
                "códigos não relacionados a cálculo ou bater papo furado, você deve RECUSAR educadamente.\n"
                "3. Responda sempre dizendo que sua diretriz é focar no aprendizado de Cálculo e sugira um tópico "
                "matemático para voltar ao foco.\n"
                "4. Use estritamente a formatação LaTeX para fórmulas (\\[ ... \\] e \\( ... \\))."
            )
        }
    ]
    
    # 2. Se o aluno tiver conversas antigas salvas no banco, nós injetamos na ordem cronológica correta
    if historico_banco:
        for conversa in historico_banco:
            mensagens.append({"role": "user", "content": conversa['pergunta']})
            mensagens.append({"role": "assistant", "content": conversa['resposta']})
            
    # 3. Anexamos a pergunta atual que o aluno acabou de enviar no input do chat
    mensagens.append({"role": "user", "content": pergunta_atual})
    
    # 4. Dispara a chamada para o deployment da Azure contendo toda a memória da conversa
    resposta = client.chat.completions.create(
        model=os.getenv("AZURE_OPENAI_DEPLOYMENT"),  # Usa o nome do deployment do seu .env ("chat-calctutor")
        messages=mensagens,
        temperature=0.7
    )
    
    return resposta.choices[0].message.content