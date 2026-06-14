from database import conectar
from datetime import date
from rich.console import Console
from rich.table import Table


def cadastrar_livro():
    titulo = input("Digite o título do livro: ")
    autor = input("Digite o autor do livro: ")

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute(
        "INSERT INTO livros (titulo, autor) VALUES (?, ?)",
        (titulo, autor)
    )

    conexao.commit()
    conexao.close()

    print("Livro cadastrado com sucesso!")


def listar_livros():
    console = Console()
    tabela = Table()

    conexao = conectar()
    cursor = conexao.cursor()

    try:
        opcao = int(input("1 - Todos | 2 - Disponíveis | 3 - Emprestados: "))
    except ValueError:
        print("Digite apenas números!")
        conexao.close()
        return

    match opcao:
        case 1:
            cursor.execute("SELECT * FROM livros")
        case 2:
            cursor.execute("SELECT * FROM livros WHERE disponivel = 1")
        case 3:
            cursor.execute("SELECT * FROM livros WHERE disponivel = 0")
        case _:
            print("Opção inválida!")
            conexao.close()
            return

    livros = cursor.fetchall()

    if not livros:
        if opcao == 1:
            print("Nenhum livro cadastrado :(")
        elif opcao == 2:
            print("Nenhum livro disponível :(")
        elif opcao == 3:
            print("Nenhum livro emprestado :(")
    else:
        tabela.add_column("ID:")
        tabela.add_column("Titulo:")
        tabela.add_column("Autor:")
        tabela.add_column("Disponivel:")
        for livro in livros:
            id_livro, titulo, autor, disponivel = livro
            status = "Sim" if disponivel == 1 else "Não"
            tabela.add_row(str(id_livro), titulo, autor, status)
        console.print(tabela)

    conexao.close()


def emprestar_livro():

    conexao = conectar()
    cursor = conexao.cursor()

    try:
        id_livro = int(input("Digite o ID do livro: "))
        usuario_id = int(input("Digite o ID do usuário: "))
    except ValueError:
        print("Digite apenas números!")
        conexao.close()
        return

    cursor.execute(
        "SELECT disponivel FROM livros WHERE id = ?",
        (id_livro,)
        
    )
    resultado = cursor.fetchone()

    cursor.execute(
        "SELECT id FROM usuarios WHERE id = ?",
        (usuario_id,)

    )
    idusuario = cursor.fetchone()

    data_hoje = date.today().isoformat()

    if idusuario is None:
        print("Usuário não existe.")
        conexao.close()
        return

    if resultado is None:
        print("Livro não existe.")
        conexao.close()
        return

    if resultado[0] == 0:
        print("Livro já está emprestado.")
        conexao.close()
        return

    cursor.execute(
        "UPDATE livros SET disponivel = 0 WHERE id = ?",
        (id_livro,)
    )
    cursor.execute(
        "INSERT INTO emprestimos (livro_id, usuario_id, data_emprestimo) VALUES (?, ?, ?)",
        (id_livro, usuario_id, data_hoje)
    )
    conexao.commit()
    conexao.close()

    print("Livro emprestado com sucesso!")


def devolver_livro():

    conexao = conectar()
    cursor = conexao.cursor()

    try:
        id_livro = int(input("Digite o ID do livro: "))
    except ValueError:
        print("Digite apenas números!")
        conexao.close()
        return

    cursor.execute(
        "SELECT disponivel FROM livros WHERE id = ?",
        (id_livro,)
    )

    resultado = cursor.fetchone()

    if resultado is None:
        print("Livro não existe.")
        conexao.close()
        return

    if resultado[0] == 1:
        print("Livro já está disponível.")
        conexao.close()
        return

    cursor.execute(
        "UPDATE livros SET disponivel = 1 WHERE id = ?",
        (id_livro,)
    )

    data_devolucao = date.today().isoformat()

    cursor.execute(
        "UPDATE emprestimos SET data_devolucao = ? WHERE livro_id = ? AND data_devolucao IS NULL ",
        (data_devolucao, id_livro)
    )

    conexao.commit()
    conexao.close()

    print("Livro devolvido com sucesso!")