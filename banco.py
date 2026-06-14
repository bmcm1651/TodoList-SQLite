import sqlite3
import os

CAMINHO_BANCO = os.path.join(
    os.path.dirname(__file__),
    "tarefas.db"
)

def conectar():
    return sqlite3.connect(CAMINHO_BANCO)

def criar_tabela():
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS tarefas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        concluida INTEGER DEFAULT 0
    )
    """)
    conexao.commit()
    conexao.close()

def adicionar_tarefa(nome):
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute(
        "INSERT INTO tarefas (nome) VALUES (?)",
        (nome,)
    )
    conexao.commit()
    conexao.close()

def listar_tarefas():
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("SELECT * FROM tarefas")
    tarefas = cursor.fetchall()
    conexao.close()
    return tarefas

def concluir_tarefa(id_tarefa):
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute(
        "UPDATE tarefas SET concluida = 1 WHERE id = ?",
        (id_tarefa,)
    )
    conexao.commit()
    conexao.close()

def deletar_tarefa(id_tarefa):
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute(
        "DELETE FROM tarefas WHERE id = ?",
        (id_tarefa,)
    )
    conexao.commit()
    conexao.close()