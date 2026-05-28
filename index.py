import smtplib
import os
from decimal import Decimal


from dotenv import load_dotenv
from email.message import EmailMessage
from helpers.email import enviar_email
from helpers.db import criar_banco_de_dados, inserir_dados_db
from helpers.pandas_dataframe import (
    ler_csv,
    alterar_nome_e_tipo_coluna
)
load_dotenv()

EMAIL_REMETENTE = os.getenv('EMAIL_REMETENTE')
SENHA_REMETENTE = os.getenv('SENHA_REMETENTE')
EMAIL_DESTINATARIO = os.getenv('EMAIL_DESTINATARIO')
CAMINHO_CSV = os.getenv('CAMINHO_CSV')
NOME_BANCO = os.getenv('NOME_BANCO')
ARQUIVO_SCHEMA = os.getenv('ARQUIVO_SCHEMA')

if not NOME_BANCO:
    raise ValueError("A variável NOME_BANCO não foi definida no arquivo .env!")

if not os.path.exists(NOME_BANCO):
    criar_banco_de_dados(NOME_BANCO,ARQUIVO_SCHEMA)


df = ler_csv(CAMINHO_CSV)

df_tratado = alterar_nome_e_tipo_coluna(df)

inserir_dados_db(df_tratado, NOME_BANCO)

print('ATÉ AQUI OK')
print(df_tratado.info())

lucro_bruto = df_tratado['valor_total_diaria'].sum()

despesas = df_tratado['despesas'].sum()

lucro_liquido = lucro_bruto - despesas

# 20% do valor líquido
valor_reservado_investimento = lucro_liquido * Decimal('0.2') 

objetivo_final = Decimal(10000)

porcentagem = (valor_reservado_investimento / objetivo_final) * 100

print(f'O total de despesas foi de: {despesas}')
print(f'O total de lucro bruto foi de: {lucro_bruto}')
print(f'O total de lucro líquido foi de: {lucro_liquido}')
print(f'O total reservado para investimento foi de: {valor_reservado_investimento:.2f}')
print(f'Progresso da meta: {porcentagem:.2f}''%')
