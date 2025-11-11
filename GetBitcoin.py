import requests
from datetime import datetime
import pandas as pd

def get_bitcoin_df():
    # URL da para obter o preço do Bitcoin
    url = "https://api.coinbase.com/v2/prices/spot"

    # Requisição GET para a API
    response = requests.get(url)
    data = response.json()
    # Extrair os dados que eu quero
    preco = float(data['data']['amount'])
    ativo = data['data']['base']
    moeda = data['data']['currency']
    horario_de_coleta = datetime.now()

    df = pd.DataFrame([{
        'ativo': ativo,
        'preco': preco,
        'moeda': moeda,
        'horario_coleta': horario_de_coleta
    }])

    return df