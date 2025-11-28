import os
from dotenv import load_dotenv
from fastapi import FastAPI
from pydantic import BaseModel
from strands_agents.agent import Agent
from strands_agents.llm_interface.ollama_llm import OllamaLLM
from strands_agents.tools.math_tool import MathTool

# 1. Configuração do Ambiente e Carregamento do .env
load_dotenv()

OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL")

if not OLLAMA_BASE_URL or not OLLAMA_MODEL:
    raise ValueError("As variáveis Ollama devem ser configuradas no arquivo .env")

# Inicialização do FastAPI
app = FastAPI(title="Chat IA API - Dreamsquad Challenge")

# 2. Implementação do Agente (Strands Agents)

# 2.1. Configuração do LLM (Ollama)
ollama_llm = OllamaLLM(
    url=OLLAMA_BASE_URL, 
    model=OLLAMA_MODEL
)

# 2.2. Configuração da Tool de Cálculo
# Usamos a MathTool nativa do Strands Agents SDK
math_tool = MathTool()

# 2.3. Inicialização do Agente, incluindo a ferramenta
agent = Agent(
    llm=ollama_llm,
    tools=[math_tool],  # O Agente agora pode usar a Tool de Cálculo
    name="MathChatAgent",
    description="Um agente que usa cálculo para operações e responde a perguntas gerais."
)


# 3. Implementação da API (FastAPI)

# 3.1. Estrutura do Payload de Entrada
class ChatPayload(BaseModel):
    message: str # Payload de entrada com o campo 'message'


# 3.2. Endpoint de Chat
@app.post("/chat")
async def chat_endpoint(payload: ChatPayload):
    """
    Endpoint POST /chat que aceita uma mensagem de texto e retorna a resposta do Agente de IA.
    """
    user_message = payload.message
    print(f"Mensagem do usuário: {user_message}")

    try:
        # Chama o Agente. Ele decide se usa a Tool ou responde diretamente.
        response = await agent.run(user_message)
        
        # Retorna o JSON com o campo 'response'
        return {"response": response}

    except Exception as e:
        print(f"Erro ao processar a requisição: {e}")
        return {"response": f"Desculpe, ocorreu um erro: {str(e)}"}