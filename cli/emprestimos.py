from database import conectar
from rich.console import Console
from rich.table import Table

def listar_emprestimos():
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""SELECT emprestimos.id, livros.titulo, usuarios.nome, 
    emprestimos.data_emprestimo, emprestimos.data_devolucao FROM emprestimos JOIN livros ON 
    emprestimos.livro_id = livros.id JOIN usuarios ON emprestimos.usuario_id = usuarios.id""")

    emprestimos = cursor.fetchall()

    if not emprestimos:
        print("Nenhum emprestimo realizado.")
        conexao.close()
        return

    console = Console()
    tabela = Table()

    tabela.add_column("ID")
    tabela.add_column("Título")
    tabela.add_column("Usuário")
    tabela.add_column("Data Empréstimo")
    tabela.add_column("Data Devolução")

    for emp in emprestimos:
        id_emp, titulo, nome, data_emp, data_dev = emp
        tabela.add_row(str(id_emp), titulo, nome, data_emp, data_dev or "Em aberto")

    console.print(tabela)
    conexao.close()