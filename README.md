# Biblioteca Dev

Sistema de gerenciamento de biblioteca construído com Flask e SQLite.

## Funcionalidades

- Cadastrar e listar livros
- Cadastrar e listar usuários
- Emprestar e devolver livros
- Painel com resumo geral (livros, disponíveis, usuários, empréstimos em aberto)

## Tecnologias

- Python 3.11+
- Flask
- SQLite3
- Bootstrap 5

## Estrutura do projeto

```
bibliotecaPy/
  app.py              # Inicialização do app e rota principal
  database.py         # Conexão e criação das tabelas
  banco.db            # Banco de dados SQLite (gerado automaticamente)
  routes/
    livros.py         # Rotas de livros
    usuarios.py       # Rotas de usuários
    emprestimos.py    # Rotas de empréstimos
  templates/
    base.html         # Layout base com sidebar
    index.html        # Painel principal
    livros/
      listar.html
      cadastrar.html
    usuarios/
      listar.html
      cadastrar.html
    emprestimos/
      listar.html
      emprestar.html
      devolver.html
  cli/                # Versão original em terminal (descontinuada)
```

## Como rodar

1. Clone o repositório e entre na pasta:
   ```bash
   cd bibliotecaPy
   ```

2. Crie e ative um ambiente virtual:
   ```bash
   python -m venv venv
   venv\Scripts\activate   # Windows
   source venv/bin/activate # Linux/Mac
   ```

3. Instale as dependências:
   ```bash
   pip install flask
   ```

4. Inicie o servidor:
   ```bash
   python app.py
   ```

5. Acesse no navegador: [http://127.0.0.1:5000](http://127.0.0.1:5000)

## Rotas

| Método | Rota               | Descrição              |
|--------|--------------------|------------------------|
| GET    | `/`                | Painel principal       |
| GET    | `/livros`          | Lista todos os livros  |
| GET/POST | `/cadastrar_livro` | Cadastra um livro    |
| GET    | `/usuarios`        | Lista todos os usuários|
| GET/POST | `/cadastrar_usuario` | Cadastra um usuário |
| GET    | `/emprestimos`     | Lista todos os empréstimos |
| GET/POST | `/emprestar`     | Realiza um empréstimo  |
| GET/POST | `/devolver`      | Registra uma devolução |
