# chatbot/classificador.py
import os
import json
from openai import AzureOpenAI

PROMPT_CLASSIFICADOR = """
Você é um sistema especialista em análise de dados educacionais de Cálculo.
Sua tarefa é classificar a dúvida de um aluno da Fatec.

Você deve responder APENAS com um objeto JSON válido, sem blocos de código (como ```json) ou textos adicionais.

O formato do JSON deve ser exatamente este:
{
  "assunto": "Substitua pelo assunto principal (ex: Limites e Continuidade, Derivadas, Integrais, Fundamentos Matemáticos, Aplicações das Derivadas, Aplicações em Ciência de Dados)",
  "subassunto": "Substitua pelo subassunto específico (ex: Regra da Cadeia, Regra de L'Hôpital, Briot-Ruffini, Integração por Partes)",
  "nivel_dificuldade": "Escolha estritamente entre: Baixo, Medio ou Alto",
  "tipo_duvida": "Escolha estritamente entre: Conceitual ou Pratica"
}
"""

def classificar_duvida(pergunta_aluno):
    client = AzureOpenAI(
        azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
        api_key=os.getenv("AZURE_OPENAI_API_KEY"),
        api_version="2024-02-15-preview"
    )
    
    try:
        response = client.chat.completions.create(
            model=os.getenv("AZURE_OPENAI_DEPLOYMENT"),
            messages=[
                {"role": "system", "content": PROMPT_CLASSIFICADOR},
                {"role": "user", "content": f"Classifique a seguinte dúvida: '{pergunta_aluno}'"}
            ],
            temperature=0.0 # Temperatura 0 garante que a IA seja ultra-precisa e não invente formatos
        )
        
        # Converte a string JSON recebida da IA em um dicionário Python
        dados_classificados = json.loads(response.choices[0].message.content)
        return dados_classificados
    except Exception as e:
        print(f"Erro na classificação automática: {e}")
        return {
            "assunto": "Indefinido",
            "subassunto": "Indefinido",
            "nivel_dificuldade": "Medio",
            "tipo_duvida": "Conceitual"
        }