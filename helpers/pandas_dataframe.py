#  Funções que ajudam no código

import pandas as pd
from decimal import Decimal
from datetime import datetime

# Leitura do csv
def ler_csv(CAMINHO_CSV):
    df = pd.read_csv(CAMINHO_CSV)

    return df

# Alterar nome e tipo das colunas
def alterar_nome_e_tipo_coluna(df):
    novos_nomes = {
        "Timestamp": "data_registro",
        "Valor total feito": "valor_total_diaria",
        "Data": "data",
        "Despesa do dia": "despesas",
        "Motivo da despesa": "motivo_despesa"
    }

    novos_tipos = {
        "despesas": str,
        "motivo_despesa": str,
        "despesas": float,
        "valor_total_diaria": float
    }

    df = df.rename(columns=novos_nomes)
    df = df.astype(novos_tipos)
    
    df['data'] = pd.to_datetime(df['data'], format='%m/%d/%Y')

    return df