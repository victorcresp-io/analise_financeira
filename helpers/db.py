# Funções para o banco de dados

import os
import sqlite3

def criar_banco_de_dados(NOME_BANCO, ARQUIVO_SCHEMA):    
    try:
        with open(ARQUIVO_SCHEMA, "r", encoding="utf-8") as f:
            script_sql = f.read()

        with sqlite3.connect(NOME_BANCO) as conexao:
            cursor = conexao.cursor()
        
        # 3. Executa todo o script SQL de uma vez só
            cursor.executescript(script_sql)
        
        # Salva as alterações
            conexao.commit()
            print(f"✨ Banco de dados '{NOME_BANCO}' criado e tabelas estruturadas com sucesso!")
        
    except FileNotFoundError:
        print(f"❌ Erro: O arquivo '{ARQUIVO_SCHEMA}' não foi encontrado na pasta atual.")
    except sqlite3.Error as e:
        print(f"❌ Erro do SQLite: {e}")

# Função para inserir os dados do Dataframe pandas para o DB.
def inserir_dados_db(df, NOME_BANCO):
    try:
        with sqlite3.connect(NOME_BANCO) as conexao:
            
            # 2. Insere os dados do DataFrame na tabela existente
            df.to_sql(
                name="diarias",        # Nome da tabela que já existe no banco
                con=conexao,           # A conexão ativa
                if_exists="append",    # CRUCIAL: 'append' faz o INSERT das linhas mantendo o que já estava lá
                index=False            # Impede o Pandas de criar uma coluna extra para o índice
            )
            
        print("🚀 Dados inseridos com sucesso na tabela existente!")

    except sqlite3.Error as e:
        print(f"❌ Erro ao inserir dados no SQLite: {e}")