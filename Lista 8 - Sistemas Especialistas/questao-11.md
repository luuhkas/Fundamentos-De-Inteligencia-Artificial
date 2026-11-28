# Questão 11

**O que é**

A definição do slide é que a máquina de inferência "é o processador em um sistema especialista que confronta os fatos contidos na memória de trabalho com os conhecimentos de domínio contidos na base de conhecimento para tirar conclusões sobre o problema". Ou seja, a base de conhecimento é o que o sistema sabe, e a máquina de inferência é a parte que raciocina com isso.

**Função**

Ela procura um casamento entre as premissas das regras e as informações da memória de trabalho. Quando acha, coloca a conclusão da regra na memória de trabalho e continua. O slide do mecanismo de inferência dá o ciclo:

- se as premissas da regra estão na memória de trabalho, aplica a regra e adiciona a conclusão na memória
- senão, passa pra próxima regra
- quando o objetivo é atingido ou nenhuma regra se aplica mais, o raciocínio termina

Dentro disso ela faz mais três coisas. Decide qual regra olhar primeiro (o slide diz que as variações do mecanismo estão na escolha das regras). Pede pra interface perguntar ao usuário quando falta um fato. E calcula o grau de confiança das conclusões.

A do Expert Sinta usa encadeamento pra trás: começa pelo objetivo e vai atrás do que precisa pra provar ele. No exemplo da praia, o objetivo é `devo ir à praia`. A máquina pega a regra 1, que conclui isso, e vê que precisa de `amanhã pode chover`. Vai na regra 3, que conclui essa variável, e vê que precisa saber o que a meteorologia disse. Nenhuma regra conclui isso, então pergunta pro usuário. Com a resposta ela volta resolvendo de trás pra frente.

O exemplo do avô no slide é a mesma máquina trabalhando com lógica de primeira ordem. A meta é `avo(X, lucas)`. Ela instancia as variáveis da regra com as constantes da base, testa X = mateus, vê que `pai(joaquim, lucas)` não é fato, tenta de novo com X = josé, e aí as duas cláusulas `pai(josé, adão)` e `pai(adão, lucas)` são fatos. Conclui que José é avô de Lucas. Em nenhum lugar da base estava escrito isso.

**Importância**

- É ela que gera fato novo. Sem máquina de inferência a base é só um arquivo de regras parado, e o sistema seria no máximo uma consulta a banco de dados.
- É genérica. Não tem nada de vinho, caju ou crédito dentro dela, então a mesma máquina serve pra qualquer base. Por isso existem as shells, e por isso quem cria um sistema no Expert Sinta só se preocupa com o conhecimento.
- Ela determina quais perguntas são feitas e em que ordem, então a consulta fica curta e só passa pelo que interessa.
- O mecanismo de explanação depende dela, porque a explicação é o registro das regras que ela aceitou.
- A estratégia dela muda o resultado. No Sinta a ordem das regras importa, e uma variável univalorada para de ser procurada no primeiro valor encontrado.

## Resumo de como cheguei na solução

Usei a definição do slide e o ciclo do slide "Mecanismo e Estratégia de Inferência" pra função. Pra mostrar ela funcionando peguei dois exemplos do material: o da praia, que está no slide do Expert Sinta e o manual explica passo a passo, e o do avô, que o professor fez na aula. A importância eu pensei pelo contrário, imaginando o sistema sem ela: sobraria uma base que não conclui nada, e não existiria shell nem explicação.
