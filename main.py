import os
from supabase import create_client, client
from dotenv import load_dotenv
import requests

# Carrega as variáveis do arquivo .env
load_dotenv()

# Pega as variáveis de ambiente
supabase_url = os.environ.get("SUPABASE_URL")
supabase_key = os.environ.get("SUPABASE_KEY")

# Verifica se o import OS está conseguindo capturar os dados do .ENV
if not supabase_url or not supabase_key:
    print("ERRO: URL OU KEY não encontradas no .ENV")
    exit(1)

# Inicia o Cliente Supabase
supabase: client = create_client(supabase_url, supabase_key)
print("Conexão com o Supabase configurada!")

# Função que realiza a busca no Supabase
def buscar_contatos():
    try:
        # Faz o "Select * from contatos" no banco de dados
        resposta = supabase.table("contatos").select("*").execute()
        contatos = resposta.data
        return contatos[:3]  #  Retorna os registros encontrados até 3
    
    except Exception as e:
        print(f"Erro ao buscar dados no Supase: {e}")
        return []
    
def enviar_mensagem_zap(numero, nome):
    # Credenciais da z-api do env
    instance_id = os.environ.get("ZAPI_INSTANCE_ID")
    token = os.environ.get("ZAPI_TOKEN")
    client_token = os.environ.get("ZAPI_CLIENT_TOKEN")

    # Endpoint da Z-API
    url = f"https://api.z-api.io/instances/{instance_id}/token/{token}/send-text"

    # Cabeçalhos de autenticação
    headers = {
        "Content-Type": "application/json",
        "Client-Token": client_token
    }

    # Texto a ser Enviado
    mensagem = f"Olá, {nome} tudo bem com você?"

    # Requisição (payload)
    payload = {
        "phone": numero,
        "message": mensagem
    }

    # Tratamento de Erros para manutenção
    try:
        # Disparo de requisição HTTP POST
        resposta = requests.post(url, json=payload, headers=headers)
        # 200 de Status, significa que a API funcionou
        if resposta.status_code == 200:
            print("Mensagem enviada com total sucesso!")
            return True
        else:
            print(f"Falha no envio para {nome}: Status {resposta.status_code} - {resposta.text}")
            return False
    except Exception as e:
        print(f"erro de Conexão ao tentar usar Z-API")
        return False
    
if __name__ == "__main__":
    print("Iniciando Sistema")

    lista_contatos = buscar_contatos() # Busca os contatos no banco

    if not lista_contatos: # Verifica se a lista retornada está vazia
        print("Lista Vazia. Nenhum contato encontrado!")
    else: 
        print(f"Encontrado(s) {len(lista_contatos)} contatos(s). Iniciando envios.")
        # Loop percorre cada dicionário dentro da lista
        for contato in lista_contatos:
            # Extrai os dados do dicionário com as chaves exatas do seu banco
            nome = contato.get("nome")
            telefone = contato.get("telefone")
            # Chama função de envio passando as variáveis
            enviar_mensagem_zap(telefone, nome)

    print("Processo Encerrado!")