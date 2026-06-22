from stellar_sdk import Keypair, Server, Network
import requests
import time

def create_stellar_wallet():
    """Gera um novo par de chaves (Pública e Privada) na rede Stellar."""
    keypair = Keypair.random()
    return keypair.public_key, keypair.secret

def fund_wallet_with_friendbot(public_key):
    """Aciona o Friendbot da Stellar Testnet para depositar fundos fictícios (XLM) na carteira recém-criada."""
    url = f"https://friendbot.stellar.org/?addr={public_key}"
    response = requests.get(url)
    return response.status_code == 200

def get_wallet_balance(public_key):
    """Consulta o saldo atual da carteira na Testnet."""
    server = Server("https://horizon-testnet.stellar.org")
    try:
        account = server.accounts().account_id(public_key).call()
        for balance in account['balances']:
            if balance['asset_type'] == 'native':
                return float(balance['balance'])
        return 0.0
    except Exception as e:
        # Conta pode não existir ainda se o Friendbot não terminou
        return 0.0

def simulate_microcredit_loan(public_key, amount):
    """
    Simula a lógica do Smart Contract/RWA:
    O lojista tokeniza o estoque, e a plataforma envia o microcrédito.
    No MVP, vamos apenas simular um delay e considerar aprovado o valor calculado.
    """
    time.sleep(2) # Simula o tempo de processamento da Blockchain
    return True
