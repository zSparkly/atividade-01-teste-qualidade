# Inclusão de Usuários · Atividade Avaliativa 01

- [Relatório em PDF](atividade-01-daniel-moura.pdf) com as cinco questões respondidas.
- [Declaração de uso de IA e prompts](PROMPTS.md).
- [Relatório de impressão do TestLink](testlink/relatorio-execucao-testlink.pdf) com os três casos e seus resultados.

## Reproduzir a aplicação e os testes

Use Python 3.12. Na pasta do repositório, execute:

```powershell
cd reproducao
python app.py --db caso.sqlite3
```

Abra http://127.0.0.1:8765, entre com **operador** e **Operador123** e escolha **Inclusão Usuários**. Use um banco novo para cada caso manual. Em outro terminal, na pasta `reproducao`, execute `python verificar_banco.py caso.sqlite3` para conferir os registros.

Encerre a aplicação com Ctrl+C antes de rodar os três casos automatizados. O executor usa um banco descartável por caso e gera `resultado-http.json`.

```powershell
python executar_casos.py
```

Para registrar uma nova execução, use uma instância TestLink 1.9.20 com XML-RPC ativo e uma conta com permissão para criar projeto, suíte, plano, build e casos:

```powershell
$env:TESTLINK_URL = 'http://127.0.0.1:8766/lib/api/xmlrpc/v1/xmlrpc.php'
$env:TESTLINK_KEY = '<chave da sua conta>'
$env:TESTLINK_AUTHOR = 'admin'
python publicar_testlink.py
```

O script publica os resultados no plano **Aceitação**, build **Referencia-1.0**, e gera `resultado-testlink.json` com os IDs da nova execução.

A execução original usou TestLink 1.9.20, PHP 8.4.16 e MySQL 8.4.13. Na cópia local, foi aplicada a [correção de sintaxe do XML-RPC](https://github.com/TestLinkOpenSourceTRMS/testlink-code/pull/407).
