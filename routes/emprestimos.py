from flask import Blueprint, render_template, request, redirect, url_for
from database import conectar
from datetime import date

emprestimos_bp = Blueprint("emprestimos", __name__)


@emprestimos_bp.route("/emprestimos")
def listar():
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("""SELECT emprestimos.id, livros.titulo, usuarios.nome,
    emprestimos.data_emprestimo, emprestimos.data_devolucao FROM emprestimos
    JOIN livros ON emprestimos.livro_id = livros.id
    JOIN usuarios ON emprestimos.usuario_id = usuarios.id""")
    lista = cursor.fetchall()
    conexao.close()
    return render_template("emprestimos/listar.html", emprestimos=lista)


@emprestimos_bp.route("/emprestar", methods=["GET", "POST"])
def emprestar():
    conexao = conectar()
    cursor = conexao.cursor()
    if request.method == "POST":
        livro_id = request.form["livro_id"]
        usuario_id = request.form["usuario_id"]
        cursor.execute("UPDATE livros SET disponivel = 0 WHERE id = ?", (livro_id,))
        cursor.execute(
            "INSERT INTO emprestimos (livro_id, usuario_id, data_emprestimo) VALUES (?, ?, ?)",
            (livro_id, usuario_id, date.today().isoformat())
        )
        conexao.commit()
        conexao.close()
        return redirect(url_for("emprestimos.listar"))
    cursor.execute("SELECT id, titulo, autor FROM livros WHERE disponivel = 1")
    livros = cursor.fetchall()
    cursor.execute("SELECT * FROM usuarios")
    usuarios = cursor.fetchall()
    conexao.close()
    return render_template("emprestimos/emprestar.html", livros=livros, usuarios=usuarios)


@emprestimos_bp.route("/devolver", methods=["GET", "POST"])
def devolver():
    conexao = conectar()
    cursor = conexao.cursor()
    if request.method == "POST":
        livro_id = request.form["livro_id"]
        cursor.execute("UPDATE livros SET disponivel = 1 WHERE id = ?", (livro_id,))
        cursor.execute(
            "UPDATE emprestimos SET data_devolucao = ? WHERE livro_id = ? AND data_devolucao IS NULL",
            (date.today().isoformat(), livro_id)
        )
        conexao.commit()
        conexao.close()
        return redirect(url_for("emprestimos.listar"))
    cursor.execute("SELECT id, titulo, autor FROM livros WHERE disponivel = 0")
    livros = cursor.fetchall()
    conexao.close()
    return render_template("emprestimos/devolver.html", livros=livros)
