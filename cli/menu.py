from livros import (cadastrar_livro, listar_livros, emprestar_livro, devolver_livro)
from usuarios import (cadastrar_usuario, listar_usuario)
from emprestimos import (listar_emprestimos)

def menu():
    while True:
        print("""
-----BIBLIOTECA DO GUI-----
1 - Cadastrar usuário
2 - Cadastrar livro
3 - Emprestar livro
4 - Devolver livro
5 - Listar livros
6 - Listar usuários
7 - Listar empréstimos
0 - Sair
""")

        try:
            opcao = int(input("Escolha: "))
        except ValueError:
            print("Digite apenas números!")
            continue

        match opcao:
            case 1:

                cadastrar_usuario()
            case 2:

                cadastrar_livro()
            case 3:

                emprestar_livro()
            case 4:

                devolver_livro()
            case 5:
                 
                listar_livros()
            case 6:

                listar_usuario()
            case 7:

                listar_emprestimos()
            case 0:
                break

            case _:
                print("Opção inválida")