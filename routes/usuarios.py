from flask import Blueprint, render_template, request, redirect, url_for
from database import conectar

usuarios_bp = Blueprint("usuarios", __name__)


@usuarios_bp.route("/usuarios")
def listar():
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("SELECT * FROM usuarios")
    lista = cursor.fetchall()
    conexao.close()
    return render_template("usuarios/listar.html", usuarios=lista)


@usuarios_bp.route("/cadastrar_usuario", methods=["GET", "POST"])
def cadastrar():
    if request.method == "POST":
        nome = request.form["nome"]
        conexao = conectar()
        cursor = conexao.cursor()
        cursor.execute("INSERT INTO usuarios (nome) VALUES (?)", (nome,))
        conexao.commit()
        conexao.close()
        return redirect(url_for("usuarios.listar"))
    return render_template("usuarios/cadastrar.html")
