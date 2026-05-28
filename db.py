import sqlite3

def criar_banco_de_dados():
    nome_banco = "diarias_uber.db"
    arquivo_schema = "schema.sql"
    
    try:

        with open(arquivo_schema, "r", encoding="utf-8") as f:
            script_sql = f.read()

        with sqlite3.connect(nome_banco) as conexao:
            cursor = conexao.cursor()
        

        
        # 3. Executa todo o script SQL de uma vez só
            cursor.executescript(script_sql)
        
        # Salva as alterações
            conexao.commit()
            print(f"✨ Banco de dados '{nome_banco}' criado e tabelas estruturadas com sucesso!")
        
    except FileNotFoundError:
        print(f"❌ Erro: O arquivo '{arquivo_schema}' não foi encontrado na pasta atual.")
    except sqlite3.Error as e:
        print(f"❌ Erro do SQLite: {e}")

# Executa a função
if __name__ == "__main__":
    criar_banco_de_dados()