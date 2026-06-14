from flask import Blueprint, render_template, request, redirect, url_for
from database import conectar

livros_bp = Blueprint("livros", __name__)


@livros_bp.route("/livros")
def listar():
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("SELECT * FROM livros")
    lista = cursor.fetchall()
    conexao.close()
    return render_template("livros/listar.html", livros=lista)


@livros_bp.route("/cadastrar_livro", methods=["GET", "POST"])
def cadastrar():
    if request.method == "POST":
        titulo = request.form["titulo"]
        autor = request.form["autor"]
        conexao = conectar()
        cursor = conexao.cursor()
        cursor.execute("INSERT INTO livros (titulo, autor) VALUES (?, ?)", (titulo, autor))
        conexao.commit()
        conexao.close()
        return redirect(url_for("livros.listar"))
    return render_template("livros/cadastrar.html")
