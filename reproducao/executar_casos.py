from contextlib import closing
import json
import re
import sqlite3
import subprocess
import sys
import time
from datetime import datetime
from http.cookiejar import CookieJar
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import HTTPCookieProcessor, build_opener

ROOT = Path(__file__).resolve().parent
BASE = "http://127.0.0.1:8765"
PRE = ("Aplicação local em http://127.0.0.1:8765, banco SQLite novo por caso. "
       "Entrar com operador / Operador123, abrir Inclusão Usuários e verificar Nome, E-mail e Senha.")
CASES = [
    ("[CA04 - Teste 2] Rejeitar duplicado com caixa diferente",
     "Verificar unicidade sem distinção de caixa.",
     [
         ("Cadastrar Ana Souza, usuario@empresa.com, Abcd1234.", "HTTP 201, confirmação e ID."),
         ("Abrir Novo cadastro e cadastrar Bruno Lima, USUARIO@EMPRESA.COM, Abcd1234.",
          "HTTP 409 e E-mail já cadastrado. Sem novo ID."),
         ("Consultar com python verificar_banco.py <arquivo SQLite>.", "Somente a linha original, com o mesmo ID.")
     ]),
    ("[CA06 - Teste 1] Confirmar gravação e devolver identificador",
     "Conferir a correspondência entre sucesso e persistência.",
     [
         ("Cadastrar nome ' Ana ', ana@empresa.com, Abcd1234.", "HTTP 201, confirmação e ID inteiro positivo."),
         ("Consultar com python verificar_banco.py <arquivo SQLite>.",
          "Uma linha com ID retornado, nome Ana e e-mail ana@empresa.com.")
     ]),
    ("[CA07 - Teste 1] Rejeitar senha inválida sem gravar",
     "Conferir a ausência de gravação após rejeição.",
     [
         ("Consultar com python verificar_banco.py <arquivo SQLite>.", "Zero linhas."),
         ("Cadastrar Ana Souza, ana@empresa.com, Abc1234.",
          "HTTP 400, mensagem da regra de senha (8 caracteres, letra e número), sem confirmação nem ID."),
         ("Repetir a consulta ao banco.", "Zero linhas.")
     ]),
]


def run(index, db_file):
    client = build_opener(HTTPCookieProcessor(CookieJar()))

    def request(path, **data):
        try:
            response = client.open(BASE + path, urlencode(data).encode() if data else None, timeout=3)
        except HTTPError as exc:
            response = exc
        with response:
            return response.code, response.read().decode()

    for attempt in range(50):
        try:
            status, page = request("/")
            break
        except OSError:
            if attempt == 49:
                raise
            time.sleep(.1)
    assert status == 200 and "<h1>Entrar</h1>" in page
    status, page = request("/entrar", login="operador", senha="Operador123")
    assert status == 200 and 'href="/usuarios/novo"' in page
    status, page = request("/usuarios/novo")
    assert status == 200 and all(f'name="{field}"' in page for field in ("nome", "email", "senha"))

    def register(nome, email, senha):
        return request("/usuarios/novo", nome=nome, email=email, senha=senha)

    def rows():
        with closing(sqlite3.connect(db_file)) as db:
            return db.execute("SELECT id,nome,email FROM usuarios ORDER BY id").fetchall()

    def get_id(status, page):
        assert status == 201 and "Usuário cadastrado com sucesso" in page
        match = re.search(r"<p>ID: ([1-9][0-9]*)</p>", page)
        assert match, "Confirmação sem ID válido"
        return int(match[1])

    assert rows() == []
    if index == 0:
        identifier = get_id(*register("Ana Souza", "usuario@empresa.com", "Abcd1234"))
        status, page = request("/usuarios/novo")
        assert status == 200
        status, page = register("Bruno Lima", "USUARIO@EMPRESA.COM", "Abcd1234")
        assert status == 409 and "E-mail já cadastrado." in page and "<p>ID:" not in page
        assert rows() == [(identifier, "Ana Souza", "usuario@empresa.com")]
        return f"Primeira requisição HTTP 201 (ID {identifier}); segunda HTTP 409; banco preservou apenas a linha original."
    if index == 1:
        identifier = get_id(*register(" Ana ", "ana@empresa.com", "Abcd1234"))
        assert rows() == [(identifier, "Ana", "ana@empresa.com")]
        return f"HTTP 201; confirmação e linha no banco com ID {identifier}; nome salvo como Ana."
    status, page = register("Ana Souza", "ana@empresa.com", "Abc1234")
    assert status == 400 and "Senha deve conter pelo menos 8 caracteres, uma letra e um número." in page
    assert "<p>ID:" not in page and rows() == []
    return "HTTP 400; mensagem de senha exibida; zero linhas antes e depois."


if __name__ == "__main__":
    results = []
    for index, (title, _, _) in enumerate(CASES):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "caso.sqlite3"
            server = subprocess.Popen([sys.executable, str(ROOT / "app.py"), "--db", str(path)],
                                      stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            try:
                notes = run(index, path)
                result = "p"
            except Exception as exc:
                notes = f"{type(exc).__name__}: {exc}"
                result = "f"
            finally:
                server.terminate()
                server.wait(timeout=5)
            results.append({"titulo": title, "status": result, "observado": notes})
    evidence = {"executado_em": datetime.now().astimezone().isoformat(timespec="seconds"),
                "ambiente": BASE, "casos": results}
    output = json.dumps(evidence, ensure_ascii=False, indent=2)
    (ROOT / "resultado-http.json").write_text(output + "\n", encoding="utf-8")
    print(output)
    sys.exit(any(case["status"] != "p" for case in results))

