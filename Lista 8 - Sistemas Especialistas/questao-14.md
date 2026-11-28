# Questão 14

Montei a base na ordem que o Expert Sinta pede: variáveis com os valores, objetivo, perguntas e regras. No fim estão os pontos do texto que precisei interpretar e três clientes de teste.

**Variáveis e valores**

```
possui renda                   Sim, Não                                         univalorada
renda mensal                   numérica (em reais, 0 ou mais)
faixa de renda                 menos de 1 salário mínimo, entre 1 e 5 salários,
                               entre 6 e 10 salários, mais de 10 salários         univalorada
valor da compra                numérica (em reais, 0 ou mais)
cadastrado no SPC              Sim, Não                                         univalorada
faixa etária                   menor de idade, faixa produtiva (18 a 60 anos),
                               aposentado                                       univalorada
quantidade de compras na loja  numérica (0 ou mais)
possui compra em atraso        Sim, Não                                         univalorada
tempo de atraso                menos de 30 dias, entre 30 e 45 dias,
                               entre 46 e 90 dias, mais de 90 dias              univalorada
possui acordo com a loja       Sim, Não                                         univalorada
situação do acordo             em dia, atrasado                                 univalorada
liberação de crédito           Sim, Não                                         univalorada
```

A variável objetivo é `liberação de crédito`.

A `faixa de renda` não é perguntada. O sistema pergunta a renda em reais, porque precisa do número pra regra dos 30%, e as regras 1 a 4 concluem a faixa. Usei o salário mínimo de 2026, R$ 1.621,00, então 5 salários são R$ 8.105,00 e 10 salários são R$ 16.210,00.

Nenhuma variável é multivalorada, porque de cada cliente só existe uma resposta pra cada pergunta, e a decisão final é uma só.

**Perguntas da interface**

```
possui renda                   O cliente possui renda?
renda mensal                   Qual a renda mensal do cliente, em reais?
valor da compra                Qual o valor da compra, em reais?
cadastrado no SPC              O cliente está cadastrado no SPC?
faixa etária                   Qual a faixa etária do cliente?
quantidade de compras na loja  Quantas compras o cliente já fez na loja?
possui compra em atraso        O cliente possui alguma compra em atraso com a loja?
tempo de atraso                Há quanto tempo a compra está em atraso?
possui acordo com a loja       O cliente tem acordo com a loja por compras anteriores não quitadas?
situação do acordo             Os pagamentos do acordo estão em dia ou atrasados?
```

**Regras de produção**

As regras 1 a 4 são auxiliares. Da 5 em diante todas concluem o objetivo, e a ordem delas importa (explico depois das regras).

```
Regra 1
SE renda mensal < 1621
ENTÃO faixa de renda = menos de 1 salário mínimo CNF 100%

Regra 2
SE renda mensal >= 1621
E renda mensal <= 8105
ENTÃO faixa de renda = entre 1 e 5 salários CNF 100%

Regra 3
SE renda mensal > 8105
E renda mensal <= 16210
ENTÃO faixa de renda = entre 6 e 10 salários CNF 100%

Regra 4
SE renda mensal > 16210
ENTÃO faixa de renda = mais de 10 salários CNF 100%

Regra 5
SE possui renda = Não
ENTÃO liberação de crédito = Não CNF 100%

Regra 6
SE valor da compra > "renda mensal" * 0.3
ENTÃO liberação de crédito = Não CNF 100%

Regra 7
SE faixa etária = menor de idade
E valor da compra >= 300
ENTÃO liberação de crédito = Não CNF 100%

Regra 8
SE cadastrado no SPC = Sim
E faixa etária <> menor de idade
E faixa de renda = entre 6 e 10 salários
E quantidade de compras na loja > 5
E possui acordo com a loja = Não
E possui compra em atraso = Não
ENTÃO liberação de crédito = Sim CNF 100%

Regra 9
SE cadastrado no SPC = Sim
ENTÃO liberação de crédito = Não CNF 100%

Regra 10
SE quantidade de compras na loja = 0
E cadastrado no SPC = Não
E possui renda = Sim
ENTÃO liberação de crédito = Sim CNF 100%

Regra 11
SE possui compra em atraso = Sim
E tempo de atraso = mais de 90 dias
ENTÃO liberação de crédito = Não CNF 100%

Regra 12
SE possui acordo com a loja = Sim
E situação do acordo = atrasado
ENTÃO liberação de crédito = Não CNF 100%

Regra 13
SE quantidade de compras na loja > 1
E possui compra em atraso = Sim
E tempo de atraso = entre 30 e 45 dias
ENTÃO liberação de crédito = Sim CNF 60%

Regra 14
SE possui compra em atraso = Sim
E tempo de atraso = menos de 30 dias
ENTÃO liberação de crédito = Sim CNF 80%

Regra 15
SE possui compra em atraso = Sim
ENTÃO liberação de crédito = Não CNF 100%

Regra 16
SE possui compra em atraso = Não
E possui acordo com a loja = Sim
E situação do acordo = em dia
ENTÃO liberação de crédito = Sim CNF 90%

Regra 17
SE possui compra em atraso = Não
E possui acordo com a loja = Não
ENTÃO liberação de crédito = Sim CNF 100%
```

**De onde saiu cada regra**

| Frase do texto | Regra |
|:--|:--|
| faixas de renda: menos de 1, entre 1 e 5, entre 6 e 10, mais de 10 salários | 1 a 4 |
| "se ele possui e qual o valor da sua renda" | 5 |
| "em nenhuma compra o valor do crédito poderá ser superior a 30% da renda" | 6 |
| menor de idade só libera compras inferiores a R$ 300,00 | 7 |
| com cadastro no SPC só libera se for maior de idade, com renda entre 5 e 10 salários, mais de 5 compras, sem acordo e sem compra atrasada | 8 e 9 |
| sem nenhuma compra na loja, libera somente se não está no SPC e tem renda compatível | 10 |
| compra em atraso por mais de 90 dias não libera | 11 |
| acordo em atraso não libera | 12 |
| mais de 1 compra, mesmo com acordo e atraso entre 30 e 45 dias, libera com 60% | 13 |
| regras que eu incluí | 14, 15, 16 e 17 |

**Por que a ordem das regras é essa**

O objetivo é univalorado, então o Sinta para de procurar no primeiro valor que encontrar, e ele testa as regras na ordem em que estão na base. Montei a ordem pensando nisso.

As regras que negam por um motivo que vale pra qualquer cliente (5, 6 e 7) vêm primeiro. Se o cliente não tem renda, a consulta acaba na primeira pergunta, e o sistema nem chega a pedir o valor da renda pra regra 6.

A regra 9 só é alcançada quando a 8 falhou. O texto diz que quem está no SPC "só libera" se cumprir todas as condições. A regra 8 libera quem cumpre, e a 9 nega todo o resto do SPC sem eu precisar escrever uma regra de negação pra cada condição que pode faltar. A 15 faz a mesma coisa com as compras em atraso que não entraram na 13 nem na 14.

A regra 10 vem antes das regras de atraso e de acordo. Assim, pra um cliente que nunca comprou na loja, o sistema não pergunta se ele tem compra atrasada.

Outro cuidado foi ter regra concluindo `liberação de crédito = Não`. No Sinta, quando uma regra falha, a variável não recebe o valor contrário, ela fica sem valor. Se eu só escrevesse as regras que liberam, o cliente recusado receberia "nenhum valor encontrado" no lugar de uma resposta.

**O que eu precisei interpretar**

A primeira dúvida foi a renda do SPC. As faixas do começo do texto são "entre 1 e 5" e "entre 6 e 10", mas a frase do SPC fala em "renda entre 5 e 10 salários". Considerei que é a mesma faixa, a de 6 a 10. Como o texto deixa um buraco entre 5 e 6 salários, defini que até 5 salários fica na faixa de baixo e acima de 5 já entra na de cima (regras 2 e 3).

Ainda no SPC: pela frase do texto, quem está no SPC e ganha mais de 10 salários não recebe crédito, porque a renda tem que estar na faixa de 6 a 10. Achei estranho, mas segui o texto. Se a intenção for "5 salários ou mais", muda só a terceira premissa da regra 8.

Tem duas frases que parecem se contradizer. O texto diz que acordo em atraso não libera, e logo depois que com mais de 1 compra libera com 60% "mesmo se ele tenha algum acordo para pagamento com atraso entre 30 e 45 dias". Pra uma frase não anular a outra, entendi que na segunda o atraso de 30 a 45 dias é da compra, e que o "mesmo se" quer dizer que ter um acordo não impede a liberação, desde que o acordo esteja em dia. Por isso a regra 13 não tem premissa de acordo: ela vale com ou sem acordo, e o acordo atrasado já foi barrado antes pela regra 12.

"Renda compatível" o texto não define. Considerei que é possuir renda e a compra caber nos 30%. Na regra 10 aparece só `possui renda = Sim` porque a parte dos 30% já foi garantida pela regra 6, que vem antes.

Na faixa etária, "maior de idade" são os dois valores que não são menor (faixa produtiva e aposentado), por isso a regra 8 usa `<> menor de idade`. O texto não dá nenhuma regra diferente pro aposentado.

Por último, os atrasos. O texto só fala do atraso de 30 a 45 dias e do de mais de 90. Faltavam os outros casos, e pra eles incluí:

- regra 14: atraso de menos de 30 dias libera com 80%. É um atraso curto, então liberei com confiança maior que os 60% que o texto dá pro atraso de 30 a 45.
- regra 15: qualquer outra compra em atraso não libera. Entra aqui o atraso de 46 a 90 dias, e o de 30 a 45 de quem só tem uma compra na loja, porque a única liberação com atraso que o texto autoriza é a da regra 13, e ela exige mais de 1 compra.
- regra 16: sem compra em atraso e com acordo em dia, libera com 90%. O cliente está pagando, mas o acordo existe porque ele já deixou de quitar alguma compra, então não dei 100%.
- regra 17: sem atraso e sem acordo, libera com 100%. É o cliente comum, que o texto não cita porque só descreve as exceções.

**Testando com três clientes**

Segui a ordem em que a máquina de inferência passa pelas regras.

Cliente A: renda de R$ 4.000, compra de R$ 900, 35 anos, fora do SPC, 3 compras na loja, uma compra com 40 dias de atraso e um acordo em dia.

```
Regra 5   falha (possui renda)
Regra 6   900 > 4000 * 0,3 = 1200?  não, falha
Regra 7   falha (não é menor de idade)
Regra 8   falha (não está no SPC)
Regra 9   falha
Regra 10  falha (tem 3 compras)
Regra 11  falha (o atraso não é de mais de 90 dias)
Regra 12  falha (o acordo está em dia)
Regra 13  3 > 1, atraso entre 30 e 45 dias  ->  aceita
liberação de crédito = Sim, com 1,00 x 0,60 = 60%
```

Cliente B: aposentado, renda de R$ 12.000, compra de R$ 2.500, cadastrado no SPC, 8 compras na loja, sem acordo e sem atraso.

```
Regra 5   falha
Regra 6   2500 > 12000 * 0,3 = 3600?  não, falha
Regra 7   falha
Regra 8   SPC = Sim, não é menor de idade
          faixa de renda? vai na regra 3: 8105 < 12000 <= 16210  ->  entre 6 e 10 salários
          8 > 5, sem acordo, sem atraso  ->  aceita
liberação de crédito = Sim, com 100%
```

Cliente C: 17 anos, renda de R$ 1.800, compra de R$ 450, primeira compra na loja.

```
Regra 5   falha
Regra 6   450 > 1800 * 0,3 = 540?  não, falha
Regra 7   menor de idade e 450 >= 300  ->  aceita
liberação de crédito = Não
```

Pro cliente C o sistema fez só quatro perguntas (possui renda, renda mensal, valor da compra e faixa etária). Se a compra fosse de R$ 250, a regra 7 falharia e ele seria liberado pela regra 10, desde que não estivesse no SPC.

Testei outros clientes do mesmo jeito, mudando uma resposta de cada vez, pra ver se algum ficava sem resposta ou era liberado contra alguma proibição do texto. Não achei nenhum caso assim com as 17 regras.

## Resumo de como cheguei na solução

Li o texto marcando tudo que era característica do cliente, e cada uma virou uma variável. As que o texto dá em faixas (renda, idade, tempo de atraso) viraram listas de valores, e as que entram em conta ficaram numéricas, porque o Sinta só deixa usar maior e menor com variável numérica. A regra dos 30% me obrigou a perguntar a renda em reais, e pra não perguntar a renda duas vezes criei as regras 1 a 4, que descobrem a faixa.

Depois passei frase por frase escrevendo a regra de cada uma, e montei a tabela pra ver se alguma frase tinha ficado sem regra. As frases com "só libera" foram as mais chatas, porque dizem quando pode e deixam implícito que no resto não pode. Resolvi com a ordem: a regra que libera e, logo abaixo, uma que nega o que sobrou.

Quando fui testar clientes na mão apareceram vários que não caíam em regra nenhuma, como o cliente sem atraso e sem acordo, que é o mais comum de todos. As regras 14 a 17 saíram daí.
