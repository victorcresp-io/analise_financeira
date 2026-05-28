#  Funções que ajudam no código

import smtplib
import pandas as pd
from decimal import Decimal
from datetime import datetime

def enviar_email(EMAIL_REMETENTE, SENHA_REMETENTE, msg):
    try:
        print("Conectando ao servidor...")
    # Usamos a porta 465 para conexões SSL diretas
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
            smtp.login(EMAIL_REMETENTE, SENHA_REMETENTE)
            print("Autenticado com sucesso! Enviando...")
            smtp.send_message(msg)
            print("E-mail enviado com sucesso!")
    except Exception as e:
        print(f"Erro ao enviar e-mail: {e}")

# Leitura do csv
def ler_csv(CAMINHO_CSV):
    df = pd.read_csv(CAMINHO_CSV)

    return df

#Alterar nome e tipo das colunas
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
        "motivo_despesa": str
    }

    df = df.rename(columns=novos_nomes)
    df = df.astype(novos_tipos)
    df['valor_total_diaria'] = df['valor_total_diaria'].astype(str).map(Decimal)
    df['data'] = pd.to_datetime(df['data'], format='%m/%d/%Y')

    return df