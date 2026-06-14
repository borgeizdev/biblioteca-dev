import sqlite3

def criar_tabelas():
    # conectando banco 
    conexao = sqlite3.connect("banco.db")
    cursor = conexao.cursor()

    # criacao das tabelas, livros, emprestimos e usuarios
    cursor.execute("""CREATE TABLE IF NOT EXISTS livros (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                titulo TEXT NOT NULL,
                autor TEXT NOT NULL,
                disponivel INTEGER NOT NULL DEFAULT 1    
                )""")

    cursor.execute("""CREATE TABLE IF NOT EXISTS usuarios (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL
                )""")

    cursor.execute("""CREATE TABLE IF NOT EXISTS emprestimos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                livro_id INTEGER NOT NULL,
                usuario_id INTEGER NOT NULL,
                data_emprestimo TEXT NOT NULL,
                data_devolucao TEXT,

                FOREIGN KEY (livro_id) REFERENCES livros(id),
                FOREIGN KEY (usuario_id) REFERENCES usuarios(id)
                )""")

    conexao.commit()
    conexao.close()
    

def conectar():
    return sqlite3.connect("banco.db")