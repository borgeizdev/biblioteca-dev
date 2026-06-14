from database import conectar
from rich.console import Console
from rich.table import Table

def cadastrar_usuario():
    nome = input("Digite o nome do usuário: ")

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute(
        "INSERT INTO usuarios (nome) VALUES (?)",
        (nome,)
    )

    conexao.commit()
    conexao.close()

    print("Usuário cadastrado com sucesso!")



def listar_usuario():
    console = Console()
    tabela = Table()

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("SELECT * FROM usuarios")

    usuarios = cursor.fetchall()

    if not usuarios:
        print("Nenhum usuário cadastrado.")
        conexao.close()
        return

    tabela.add_column("ID")
    tabela.add_column("Nome")

    for usuario in usuarios:
        id_usuario, nome = usuario
        tabela.add_row(str(id_usuario), nome)

    console.print(tabela)
    conexao.close()