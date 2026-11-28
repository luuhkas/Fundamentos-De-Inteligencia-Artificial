# Questão 13

A área que escolhi foi a que eu mais estudei nesse semestre: os algoritmos de busca das Listas 1 a 4. O sistema responde a pergunta "qual algoritmo eu uso nesse problema?". O especialista aqui seria alguém que já conhece os algoritmos, e o usuário é quem tem um problema na mão e não sabe por onde começar.

Escrevi no modelo do Expert Sinta: variáveis, objetivo, perguntas e regras.

**Variáveis**

```
existe adversário            Sim, Não                              (perguntada)
o caminho importa            Sim, Não                              (perguntada)
tem heurística               Sim, Não                              (perguntada)
precisa da melhor solução    Sim, Não                              (perguntada)
custo das ações              iguais, diferentes                    (perguntada)
memória disponível           pouca, bastante                       (perguntada)
tipo de problema             jogo, otimização, caminho             (concluída pelas regras)
algoritmo recomendado        minimax com poda alfa-beta, algoritmo genético, A*, busca gulosa,
                             custo uniforme, busca em largura, aprofundamento iterativo
```

Todas são univaloradas. O objetivo é `algoritmo recomendado`.

**Perguntas**

```
existe adversário           Existe um adversário jogando contra o agente?
o caminho importa           A resposta do problema é o caminho até a meta (e não só o estado final)?
tem heurística              Dá pra estimar quanto falta de um estado até a meta?
precisa da melhor solução   A solução precisa ser a de menor custo?
custo das ações             As ações têm todas o mesmo custo ou custos diferentes?
memória disponível          Quanta memória o programa pode usar?
```

**Regras**

```
Regra 1
SE existe adversário = Sim
ENTÃO tipo de problema = jogo CNF 100%

Regra 2
SE existe adversário = Não
E o caminho importa = Não
ENTÃO tipo de problema = otimização CNF 100%

Regra 3
SE existe adversário = Não
E o caminho importa = Sim
ENTÃO tipo de problema = caminho CNF 100%

Regra 4
SE tipo de problema = jogo
ENTÃO algoritmo recomendado = minimax com poda alfa-beta CNF 100%

Regra 5
SE tipo de problema = otimização
ENTÃO algoritmo recomendado = algoritmo genético CNF 80%

Regra 6
SE tipo de problema = caminho
E tem heurística = Sim
E precisa da melhor solução = Sim
ENTÃO algoritmo recomendado = A* CNF 100%

Regra 7
SE tipo de problema = caminho
E tem heurística = Sim
E precisa da melhor solução = Não
ENTÃO algoritmo recomendado = busca gulosa CNF 70%

Regra 8
SE tipo de problema = caminho
E tem heurística = Não
E custo das ações = diferentes
ENTÃO algoritmo recomendado = custo uniforme CNF 100%

Regra 9
SE tipo de problema = caminho
E tem heurística = Não
E custo das ações = iguais
E memória disponível = bastante
ENTÃO algoritmo recomendado = busca em largura CNF 100%

Regra 10
SE tipo de problema = caminho
E tem heurística = Não
E custo das ações = iguais
E memória disponível = pouca
ENTÃO algoritmo recomendado = aprofundamento iterativo CNF 100%
```

O conhecimento por trás de cada regra veio das listas. Com adversário é busca competitiva (Lista 3). Quando só interessa o estado final e não o caminho, é busca local, e o algoritmo genético é o que a gente viu (Lista 4). Com heurística, o A* acha a melhor solução se a heurística for admissível, e a gulosa é mais rápida mas pode errar (Lista 2). Sem heurística sobram as buscas cegas: custo uniforme quando os custos são diferentes, largura quando são iguais, e aprofundamento iterativo quando são iguais e falta memória, porque a largura guarda a fronteira inteira (Lista 1).

Os graus de confiança abaixo de 100% estão nas duas regras em que a recomendação é boa mas não é garantida. O algoritmo genético ficou com 80% porque ele não garante o ótimo e o resultado depende dos sorteios. A gulosa ficou com 70% porque ela segue só a heurística e pode devolver um caminho ruim. Os números são a minha confiança na recomendação, do jeito que o professor falou pra pensar o CNF em relação ao conhecimento da base.

**Uma consulta, passo a passo**

O problema é achar uma rota entre duas cidades num mapa, tendo a distância em linha reta como estimativa, sem precisar que seja a melhor rota. Acompanhei na mão como a máquina de inferência do Sinta faria, com encadeamento pra trás.

```
objetivo: algoritmo recomendado

Regra 4 conclui o objetivo. Precisa de tipo de problema.
    Regra 1 conclui tipo de problema. Precisa de existe adversário.
        nenhuma regra conclui isso -> PERGUNTA: Existe um adversário?  resposta: Não
    Regra 1 falha.
    Regra 2: existe adversário = Não, ok. Precisa de o caminho importa.
        PERGUNTA: A resposta é o caminho até a meta?  resposta: Sim
    Regra 2 falha.
    Regra 3: existe adversário = Não, ok. o caminho importa = Sim, ok.
    Regra 3 aceita -> tipo de problema = caminho (100%)
Regra 4 falha (tipo de problema não é jogo).
Regra 5 falha (não é otimização).
Regra 6: tipo de problema = caminho, ok. Precisa de tem heurística.
        PERGUNTA: Dá pra estimar quanto falta até a meta?  resposta: Sim
    Precisa de precisa da melhor solução.
        PERGUNTA: A solução precisa ser a de menor custo?  resposta: Não
Regra 6 falha.
Regra 7: caminho, ok. tem heurística = Sim, ok. precisa da melhor solução = Não, ok.
Regra 7 aceita -> algoritmo recomendado = busca gulosa

confiança: 1,00 x 1,00 x 1,00 (premissas com E) x 0,70 (CNF da regra) = 0,70 = 70%
```

Resultado: `algoritmo recomendado = busca gulosa`, com 70%. Como o objetivo é univalorado, a busca para no primeiro valor e as regras 8, 9 e 10 nem são olhadas.

O sistema fez quatro perguntas das seis. Custo das ações e memória não foram perguntados porque nenhuma regra que chegou a ser avaliada precisava deles. Se a primeira resposta fosse "Sim, existe adversário", a consulta terminaria com uma pergunta só.

A explicação sai do mesmo acompanhamento. Se o usuário perguntar como o sistema chegou na gulosa, a resposta é: regra 3 (não tem adversário e o caminho importa, então é problema de caminho) e regra 7 (problema de caminho, com heurística, sem exigir a melhor solução).

Depois olhei se alguma combinação de respostas ficava sem regra, porque aí o Sinta responderia que não achou nenhum valor. Não ficou: jogo (regra 4), otimização (5), caminho com heurística (6 ou 7, conforme precise ou não da melhor) e caminho sem heurística (8 se os custos são diferentes, 9 ou 10 se são iguais, conforme a memória).

## Resumo de como cheguei na solução

Escolhi busca porque é o assunto em que eu consigo fazer o papel do especialista, já que resolvi quatro listas e um trabalho sobre isso. Segui a ordem que o professor passou pro Expert Sinta: defini as variáveis e os valores, depois o objetivo, depois as perguntas e por último as regras. A variável `tipo de problema` não é perguntada, ela é concluída pelas regras 1 a 3 e usada pelas outras, e fiz assim pra ter regra encadeada com regra, como no exemplo da praia. Pra testar, fiz o caminho da máquina de inferência na mão numa consulta e depois olhei caso por caso se algum ficava sem resposta.
