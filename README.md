# Inclusão de Usuários · reprodução

A aplicação de referência acompanha a Atividade Avaliativa 01 da UNIPÊ. Use Python 3.12 em uma pasta nova. A aplicação e os scripts usam só a biblioteca padrão.

## Material da entrega

- [Relatório em PDF](atividade-01-daniel-moura.pdf) · cinco questões respondidas
- [Respostas em Markdown](ATIVIDADE.md) · versão para leitura no GitHub
- [Declaração de uso do Codex e prompts](PROMPTS.md) · pedido inicial revisado e instruções para reprodução
- [Casos e passos executáveis](executar_casos.py) · CA04, CA06 e CA07
- [Suíte exportada do TestLink em XML](testlink/suite-inclusao-usuarios.xml) · três casos com pré-condições, passos e resultados esperados, para importação em outra instância
- [Matriz de execução exportada do TestLink em XLS](testlink/resultado-execucao.xls) · resultados do plano Aceitação, build Referencia-1.0
- [Evidência do TestLink em JSON](resultado-testlink.json) · três casos aprovados, com os IDs de execução
- [Resultado HTTP e verificação da persistência](resultado-http.json) · resultado observado na aplicação local

## Abrir a aplicação

```powershell
python app.py --db caso.sqlite3
```

Abra http://127.0.0.1:8765 e entre com **operador** e **Operador123**. Selecione **Inclusão Usuários**. Use um nome de arquivo de banco novo para cada caso manual. Em outro terminal, execute `python verificar_banco.py caso.sqlite3` para conferir ID, nome e e-mail. Encerre o servidor com Ctrl+C. A aplicação usa uma sessão de demonstração em loopback.

## Reexecutar os três casos e registrar no TestLink

Com a porta 8765 livre, execute:

```powershell
python executar_casos.py
```

O executor abre e encerra um servidor para cada caso, com banco descartável, e grava `resultado-http.json`. Ele verifica as mensagens e o estado persistido. A matriz da atividade contém também os cenários modelados para ciclos posteriores.

Em uma instância TestLink 1.9.20 com XML-RPC habilitado, use uma chave de API de uma conta com permissão para criar projeto, suíte, plano, build e casos, e publicar resultados. Troque os valores de exemplo abaixo:

```powershell
$env:TESTLINK_URL = 'http://127.0.0.1:8766/lib/api/xmlrpc/v1/xmlrpc.php'
$env:TESTLINK_KEY = '<chave da sua conta>'
$env:TESTLINK_AUTHOR = 'admin'
python publicar_testlink.py
```

O script cria um projeto com sufixo de data e hora, publica os resultados produzidos pelo executor e consulta a última execução de cada caso. Na interface do TestLink, selecione o projeto informado no JSON, o plano **Aceitação** e o build **Referencia-1.0** para consultar as execuções. Os JSONs fornecidos guardam a evidência original. Ao repetir a execução, os scripts os substituem.

A execução original usou o TestLink 1.9.20 da ramificação `testlink_1_9_20_fixed`, PHP 8.4.16 e MySQL 8.4.13. Na cópia local do TestLink, foi necessário corrigir o erro de digitação `(arrya)` para `(array)` em `lib/api/xmlrpc/v1/xmlrpc.class.php`. Essa correção está documentada no projeto oficial. [TestLink](https://github.com/TestLinkOpenSourceTRMS/testlink-code/tree/testlink_1_9_20_fixed) · [Correção XML-RPC](https://github.com/TestLinkOpenSourceTRMS/testlink-code/pull/407)


