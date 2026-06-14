from flask import Flask, render_template
from database import conectar, criar_tabelas
from routes.livros import livros_bp
from routes.usuarios import usuarios_bp
from routes.emprestimos import emprestimos_bp

criar_tabelas()

app = Flask(__name__)
app.register_blueprint(livros_bp)
app.register_blueprint(usuarios_bp)
app.register_blueprint(emprestimos_bp)


@app.route("/")
def index():
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("SELECT COUNT(*) FROM livros")
    total_livros = cursor.fetchone()[0]
    cursor.execute("SELECT COUNT(*) FROM livros WHERE disponivel = 1")
    disponiveis = cursor.fetchone()[0]
    cursor.execute("SELECT COUNT(*) FROM usuarios")
    total_usuarios = cursor.fetchone()[0]
    cursor.execute("SELECT COUNT(*) FROM emprestimos WHERE data_devolucao IS NULL")
    em_aberto = cursor.fetchone()[0]
    conexao.close()
    return render_template("index.html", total_livros=total_livros, disponiveis=disponiveis,
                           total_usuarios=total_usuarios, em_aberto=em_aberto)


if __name__ == "__main__":
    app.run(debug=True)
