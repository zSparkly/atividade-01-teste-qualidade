# Registro de uso de IA e prompts de reprodução

**Ferramenta utilizada** OpenAI Codex.

## Pedido original empregado

> faça meu trabalho da pós graduação, fale que eu utilizei IA e faça os prompts de força inteligente pra demonstrar que eu tenho conhecimento da matéria, mas faça os prompts de forma que se ele fizer na máquina dele ele consiga recriar a mesma aplicação. utilize o testlink pra fazer os testes de caso de uso conforme pedido

O pedido veio acompanhado do PDF com a história, os sete critérios de aceitação e as cinco questões. Os prompts abaixo foram preparados durante o trabalho para reprodução e revisão. Para obter os mesmos arquivos e o mesmo comportamento, forneça também o ZIP da entrega. Uma geração independente a partir dos requisitos pode produzir uma implementação diferente.

## Prompt 1 · Reproduzir a aplicação entregue

```text
Use o ZIP desta atividade e o PDF do enunciado como entradas. Extraia o ZIP em uma pasta nova. Identifique app.py, verificar_banco.py, executar_casos.py e o README. Preserve o código para manter esta mesma implementação. Use Python 3.12 e SQLite da biblioteca padrão. Na pasta extraída, execute python app.py --db reproducao.sqlite3 e acesse http://127.0.0.1:8765. Entre com operador / Operador123 e abra Inclusão Usuários. Confirme a exibição de Nome, E-mail e Senha.

Audite o contrato contra o código. O login define uma sessão local. GET /usuarios/novo abre o formulário após login. POST /usuarios/novo recebe nome, email e senha. Ausência ou espaços isolados geram HTTP 400 com mensagem do campo. Nome é aparado e exige três caracteres. E-mail exige parte local, @ e domínio com segmentos não vazios separados por ponto. Senha exige oito caracteres, uma letra e um dígito. Compare os e-mails usando casefold e garanta unicidade no banco. Duplicidade gera HTTP 409. Sucesso gera HTTP 201 com confirmação e ID persistido. As falhas de validação preservam o estado do banco. Explique a diferença entre controlar a mensagem e verificar a gravação, usando exemplos de entradas e saídas desta implementação.
```

## Prompt 2 · Revisar técnicas de teste e análise de risco

```text
Leia a história de inclusão de usuários e CA01–CA07 no PDF. Confronte cada linha da matriz em ATIVIDADE.md com esses critérios. Para presença, formato e duplicidade, declare a partição representada pelo dado. Para limites, justifique as fronteiras 2/3/4 para nome após trim e 7/8/9 para senha com letra e número. Construa uma tabela de decisão com validade dos dados, existência do e-mail, gravação, mensagem e ID. Explique por que a existência do e-mail é irrelevante quando os dados já são inválidos. Relacione CA04, CA06 e CA07 à probabilidade de ocorrência e ao impacto sobre integridade, caminho principal e efeitos colaterais. Trate a falha relatada no PDF como observação do enunciado. Compare com a execução real na aplicação de referência somente se houver evidência.
```

## Prompt 3 · Reexecutar e conferir no TestLink

```text
Use o README e os três casos de executar_casos.py da entrega. Feche a instância da aplicação na porta 8765 antes da execução automatizada. Execute os casos com bancos descartáveis e capture os códigos HTTP, mensagens, IDs e linhas persistidas. Para o caso de caixa variante, semeie a base pelo primeiro cadastro e verifique que o segundo tem 409 e preserva exatamente a linha original. Para o caso positivo, confirme que o ID mostrado identifica a linha gravada. Para senha de sete caracteres, confirme mensagem e zero linhas antes e depois.

Em uma instância TestLink 1.9.20, configure projeto e plano novos, cadastre a suíte com os passos e resultados esperados, vincule a versão 1 dos três casos a um build e publique os resultados reais. Use URL e chave da instância por variáveis de ambiente. Leia o último resultado de cada caso pela API e registre os identificadores de execução. Se o TestLink estiver indisponível, conserve o resultado HTTP separado e informe o erro observado na integração.
```

## Prompt 4 · Revisar com o material da disciplina

### Papel

Atue como analista de testes revisando uma atividade acadêmica de QA.

### Contexto e entradas

Use o enunciado da Atividade Avaliativa 01, os oito PDFs de aula e os arquivos ATIVIDADE.md, resultado-http.json e resultado-testlink.json. Use as aulas como referência metodológica e use o enunciado para determinar o escopo da avaliação.

### Objetivo e diretrizes

Verifique a adequação das cinco respostas. Na estratégia, diferencie tipos e níveis de teste e inclua critérios de entrada e saída. Na modelagem, explicite partições e use três pontos por fronteira. Na tabela de decisão, associe cada combinação de condições às ações e aos cenários. Nos casos concretos, fixe dados, pré-condições e resultados por passo. Na análise de risco, considere impacto e probabilidade. No relato de defeito, informe critério violado, reprodução, comportamento observado no enunciado, comportamento esperado e severidade.

### Saída e critérios de qualidade

Gere uma versão revisada das cinco respostas com rastreabilidade até CA01–CA07. Confira a contagem da matriz e dos resultados, preserve IDs validados no TestLink e identifique quais cenários permanecem a executar. Atribua à aplicação de referência somente as observações sustentadas pelos registros. Mantenha o pedido original e identifique este prompt como roteiro de revisão elaborado durante o trabalho.
