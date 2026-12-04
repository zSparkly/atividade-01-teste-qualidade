# Teste e Qualidade de Software · Atividade Avaliativa 01

**UNIPÊ | Pós-graduação em Desenvolvimento Web Full Stack**  
**Aluno** Daniel de Oliveira Barreto Moura · **Professor** Rafael Ramos

## 1. Estratégia de testes

**a) Escopo.** Partir de uma sessão autenticada, abrir o menu Inclusão Usuários e verificar a exibição do formulário. Exercitar validações de nome, e-mail e senha, incluindo espaços, valores de fronteira e e-mails duplicados com variação de caixa. Conferir mensagens, o identificador retornado e o estado persistido antes e depois de cada submissão.

**b) Fora do escopo.** Recuperação de senha, envio de e-mail, edição e exclusão de usuários e a validação completa do login pertencem a outros fluxos. O login entra como pré-condição. Carga, segurança abrangente e compatibilidade entre navegadores ficam para ciclos específicos, pois não são condições de aceite desta história.

**c) Tipos.** Teste funcional de interface para verificar menu, campos e mensagens. No nível de integração, verificar a comunicação entre submissão e persistência para detectar gravações indevidas e sucessos sem gravação. Entre os testes relacionados a mudanças, usar confirmação para repetir o cenário que falhou após uma correção e regressão para verificar fluxos já aprovados que a mudança pode afetar, como o cadastro com e-mail inédito.

**d) Critérios críticos.** CA04 preserva a unicidade da identidade. CA07 garante que entradas inválidas não contaminem a base, inclusive quando a interface sinaliza erro. CA06 verifica o fluxo principal e a consistência entre a confirmação e a gravação. Como critérios de entrada, usar uma versão identificada, ambiente de teste disponível, base descartável e credenciais de teste. Como critérios de saída propostos, exigir aprovação dos cenários prioritários e ausência de defeito aberto de severidade alta ou crítica no fluxo. Registrar no resumo de testes o que foi executado, o que ficou pendente e os riscos residuais.

## 2. Cenários de caixa-preta

PE = particionamento de equivalência. AVL = análise de valor limite. TD = tabela de decisão. Nos cenários negativos, os demais campos são válidos e o e-mail é inédito, salvo quando a duplicidade é a condição sob teste. Em cada linha que admite variações, reiniciar a tentativa com os dados-base.

| Cenário | Técnica | Dados e resultado esperado |
|---|---|---|
| [CA01 - Teste 1] Rejeitar campo obrigatório ausente | PE | Omitir nome, e-mail e senha, um por tentativa. Exibir o erro do campo omitido, sem inserir. |
| [CA01 - Teste 2] Rejeitar campo composto por espaços | PE | Preencher cada campo isoladamente com três espaços. Exibir o erro de obrigatoriedade correspondente, sem inserir. |
| [CA02 - Teste 1] Rejeitar nome com dois caracteres úteis | AVL | Nome “ Ab ”. Após remover os espaços externos, rejeitar por comprimento. |
| [CA02 - Teste 2] Aceitar nome com três caracteres úteis | AVL | Nome “ Ana ”. Após retirar espaços externos, permitir o cadastro com os demais dados válidos. |
| [CA02 - Teste 3] Aceitar nome acima do mínimo | AVL | Nome “ Mara ” tem quatro caracteres úteis e permite o cadastro. |
| [CA03 - Teste 1] Rejeitar domínio sem ponto | PE | ana@empresa gera erro de formato. Variar com @empresa.com, ana@.com e ana@empresa. para as demais classes inválidas. |
| [CA03 - Teste 2] Aceitar e-mail com partes válidas | PE | ana@empresa.com satisfaz o formato e permite o cadastro quando inédito. |
| [CA04 - Teste 1] Rejeitar duplicado com caixa idêntica | PE | Cadastrar usuario@empresa.com e tentar repeti-lo. Rejeitar a segunda submissão. |
| [CA04 - Teste 2] Rejeitar duplicado com caixa diferente | PE | Com usuario@empresa.com existente, tentar USUARIO@EMPRESA.COM. Rejeitar e manter uma única inscrição. |
| [CA05 - Teste 1] Rejeitar senha com sete caracteres | AVL | Abc1234 contém letra e número, mas tem comprimento inferior a oito. |
| [CA05 - Teste 2] Aceitar senha com oito caracteres | AVL | Abcd1234 atinge o menor comprimento válido e contém as duas classes. |
| [CA05 - Teste 3] Rejeitar senha sem letra ou sem número | PE | Em tentativas isoladas, usar 12345678 e Abcdefgh. Rejeitar com mensagem da regra da senha. |
| [CA05 - Teste 4] Aceitar senha com nove caracteres | AVL | Abcde1234 tem nove caracteres, letra e número. |
| [CA06 - Teste 1] Confirmar gravação e devolver identificador | TD | Validações aprovadas e e-mail inédito. Confirmar sucesso e verificar a linha com o ID retornado. |
| [CA06 - Teste 2] Suprimir sucesso se o e-mail já existir | TD | Dados válidos e e-mail repetido. Exibir conflito e não retornar ID de novo cadastro. |
| [CA07 - Teste 1] Rejeitar senha inválida sem gravar | TD | Nome e e-mail inéditos válidos com senha inválida. Mensagem da senha e estado inalterado. |
| [CA07 - Teste 2] Rejeitar e-mail inválido sem gravar | TD | Nome e senha válidos com e-mail sem ponto no domínio. Mensagem do e-mail e estado inalterado. |

Para nome e senha, a análise cobre três pontos por fronteira conforme a aula de modelagem: abaixo, no mínimo e acima. Em CA01, as classes vazia e só espaços são inválidas. A classe preenchida está coberta pelo cenário CA06 - Teste 1.

### Tabela de decisão · Cadastro e persistência

| Condição ou ação | R1 · Inédito | R2 · Duplicado | R3 · Inválido |
|---|---|---|---|
| Campos passam nas regras de presença, tamanho e formato | V | V | F |
| E-mail já existe considerando variações de caixa | F | V | — |
| Gravar novo usuário e retornar confirmação com ID | Sim | Não | Não |
| Exibir mensagem de erro | Nenhuma | E-mail duplicado | Regra violada |
| Cenário representativo | CA06 - Teste 1 | CA04 - Teste 2 | CA07 - Teste 1 |

O traço indica que a existência do e-mail é irrelevante para a decisão de gravar quando outra validação já falhou.

## 3. Casos de teste completos

Os três casos são concretos. Cada um fixa a massa de dados, os passos e as verificações para permitir a repetição por outro testador.

**Pré-condição comum.** Iniciar a aplicação conforme o README com um arquivo SQLite novo para cada caso. Acessar http://127.0.0.1:8765, autenticar como operador com senha Operador123 e escolher Inclusão Usuários. Verificar que aparecem Nome, E-mail, Senha e Cadastrar.

### [CA04 - Teste 2] Rejeitar duplicado com caixa diferente

**Objetivo.** Verificar a unicidade de e-mail sem distinção de caixa.

1. Cadastrar Ana Souza, usuario@empresa.com e Abcd1234. Esperado: confirmação com ID.
2. Clicar em Novo cadastro e submeter Bruno Lima, USUARIO@EMPRESA.COM e Abcd1234. Esperado: “E-mail já cadastrado.”, HTTP 409, sem confirmação nem novo ID.
3. Consultar a base com `python verificar_banco.py caso.sqlite3`, usando o nome real do arquivo. Esperado: apenas a linha original de Ana Souza, com o mesmo ID e e-mail.

### [CA06 - Teste 1] Confirmar gravação e devolver identificador

**Objetivo.** Relacionar a confirmação exibida à linha persistida.

1. Cadastrar “ Ana ”, ana@empresa.com e Abcd1234. Esperado: HTTP 201, “Usuário cadastrado com sucesso” e ID inteiro positivo.
2. Consultar a base com `python verificar_banco.py caso.sqlite3`. Esperado: exatamente uma linha, mesmo ID da confirmação, nome “Ana” e e-mail ana@empresa.com.

### [CA07 - Teste 1] Rejeitar senha inválida sem gravar

**Objetivo.** Detectar efeitos de persistência indevidos após falha de validação.

1. Consultar a base antes da tentativa. Esperado: zero linhas.
2. Cadastrar Ana Souza, ana@empresa.com e Abc1234. Esperado: HTTP 400 e “Senha deve conter pelo menos 8 caracteres, uma letra e um número.”, sem confirmação nem ID.
3. Consultar a base novamente. Esperado: zero linhas.

## 4. Priorização baseada em risco

A prioridade combina impacto e probabilidade de exposição. Variações de caixa são plausíveis no uso cotidiano, o caminho de sucesso é exercitado em todo cadastro válido e senhas abaixo do mínimo podem ocorrer durante o preenchimento. Os casos escolhidos observam efeitos distintos sobre a base.

| Ordem | Cenário | Risco e justificativa |
|---|---|---|
| 1 | CA04 - Teste 2 | A mesma identidade pode ser duplicada por um dado comum, como e-mail digitado em maiúsculas. O efeito persiste no banco e pode exigir saneamento e conciliação das contas. |
| 2 | CA06 - Teste 1 | Uma falha no caminho feliz bloqueia a finalidade da entrega ou produz confirmação enganosa. O teste cobre formulário, validação, gravação e retorno de ID com uma submissão. |
| 3 | CA07 - Teste 1 | Uma rejeição apenas visual pode deixar uma conta que viola a regra de senha. Comparar o banco antes e depois cobre esse risco mesmo quando a mensagem parece correta. |

## 5. Defeito e impacto

**Título do defeito** Cadastro aceita e-mail existente quando muda a caixa das letras.

**a) Critério violado.** CA04 exige unicidade sem distinção de caixa. A gravação indevida também contraria a rejeição sem persistência prevista em CA07.

**b) Comportamento esperado.** Rejeitar USUARIO@EMPRESA.COM com mensagem de duplicidade e manter somente a conta usuario@empresa.com. A confirmação e o ID de um novo usuário devem estar ausentes.

**c) Reprodução.** Em sessão autenticada e com usuario@empresa.com já cadastrado, abrir Inclusão Usuários. Informar Bruno Lima, USUARIO@EMPRESA.COM e Abcd1234. Submeter e verificar a resposta e os registros dos dois endereços. O enunciado relata que a segunda submissão foi aceita. A consulta a dois registros é a verificação de persistência a fazer no ambiente em que a falha ocorrer. O caso CA04 - Teste 2 detalha o procedimento.

**d) Severidade alta e prioridade alta.** A duplicidade compromete a integridade da identidade e pode afetar login e recuperação caso esses fluxos comparem e-mails sem distinção de caixa. A variação é fácil de ocorrer e os registros duplicados podem exigir saneamento. Após a correção no sistema afetado, repetir CA04 - Teste 2 para confirmar a correção e executar CA06 - Teste 1 para verificar que e-mails inéditos continuam sendo aceitos.
## Registro de uso de IA

Utilizei **OpenAI Codex** para apoiar a elaboração das respostas, a modelagem dos cenários, a criação da aplicação de referência e a preparação das verificações. O pedido inicial, com redação revisada, e os prompts preparados para reproduzir e revisar o trabalho estão em [PROMPTS.md](PROMPTS.md). O defeito da questão 5 é o comportamento relatado pelo enunciado. O teste da aplicação de referência verifica a rejeição desse duplicado.

## Evidência de execução · TestLink

Em 04/12/2026, os três casos completos foram executados via HTTP contra a aplicação local, com um banco novo por caso. Os resultados foram registrados e consultados pela API XML-RPC do TestLink no projeto **Inclusão de Usuários 261204164145**, plano **Aceitação**, build **Referencia-1.0**.

| Caso TestLink | Execução | Resultado observado |
|---|---|---|
| QA261204164145-1 · CA04 | 1 · Aprovado | Primeiro cadastro HTTP 201, ID 1. Variante em maiúsculas HTTP 409. Somente a linha original permaneceu. |
| QA261204164145-2 · CA06 | 2 · Aprovado | HTTP 201. O ID 1 retornado correspondeu à linha gravada, com nome Ana. |
| QA261204164145-3 · CA07 | 3 · Aprovado | HTTP 400 com o erro de senha. Zero linhas antes e depois. |

Resumo do ciclo: 3 de 17 cenários executados, com 3 aprovados, 0 reprovados e 0 bloqueados. A cobertura executada concentra-se em CA04, CA06 e CA07. Os outros 14 cenários permanecem planejados.

Os arquivos resultado-http.json e resultado-testlink.json contêm os resultados e identificadores da execução. O README documenta como repetir a execução e registrá-la em outra instância.

## Referências da disciplina

Rafael Ramos, UNIPÊ (2026). Fundamentos de Teste, Processo de Teste, Tipos de Teste, Modelagem de Teste, Implementação de Teste, IA Aplicada em QA e Bug Report.

