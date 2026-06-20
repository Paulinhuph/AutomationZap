# AutomationZap ⚡

Script em Python para automação de mensagens personalizadas via WhatsApp utilizando dados armazenados no Supabase e disparados através da Z-API.

## 🛠️ Tecnologias Utilizadas

- Python 3.x
- Supabase (PostgreSQL Cloud)
- Z-API (Integração com WhatsApp)
- Requests & Python-dotenv

## 📋 Configuração da Tabela no Supabase

Para rodar o projeto, crie uma tabela chamada `contatos` com as seguintes colunas no seu banco de dados:

- `id` (int8, gerado automaticamente / chave primária)
- `nome` (text)
- `telefone` (text) -> Formato esperado: `55119XXXXXXXX` (DDI + DDD + Número)

## 🔑 Variáveis de Ambiente (.env)

Crie um arquivo `.env` na raiz do projeto com a seguinte estrutura e insira suas credenciais:

````env
# Supabase Configs
SUPABASE_URL=seu_url_do_supabase_aqui
SUPABASE_KEY=sua_chave_anon_public_aqui

# Z-API Configs
ZAPI_INSTANCE_ID=seu_id_da_instancia_aqui
ZAPI_TOKEN=seu_token_da_instancia_aqui
ZAPI_CLIENT_TOKEN=seu_client_token_aqui

## 🚀 Como Rodar o Projeto
- Clone o repositório para sua máquina local.

- Crie e ative o seu ambiente virtual:
    python -m venv venv
    # No Windows (PowerShell):
    .\venv\Scripts\Activate.ps1
    # No Linux/Mac:
    source venv/bin/activate

- Instale as dependências necessárias:
    pip install python-dotenv supabase requests

- execute o script principal
    python main.py

### 📦 Último Passo: O Arquivo `.gitignore`
Antes de fazer o seu `git push`, não se esqueça de criar um arquivo chamado `.gitignore` na raiz da pasta do seu projeto e colocar as seguintes linhas dentro dele:

    ```text
    venv/
    .env
    __pycache__/
````
