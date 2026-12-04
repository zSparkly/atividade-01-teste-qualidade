from html import escape
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
import argparse
import hashlib
import os
import re
import sqlite3
from urllib.parse import parse_qs

parser = argparse.ArgumentParser()
parser.add_argument("--port", type=int, default=8765)
parser.add_argument("--db", type=Path, default=Path(__file__).with_name("usuarios.sqlite3"))
args = parser.parse_args()


def connect():
    return sqlite3.connect(args.db)


with connect() as db:
    db.execute("""CREATE TABLE IF NOT EXISTS usuarios (
        id INTEGER PRIMARY KEY, nome TEXT NOT NULL, email TEXT NOT NULL,
        email_chave TEXT NOT NULL UNIQUE, senha_hash TEXT NOT NULL
    )""")


class App(BaseHTTPRequestHandler):
    def page(self, title, body, status=200, headers=()):
        data = f"""<!doctype html><html lang="pt-BR"><meta charset="utf-8">
        <meta name="viewport" content="width=device-width">
        <title>{title}</title><style>
        body{{font:1rem system-ui;background:#edf2f6;color:#172938;padding:2rem}}
        main{{max-width:32rem;margin:auto;background:white;padding:2rem;border-radius:1rem}}
        label,input{{display:block}}input{{margin:.25rem 0 1rem;padding:.5rem;width:95%}}
        button{{background:#14504e;color:white;border:0;border-radius:.4rem;padding:.7rem 1rem}}
        a{{color:#14504e}}[role=alert]{{color:#a21d32}}
        </style><main><h1>{title}</h1>{body}</main></html>""".encode()
        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        for key, value in headers:
            self.send_header(key, value)
        self.end_headers()
        self.wfile.write(data)

    def logged(self):
        return "sessao=" + TOKEN in self.headers.get("Cookie", "").split("; ")

    def form(self, error="", status=200):
        alert = f'<p role="alert">{escape(error)}</p>' if error else ""
        self.page("Inclusão Usuários", alert + """<form method="post" novalidate>
        <label for="nome">Nome</label><input id="nome" name="nome">
        <label for="email">E-mail</label><input id="email" name="email" type="email">
        <label for="senha">Senha</label><input id="senha" name="senha" type="password">
        <button>Cadastrar</button></form>""", status)

    def do_GET(self):
        if self.path == "/":
            if self.logged():
                return self.page("Menu", '<a href="/usuarios/novo">Inclusão Usuários</a>')
            return self.page("Entrar", """<form method="post" action="/entrar">
            <label for="login">Usuário</label><input id="login" name="login">
            <label for="senha">Senha</label><input id="senha" name="senha" type="password">
            <button>Entrar</button></form>""")
        if self.path == "/usuarios/novo":
            return self.form() if self.logged() else self.page("Acesso restrito", '<a href="/">Entrar</a>', 401)
        self.page("Página inexistente", "", 404)

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        if not 0 <= length <= 65536:
            return self.page("Requisição inválida", "", 413)
        fields = parse_qs(self.rfile.read(length).decode(), keep_blank_values=True)

        def field(name):
            return fields.get(name, [""])[0]

        if self.path == "/entrar":
            if (field("login"), field("senha")) != ("operador", "Operador123"):
                return self.page("Credenciais inválidas", '<a href="/">Voltar</a>', 401)
            return self.page("Menu", '<a href="/usuarios/novo">Inclusão Usuários</a>',
                             headers=(("Set-Cookie", f"sessao={TOKEN}; HttpOnly; SameSite=Strict; Path=/"),))
        if self.path != "/usuarios/novo":
            return self.page("Página inexistente", "", 404)
        if not self.logged():
            return self.page("Acesso restrito", '<a href="/">Entrar</a>', 401)

        nome, email, senha = field("nome").strip(), field("email").strip(), field("senha")
        for value, label in [(nome, "Nome"), (email, "E-mail"), (senha, "Senha")]:
            if not value.strip():
                return self.form(f"{label} é obrigatório.", 400)
        if len(nome) < 3:
            return self.form("Nome deve conter pelo menos 3 caracteres.", 400)
        if not re.fullmatch(r"[^@\s]+@[^@.\s]+(?:\.[^@.\s]+)+", email):
            return self.form("E-mail deve ter formato válido.", 400)
        if len(senha) < 8 or not any(c.isalpha() for c in senha) or not any(c.isdecimal() for c in senha):
            return self.form("Senha deve conter pelo menos 8 caracteres, uma letra e um número.", 400)

        salt = os.urandom(16)
        digest = hashlib.pbkdf2_hmac("sha256", senha.encode(), salt, 600000)
        try:
            with connect() as db:
                cursor = db.execute(
                    "INSERT INTO usuarios (nome, email, email_chave, senha_hash) VALUES (?, ?, ?, ?)",
                    (nome, email, email.casefold(), salt.hex() + ":" + digest.hex()),
                )
                identifier = cursor.lastrowid
        except sqlite3.IntegrityError as exc:
            if exc.sqlite_errorname != "SQLITE_CONSTRAINT_UNIQUE":
                raise
            return self.form("E-mail já cadastrado.", 409)
        self.page("Usuário cadastrado com sucesso", f'<p>ID: {identifier}</p><a href="/usuarios/novo">Novo cadastro</a>', 201)


TOKEN = os.urandom(32).hex()
with HTTPServer(("127.0.0.1", args.port), App) as server:
    print(f"http://127.0.0.1:{args.port}", flush=True)
    server.serve_forever()
