# Questão 9

**O que é**

A base de conhecimento é a parte do sistema especialista onde fica guardado o conhecimento do domínio, aquilo que foi tirado do especialista. O slide de transferência de habilidade diz direto: "o conhecimento é armazenado em uma base de conhecimento". Pelo slide seguinte ela pode conter regras, formalizações em lógica e fatos. O manual do Expert Sinta chama ela de "alma" do sistema especialista.

Ela não é a mesma coisa que a memória de trabalho. A base é o conhecimento permanente, que vale pra qualquer consulta ("se o prato principal é peixe, o melhor vinho é branco"). A memória de trabalho são os fatos de uma consulta só ("o prato principal de hoje é peixe") e é apagada quando a consulta termina.

**Como pode ser implementada**

O slide "A base de conhecimento de um SE" dá três formas de representação: regras de produção (SE condição ENTÃO conclusão), redes semânticas, que são o grafo de conceitos e relações da Lista 5, e cálculo de predicados, a lógica de primeira ordem da Lista 7, como no exemplo do avô (`avo(X, Z) :- pai(X, Y), pai(Y, Z)`).

A que a aula usa é a regra de produção. Antes de escrever as regras é preciso definir os objetos, os atributos e os valores do problema, porque no MYCIN e no Expert Sinta cada condição tem a forma atributo, operador, valor. No Sinta a base é montada com:

- as variáveis e a lista de valores de cada uma
- as regras, com premissas ligadas por E e OU e uma conclusão com grau de confiança
- os objetivos, que são as variáveis que o sistema tem que descobrir
- as perguntas ligadas às variáveis

Num programa feito à mão seria uma lista de regras, cada uma guardando as premissas, a conclusão e o CNF, salva num arquivo separado do código (o Sinta salva num arquivo .BCM).

**Características**

A principal é ser separada da máquina de inferência. Dá pra trocar a base e manter o resto, que é o que as shells fazem. Ela também é específica de um domínio pequeno (a do SECAJU só sabe de cajueiro) e guarda conhecimento prático, do jeito que o especialista costuma falar: "eu faço isso se acontecer aquilo". Outra característica é crescer aos poucos. O slide diz que a habilidade do sistema cresce numa taxa proporcional ao crescimento da base. E ela pode guardar incerteza, com o grau de confiança em cada conclusão.

Quando é feita com regras, o slide lista como vantagens: fácil de entender, porque é a forma natural do conhecimento, fácil de derivar inferências e explicações, fácil de modificar e manter, fácil de combinar com incertezas, e as regras costumam ser independentes umas das outras. A limitação é que conhecimento complexo exige muitas regras. O professor chamou isso de explosão de condições, e eu senti na questão 14, onde um parágrafo de texto virou 17 regras.

## Resumo de como cheguei na solução

Respondi as três perguntas do enunciado na ordem. A definição e as formas de implementar estão em dois slides seguidos da aula. A comparação com a memória de trabalho eu coloquei porque no começo confundi as duas, já que as duas guardam fatos. Pras características juntei o slide das vantagens e limitações das regras com o das propriedades das regras de produção, e pra dizer como fica na prática olhei o que o Expert Sinta pede pra criar uma base.
