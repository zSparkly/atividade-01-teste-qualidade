# Registro de uso de IA e prompts de reprodução

**Ferramenta utilizada** OpenAI Codex.

## Pedido empregado na revisão

Com os oito PDFs das aulas anexados, enviei este pedido ao Codex:

> mandei todo o conteúdo passado na aula pra vc entender o contexto e conseguir fazer melhor o trabalho que ele pede

O Codex cruzou esse material com o enunciado para revisar as fronteiras de nome e senha, a tabela de decisão, a priorização e a análise do defeito.

## Resumo do pedido inicial

> Me ajude com a atividade de Teste e Qualidade de Software da pós-graduação. Use o enunciado para montar as respostas e explique por que cada técnica de teste faz sentido para o cadastro de usuários. Documente os passos para que o professor consiga rodar a mesma aplicação na máquina dele. Cadastre os três casos completos no TestLink, execute os testes na aplicação de referência e registre os resultados.

O pedido inicial veio acompanhado do PDF do enunciado e está resumido acima. Os prompts abaixo servem para revisar e reproduzir o trabalho. Para rodar a mesma aplicação, use os arquivos deste repositório ou do ZIP.

## 1. Rodar a aplicação na máquina do professor

> Quero que você me ajude a rodar o mesmo cadastro de usuários que está na entrega. Use os arquivos do ZIP ou do GitHub e siga o README. Na pasta `reproducao`, com o Python 3.12, rode `python app.py --db reproducao.sqlite3`, abra `http://127.0.0.1:8765` e entre com `operador` e senha `Operador123`. Abra o menu **Inclusão Usuários** e veja se aparecem os campos Nome, E-mail e Senha.
>
> Confira no código como as regras do PDF foram implementadas. Quero entender principalmente como o sistema conta os caracteres do nome depois de tirar os espaços das pontas, compara e-mails sem diferenciar maiúsculas de minúsculas e verifica a senha. Use o código que já está na entrega, porque é essa versão que quero reproduzir.

## 2. Conferir se pensei nos cenários certos

> Leia os critérios CA01 a CA07 no PDF e confira minha tabela no PDF da entrega. Veja se tem pelo menos dois cenários por critério e se os exemplos escolhidos fazem sentido: campo ausente e campo só com espaços, nome com 2, 3 e 4 caracteres úteis e senha com 7, 8 e 9 caracteres, mantendo letra e número.
>
> Na tabela de decisão, confira se fica claro quando o sistema deve salvar, retornar um ID ou mostrar um erro. Se encontrar algum cenário sem critério associado ou alguma regra que o PDF deixa em aberto, aponte onde está o problema e explique como eu poderia melhorar.

## 3. Repetir os testes e conferir no TestLink

> Quero repetir os três casos completos usando os scripts da entrega. Com a porta 8765 livre, rode `python executar_casos.py`. No primeiro caso, cadastre o e-mail em minúsculas e tente cadastrar o mesmo endereço em maiúsculas. Confira se ficou só o primeiro registro no banco. No segundo, compare o ID da confirmação com o ID salvo. No terceiro, use a senha `Abc1234` e confira a mensagem de erro e o banco vazio.
>
> Depois, siga o README para registrar os resultados com `python publicar_testlink.py` em uma instância TestLink 1.9.20. Use a URL e a chave dessa instância pelas variáveis de ambiente. Confira os IDs das execuções e guarde o resultado. Se algum teste falhar ou o TestLink estiver indisponível, registre o que aconteceu. O PDF na pasta `testlink/` reúne as prévias de impressão dos três casos da execução original.

## 4. Revisar a entrega com os slides da aula

> Dá uma olhada nas minhas cinco respostas como se você estivesse revisando a atividade comigo. Use os slides para conferir o método e o PDF da atividade para conferir o que o professor pediu. Quero saber se expliquei bem o que entra no escopo e se consegui mostrar a diferença entre repetir um teste depois de corrigir um defeito e testar outros fluxos que a mudança pode ter afetado.
>
> Veja também se alguém consegue seguir os três casos só com os dados e passos que escrevi. Na questão do e-mail duplicado, confira se expliquei por que o defeito tem impacto alto e se ficou claro que o problema foi relatado no enunciado. Compare com o que aconteceu na aplicação de referência usando a seção de evidências do PDF e o relatório de impressão do TestLink. Aponte qualquer afirmação que esses arquivos não sustentem.
