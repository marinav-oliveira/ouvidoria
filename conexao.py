import mysql.connector
from config import *

#Inicializa a conexao com o banco de dados utilizando as configuracoes definidas no arquivo config.py
def conectar():
    try:
        return mysql.connector.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_DATABASE
        )
    except mysql.connector.Error as erro:
        print(f"Erro ao conectar ao banco: {erro}")
        return None