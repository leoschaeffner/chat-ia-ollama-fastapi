# 🚀 Case: API de Chat com Agente de IA (Dreamsquad)

Este projeto implementa uma API de Chat simples usando **FastAPI** e um **Agente de IA** orquestrado com o **Strands Agents SDK**, capaz de utilizar uma **Tool de Cálculo Matemático** para responder a consultas. O LLM utilizado é o **Ollama**.

## 📋 Requisitos para Execução

1.  **Python 3.9+**
2.  **Ollama**: Instalado e em execução.
3.  **Modelo LLM**: O modelo `llama3` deve ser baixado via Ollama.

## ⚙️ Configuração Local

### 1. Download do Modelo (Ollama)

Certifique-se de que o Ollama está instalado e execute no seu terminal:

```bash
ollama pull llama3


*** Configuração do Ambiente Python
Navegue até o diretório do projeto no terminal e siga os passos abaixo:

a. Criar e Ativar o Ambiente Virtual:

Bash

python -m venv venv
# Ativação (Windows PowerShell):
.\venv\Scripts\Activate.ps1
# Ativação (Linux/macOS):
source venv/bin/activate
b. Instalar Dependências: Instale as bibliotecas listadas no requirements.txt:

Bash

pip install -r requirements.txt
c. Configurar Variáveis de Ambiente: Verifique se o arquivo .env possui as configurações corretas para o Ollama (URL e modelo):

Bash

OLLAMA_BASE_URL="http://localhost:11434"
OLLAMA_MODEL="llama3" 
***. Execução da API (FastAPI)
Inicie o servidor usando uvicorn:

Bash

uvicorn main:app --reload
A aplicação estará disponível em http://127.0.0.1:8000.

 Teste do Endpoint
O endpoint de chat é POST /chat. Você pode testá-lo usando a documentação interativa em http://127.0.0.1:8000/docs.

Teste da Tool de Cálculo (Requisito 3.2)
Payload:

JSON

{
  "message": "Quanto é 1234 * 5678?"
}
O Agente deve usar a Tool para resolver e retornar o resultado.

Teste de Conhecimento Geral (Requisito 3.3)
Payload:

JSON

{
  "message": "Qual é a capital do Brasil?"
}
O Agente deve responder sem usar a Tool.
