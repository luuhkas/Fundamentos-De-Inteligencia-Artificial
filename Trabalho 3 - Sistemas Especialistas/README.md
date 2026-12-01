# Trabalho 3 - Sistemas Especialistas

**Fundamentos De Inteligência Artificial** - UTFPR Campus Santa Helena

Docente: Thiago França Naves

Lucas Silva Maués - RA 2476878

Pedro Cangussu Fernandes Sales - RA 2503387

Dois sistemas especialistas feitos na shell Expert Sinta. O primeiro, "Quem é o famoso?", recomenda pessoas famosas e personagens a partir das características físicas, da área de atuação, da origem e das obras. O segundo, "O que assistir?", recomenda filmes, séries e novelas a partir do gênero, da época, da duração, da origem, dos atores e do diretor.

As duas bases de conhecimento foram montadas com dados reais do Wikidata: 290 famosos e 718 filmes, séries e novelas. Como é muita coisa pra cadastrar clicando, escrevemos um programa que lê as planilhas e grava o arquivo `.BCM` que o Expert Sinta abre. A ordem das perguntas não foi escolhida por nós: ela sai de uma árvore de decisão montada com o algoritmo ID3, que faz o sistema perguntar primeiro o que mais separa os itens.

| | Quem é o famoso? | O que assistir? |
|---|---|---|
| Arquivo | `bases/famosos.bcm` | `bases/filmes.bcm` |
| Itens na base | 290 | 718 |
| Variáveis | 14 | 15 |
| Valores | 567 | 873 |
| Regras | 597 | 1195 |
| Conclusões (somando todas as regras) | 1374 | 5134 |

## Como abrir

No Expert Sinta, Arquivo > Abrir base e escolher `bases/famosos.bcm` ou `bases/filmes.bcm`. Depois Consulta > Iniciar. As regras também estão em texto, no mesmo formato do apêndice do manual, em `bases/famosos-regras.txt` e `bases/filmes-regras.txt`.

Pra gerar tudo de novo a partir das planilhas (Python 3, sem instalar nada):

```
cd codigo
python3 prepara.py     # dados do Wikidata -> dados/famosos.csv e dados/filmes.csv
python3 gera.py        # planilhas -> bases/famosos.bcm e bases/filmes.bcm
python3 confere.py     # testa as duas bases no simulador
python3 consulta.py famosos   # consulta pelo terminal, com as mesmas perguntas do Sinta
```

## Os dados

O enunciado pede que a base seja feita com pesquisa. Em vez de escrever os famosos e os filmes de cabeça, baixamos tudo do Wikidata, que é o banco de dados por trás da Wikipédia. Cada linha das planilhas guarda o identificador do item no Wikidata, então dá pra conferir qualquer informação abrindo `https://www.wikidata.org/wiki/` seguido do identificador.

| Arquivo | Conteúdo | De onde veio |
|---|---|---|
| `dados/famosos.csv` | 170 pessoas reais e 120 personagens: sexo, cor do cabelo, cor dos olhos, área, país, ano de nascimento, obras | Wikidata, consultas `pessoas.rq` e `personagens.rq` |
| `dados/filmes.csv` | 528 filmes, 147 séries e 43 novelas: gênero, ano, duração, país, diretor, elenco, Oscar, franquia, adaptação | Wikidata, as outras seis consultas |
| `dados/wikidata/` | Os arquivos baixados em 01/12/2026, do jeito que vieram | `codigo/coleta.py` |
| `dados/wikidata/consultas/` | As consultas SPARQL usadas | escritas por nós |

Pra decidir quem entra, usamos o número de idiomas em que o item tem artigo na Wikipédia. É uma medida de fama que já vem pronta e não depende da nossa opinião. Entraram os filmes com artigo em pelo menos 62 idiomas, as animações com 55 e as séries com 50. Pros nacionais o corte é bem menor (9 idiomas pros filmes e séries, 8 pras novelas), senão quase nenhum entraria.

Nos famosos o que limita é a característica física. O Wikidata só tem cor do cabelo e cor dos olhos cadastradas pra uma parte das pessoas, então a base tem quem tem as duas informações. Por isso aparecem muitas modelos e atrizes e poucos atletas. Entre os brasileiros entraram os 25 mais conhecidos que têm esses dados (Gisele Bündchen, Alisson, Paolla Oliveira, Vera Fischer, entre outros). Nos personagens a cor dos olhos está preenchida em menos da metade, então pra eles usamos só sexo, cor do cabelo, mídia e universo.

Ajustes que fizemos nos dados, todos em `codigo/prepara.py`:

- os valores do Wikidata foram agrupados (por exemplo "cabelo castanho escuro" e "castanho-claro" viraram castanho, e os 151 gêneros que aparecem nos filmes viraram 17)
- o título brasileiro dos filmes foi tirado do começo do artigo da Wikipédia em português, que traz "(bra: Clube da Luta; prt: Clube de Combate)". Em 8 títulos isso não funcionou e corrigimos na mão, numa tabela que está no código
- tiramos políticos, militares, filmes adultos e pessoas nascidas depois de 2007
- quem tem duas áreas (atriz e cantora) entra nas duas, e um filme com três gêneros entra nos três

## Como os sistemas foram montados

### Variáveis e objetivo

Cada sistema tem um objetivo só, multivalorado, porque a resposta de uma recomendação é uma lista: `famoso recomendado` num e `recomendação` no outro. As outras variáveis são univaloradas.

A primeira pergunta dos dois é a `forma de busca`. Ela separa os tipos de consulta que o sistema aceita: pelas características ou por uma obra, nos famosos, e pelas características, por ator ou por diretor, nos filmes.

Variáveis do sistema de famosos:

| Variável | Valores | Como recebe valor |
|---|---|---|
| forma de busca | pelas características, por uma obra | pergunta |
| tipo de famoso | pessoa real, personagem fictício | pergunta |
| sexo | feminino, masculino | pergunta |
| cor do cabelo | castanho, loiro, preto, ruivo, grisalho ou branco, colorido | pergunta |
| cor dos olhos | azuis, castanhos, pretos, verdes | pergunta |
| área de atuação | ator ou atriz, cantor ou músico, modelo, atleta, escritor, apresentador ou humorista, realeza | pergunta |
| país de origem | 24 países | pergunta |
| região de origem | 6 regiões | regras 1 a 6 |
| década de nascimento | anos 1900 até anos 2000 | pergunta |
| geração | 4 faixas | regras 7 a 10 |
| mídia de origem | quadrinhos, cinema e TV, desenho animado, games, anime e mangá | pergunta |
| universo do personagem | Marvel, DC, Star Wars, Harry Potter e mais 11 | pergunta |
| obra | 189 obras | pergunta |
| famoso recomendado | 290 famosos | objetivo |

O sistema de filmes segue a mesma ideia: `tipo de obra`, `gênero`, `duração`, `estilo` (animação ou com atores), três variáveis de Sim ou Não (`ganhou o Oscar de melhor filme`, `faz parte de uma franquia`, `é adaptação de outra obra`), `ator ou atriz` (60 nomes) e `diretor` (40 nomes). O `país de produção` e a `década de lançamento` são perguntados, e deles as regras concluem a `origem` (nacional ou internacional) e a `época`.

### Tipos de regra

Os exemplos de regra abaixo foram copiados de `bases/famosos-regras.txt`.

As regras de grupo concluem uma variável a partir de outra. Elas existem pra ter encadeamento: a regra que recomenda o famoso precisa da região, o Sinta vai atrás da regra que conclui a região, e essa pergunta o país.

```
Regra 2 - região de origem: América do Sul
SE país de origem = Brasil
OU país de origem = Colômbia
ENTÃO região de origem = América do Sul CNF 100%
```

As regras exatas são uma pra cada folha da árvore de decisão. Quando todas as respostas batem, os itens daquela folha são recomendados com 100%.

```
Regra 25 - pessoa real, América do Norte, nascido até os anos 1940, loiro, azuis, ator ou atriz
SE forma de busca = pelas características
E tipo de famoso = pessoa real
E região de origem = América do Norte
E geração = nascido até os anos 1940
E cor do cabelo = loiro
E cor dos olhos = azuis
E área de atuação = ator ou atriz
ENTÃO famoso recomendado = Candice Bergen (Murphy Brown, Boston Legal) CNF 100%
      famoso recomendado = Grace Kelly (Janela Indiscreta) CNF 100%
      famoso recomendado = Marilyn Monroe (Quanto mais Quente Melhor, O Pecado Mora ao Lado) CNF 100%
```

As regras de parecidos são uma pra cada nó do meio da árvore. Elas recomendam com confiança baixa quem bate só com o começo das respostas. A ideia veio do SECAJU, que além das regras de `praga` tem as de `suspeita de praga` com CNF menor.

```
Regra 12 - parecidos: pessoa real, América do Norte, nascido até os anos 1940
SE forma de busca = pelas características
E tipo de famoso = pessoa real
E região de origem = América do Norte
E geração = nascido até os anos 1940
ENTÃO famoso recomendado = Bette Midler (The Rose, Wind Beneath My Wings) CNF 30%
      famoso recomendado = Betty White (The Mary Tyler Moore Show, Hot in Cleveland) CNF 30%
      ... (10 conclusões)
```

As regras de busca direta atendem as outras formas de busca: por obra, por ator e por diretor.

```
Regra 411 - obra: 1984
SE forma de busca = por uma obra
E obra = 1984
ENTÃO famoso recomendado = George Orwell (1984, Homage to Catalonia) CNF 100%
```

Quantidade de cada tipo:

| Tipo de regra | Famosos | Filmes |
|---|---|---|
| de grupo (região, geração, origem, época) | 10 | 6 |
| exatas (folhas da árvore) | 260 | 599 |
| de parecidos (nós do meio) | 138 | 490 |
| de busca direta (obra, ator, diretor) | 189 | 100 |
| Total | 597 | 1195 |

### A ordem das perguntas: ID3

No Expert Sinta a ordem das perguntas vem da ordem das premissas. A máquina de inferência avalia as premissas de uma regra uma por uma e, quando uma falha, abandona a regra sem olhar o resto. Então a primeira premissa das regras é a primeira pergunta, e uma pergunta só aparece se as respostas anteriores levaram até ela.

Com 9 atributos e centenas de itens, escolher essa ordem no olho não ia ficar bom. Usamos o ID3 (Quinlan, 1986), um algoritmo de aprendizado de árvores de decisão. O livro da disciplina trata desse tipo de aprendizado na seção 18.3. A cada passo ele calcula, pra cada atributo, o ganho de informação: o quanto a dúvida sobre qual é o item diminui depois de saber a resposta. A dúvida é medida pela entropia:

```
entropia(S) = - soma de p(i) x log2 p(i)        p(i) = fração das linhas de S que são do item i
ganho(S, A) = entropia(S) - soma de |Sv| / |S| x entropia(Sv)     Sv = linhas de S com A = v
```

O atributo de maior ganho vira a pergunta daquele ponto, as linhas são separadas pelas respostas e o processo repete em cada grupo, até sobrar um item só ou nenhum atributo que separe mais. Normalmente o ID3 é usado pra classificar em poucas classes. Aqui cada famoso (ou filme) é a sua própria classe, então a árvore vira um jogo de adivinhação que tenta chegar no item com poucas perguntas.

Deixamos só a primeira pergunta fixa, que é o tipo (pessoa real ou personagem, filme, série ou novela). As outras dependem dela: cor dos olhos e país só valem pra pessoa real, duração em minutos só pra filme. Dentro de cada tipo a ordem é a do ID3.

![Começo da árvore de decisão dos famosos](imagens/arvore-famosos.png)

Figura 1. Começo da árvore das pessoas reais. O número de itens é quantos famosos ainda são possíveis naquele ponto. As caixas tracejadas continuam.

Pras pessoas reais o ID3 pergunta primeiro a região de origem, e não uma característica física. O motivo está nos dados: cabelo e olhos têm poucos valores e quase todo mundo cai em castanho, loiro ou preto, e a região divide melhor. As características físicas entram logo depois, e mudam conforme a região (cor do cabelo na América do Sul, cor dos olhos na Ásia).

Depois de pronta, cada caminho da árvore vira uma regra: os caminhos até as folhas viram as regras exatas e os caminhos até os nós do meio viram as regras de parecidos.

### Fatores de confiança

A regra exata tem CNF 100%. Cada regra de parecidos tem CNF 30%. Um item que bate com vários níveis das respostas recebe a regra de parecidos de cada nível, e o Sinta junta as confianças do mesmo valor com a fórmula da aula, `ca + cn - ca x cn`:

```
bateu com 1 nível    30%
bateu com 2 níveis   0,30 + 0,30 - 0,30 x 0,30 = 51%
bateu com 3 níveis   0,51 + 0,30 - 0,51 x 0,30 = 65,7%
bateu com 4 níveis   75,99%
bateu com tudo       100% (regra exata)
```

Assim o resultado já sai ordenado: primeiro quem bate com tudo e depois os parecidos, do mais próximo pro mais distante. Quando o grupo de um nível é grande, a regra de parecidos dele traz só os 10 mais conhecidos, pra regra não ficar com dezenas de conclusões. Por isso um item menos conhecido pode bater com um nível e não ganhar os 30% dele. O valor de 30% foi escolha nossa. Testamos 60% e os parecidos chegavam em 97% com quatro níveis, quase empatando com o item exato. Com 30% o parecido mais próximo fica abaixo de 90% mesmo batendo com seis níveis.

As regras de parecidos também resolvem outro problema. No Sinta, quando nenhuma regra é aceita o resultado é "Nenhum valor encontrado". Sem elas, qualquer combinação de respostas que não existe na base terminava assim.

### Do CSV para o arquivo .BCM

O Expert Sinta salva a base num arquivo binário. O zip do Sinta que o professor passou traz o código-fonte da shell em Pascal, e a rotina que grava o arquivo está em `EXSYSTEM.PAS`. Lendo ela, escrevemos em `codigo/bcm.py` um leitor e um gravador do formato. Pra conferir, o leitor abre o SECAJU que vem no zip e devolve as mesmas 32 regras do apêndice do manual.

`codigo/gera.py` monta a base (variáveis, valores, perguntas, objetivo e regras) e chama o gravador. O arquivo abre no Expert Sinta como qualquer base feita pela tela.

## Como o Expert Sinta foi usado

O Expert Sinta é um programa de Windows de 1997, e os nossos computadores são Mac. Não existe versão dele pra macOS, então rodamos pelo CrossOver (versão 26), um programa que executa aplicativos de Windows no Mac sem precisar instalar o Windows. Ele é baseado no Wine.

O que fizemos foi criar no CrossOver um ambiente de Windows 10, copiar pra dentro dele a pasta do Expert Sinta que veio no zip da disciplina, junto com as duas bases, e abrir o `ExSINTA.exe`. O programa funcionou sem adaptação: abre as bases, mostra as telas de variáveis, objetivos e interface, faz as consultas e mostra o histórico.

Todos os prints deste relatório foram tirados assim. Por isso as janelas aparecem com a barra de título do macOS, com os três botões no canto esquerdo, e o resto da janela com a aparência do Windows antigo. A única coisa que não funcionou foi a "Dica do dia" que o Sinta mostra ao abrir. Ela aparecia vazia, e desligamos no arquivo de configuração do programa.

Quem tem Windows não precisa de nada disso, é só abrir o `.bcm` no Expert Sinta.

## Sistema 1: Quem é o famoso?

![Base de famosos aberta no Expert Sinta](imagens/sinta-famosos-base.png)

Figura 2. A base de famosos aberta no Expert Sinta. As regras 1 a 10 são as de grupo, e a árvore começa na regra 11.

Ao iniciar a consulta aparece a tela de abertura, e depois as perguntas, uma por tela.

![](imagens/sinta-famosos-abertura.png)

Figura 3. Tela de abertura do sistema de famosos.

Uma consulta pelas características. À esquerda estão as perguntas na ordem em que o Sinta fez, e à direita a resposta que demos.

```
Como você quer procurar o famoso?              pelas características
É uma pessoa real ou um personagem?            pessoa real
De que país a pessoa é?                        Estados Unidos
Em que década a pessoa nasceu?                 anos 1920
Qual a cor do cabelo?                          loiro
Qual a cor dos olhos?                          azuis
Em que área a pessoa atua?                     ator ou atriz

famoso recomendado
 100%  Candice Bergen (Murphy Brown, Boston Legal)
 100%  Grace Kelly (Janela Indiscreta)
 100%  Marilyn Monroe (Quanto mais Quente Melhor, O Pecado Mora ao Lado)
  51%  Bette Midler (The Rose, Wind Beneath My Wings)
  51%  Kurt Vonnegut (Matadouro 5)
  30%  Betty White, Britney Spears, Christopher Plummer, Ella Fitzgerald,
       Gwyneth Paltrow, Jacqueline Kennedy Onassis, Jayne Mansfield,
       Jennifer Lawrence, Jim Carrey, John Coltrane, Kurt Cobain,
       Melania Trump, Quincy Jones, Serena Williams
```

![](imagens/sinta-famosos-pergunta.png)

Figura 4. A quinta pergunta da consulta, já com a resposta marcada.

![](imagens/sinta-famosos-resultado.png)

Figura 5. Resultado da consulta no Expert Sinta. A lista continua rolando pra baixo.

O sistema fez 7 perguntas e não perguntou o sexo, porque naquele ramo da árvore ele não separava mais ninguém. Três atrizes bateram com tudo. Bette Midler e Kurt Vonnegut ficaram com 51%, porque cada um entrou em duas regras de parecidos: ela é da mesma geração e loira, mas tem olhos castanhos, e ele é da mesma região e geração, mas não é loiro. Os outros ficaram com 30%, de uma regra de parecidos só.

As regras aceitas nessa consulta foram, na ordem, a 1, 11, 7, 12, 23, 24 e 25. O histórico do Sinta mostra o encadeamento: pra avaliar a regra 11 a máquina precisou da região, entrou na regra 1 e perguntou o país. Pra regra 12 precisou da geração, entrou na regra 7 e perguntou a década.

![](imagens/sinta-famosos-historico.png)

Figura 6. Aba Histórico da mesma consulta, com a regra 1 sendo chamada de dentro da regra 11.

Com personagem a consulta é mais curta, porque o universo já separa muito. Essa é a saída do `consulta.py`, que faz pelo terminal as mesmas perguntas:

```
Como você quer procurar o famoso?              pelas características
É uma pessoa real ou um personagem?            personagem fictício
De qual universo é o personagem?               Star Wars
Qual a cor do cabelo?                          castanho
Qual o sexo?                                   feminino

famoso recomendado
 100%  Leia Organa (Star Wars)
  51%  Chewbacca, Darth Sidious, Han Solo
  30%  Grand Admiral Thrawn, Grand Moff Tarkin, Lando Calrissian,
       Luke Skywalker, Obi-Wan Kenobi, Yoda
```

A consulta por obra faz só duas perguntas. Escolhendo "Harry Potter", o sistema devolve com 100% os dez personagens desse universo que estão na base (Harry, Ron, Gina e mais sete) e a atriz Emma Watson, que tem Harry Potter como obra no Wikidata. O menu de obras tem 189 opções e o Sinta coloca uma barra de rolagem.

![](imagens/sinta-famosos-obra.png)

Figura 7. Resultado da busca pela obra "Harry Potter".

## Sistema 2: O que assistir?

![Base de filmes aberta no Expert Sinta](imagens/sinta-filmes-base.png)

Figura 8. A base de filmes aberta no Expert Sinta, com as 1195 regras carregadas.

Uma consulta pelas características:

```
Como você quer escolher o que assistir?                       pelas características
Você quer um filme, uma série ou uma novela?                  filme
Qual gênero você quer assistir?                               ficção científica
De que década você quer?                                      anos 1990
Pode fazer parte de uma franquia (ter continuações)?          Sim
Você quer uma adaptação de livro, quadrinho ou outra obra?    Não

recomendação
 100%  Aliens: O Resgate (1986)
 100%  De Volta Para o Futuro (1985), Parte II (1989) e Parte III (1990)
 100%  Matrix (1999)
 100%  O Exterminador do Futuro (1984)
 100%  O Exterminador do Futuro 2: O Julgamento Final (1991)
 100%  O Predador (1987)
 100%  Star Wars 5 - O Império Contra-Ataca (1980)
 100%  Star Wars: Episódio I – A Ameaça Fantasma (1999)
 100%  Star Wars: Episódio VI – O Retorno de Jedi (1983)
65,7%  Jurassic Park - O Parque dos Dinossauros (1993)
  30%  A Origem, Avatar, Blade Runner, Guerra nas Estrelas, Interestelar,
       O Show de Truman, Os Vingadores, WALL-E
```

![](imagens/sinta-filmes-pergunta.png)

Figura 9. A pergunta do gênero, com a resposta marcada.

![](imagens/sinta-filmes-resultado.png)

Figura 10. Resultado da consulta no Expert Sinta. Os filmes com 30% aparecem rolando a lista.

Saíram com 100% onze filmes. Os dos anos 80 aparecem porque a década respondida cai na época "anos 80 e 90". Jurassic Park ficou com 65,7%: é ficção científica, da mesma época e de franquia, mas é adaptação de um livro. Com 30% vieram as ficções científicas mais conhecidas de outras épocas. O sistema não perguntou a duração, o país nem o Oscar, porque nesse ramo a árvore terminou antes.

![](imagens/sinta-filmes-historico.png)

Figura 11. Histórico da consulta. A regra 7, de aventura, é rejeitada na premissa do gênero e as premissas seguintes dela não são avaliadas.

A busca por ator devolve os títulos da base em que a pessoa está entre os quatro primeiros nomes do elenco, e a busca por diretor funciona do mesmo jeito:

![](imagens/sinta-filmes-ator.png)

Figura 12. Resultado da busca pelo ator Wagner Moura.

Pelo diretor, a mesma busca fica assim:

```
Como você quer escolher o que assistir?        por diretor
De qual diretor?                               Walter Salles

recomendação
 100%  Abril Despedaçado (2001)
 100%  Ainda Estou Aqui (2024)
 100%  Central do Brasil (1998)
 100%  Linha de Passe (2008)
```

## Testes

Conferir mil e tantas regras clicando resposta por resposta no Sinta não dava. Escrevemos em `codigo/motor.py` um simulador da máquina de inferência, seguindo o manual e o código-fonte da shell: encadeamento pra trás, regras na ordem da base, abandono da regra na primeira premissa que falha, objetivo multivalorado, confiança mínima de 50% e as fórmulas de CNF. O `codigo/confere.py` usa ele pra testar a base inteira.

Pra saber se todo item é encontrado, o teste pega cada linha das planilhas, responde as perguntas com os dados daquela linha e confere se o item sai com 100%.

Pra medir o efeito do ID3, a mesma base é montada com outras duas ordens de perguntas: uma fixa (a das colunas da planilha) e a pior possível (escolhendo sempre o atributo de menor ganho). A medida é o número médio de perguntas até a recomendação, sem contar a forma de busca.

O último teste sorteia 2000 consultas, com cada resposta escolhida separadamente entre os valores que existem, e conta quantas terminam sem nenhuma recomendação.

| | Famosos | Filmes |
|---|---|---|
| Consultas com os dados de cada item | 481 | 1476 |
| Itens não encontrados | 0 | 0 |
| Perguntas por consulta com ID3 (média) | 4,98 | 5,75 |
| Perguntas por consulta com ordem fixa | 5,85 | 6,62 |
| Perguntas por consulta com a pior ordem | 5,93 | 8,11 |
| Consultas sorteadas sem recomendação | 0 de 2000 | 0 de 2000 |

O número de consultas é maior que o de itens porque quem tem duas áreas ou dois gêneros é testado em cada um. Com o ID3 o sistema de filmes faz quase uma pergunta a menos por consulta do que com a ordem fixa, e mais de duas a menos do que com a pior ordem.

O simulador serve pra testar em quantidade. Pra conferir se ele se comporta como o programa de verdade, rodamos no Expert Sinta as quatro consultas das figuras (duas em cada base) e comparamos com o que o simulador dá pras mesmas respostas. As perguntas vieram na mesma ordem e os resultados foram iguais, inclusive os percentuais de 51, 65,7 e 30.

## Limitações

- A base de famosos depende do que o Wikidata tem de característica física. Muita gente conhecida ficou de fora por não ter cor do cabelo ou dos olhos cadastrada, e a base ficou com mais mulheres (181) do que homens (109).
- Alguns títulos estão no original porque o artigo em português não traz o título brasileiro (por exemplo The Crown e Green Book, que no Brasil também são chamados assim, mas também alguns que têm tradução).
- A árvore deixa várias pessoas na mesma folha quando os atributos não separam mais. Na consulta de exemplo, três atrizes loiras de olhos azuis da mesma geração saem juntas com 100%. Pra separar seria preciso mais uma característica.
- As novelas só têm gênero e época, então as folhas delas são grandes e várias novelas da mesma época saem juntas.
- O ID3 prefere atributos com muitos valores. Por isso o país e a década não entram direto na árvore, só a região e a geração, que são concluídas por regra.
- O elenco usa os quatro primeiros atores na ordem do Wikidata, que nem sempre é a ordem dos créditos.

## Referências

RUSSELL, Stuart; NORVIG, Peter. **Inteligência Artificial: Uma Abordagem Moderna**. 3. ed. Campus, 2013. Seção 18.3.

QUINLAN, J. R. Induction of decision trees. **Machine Learning**, v. 1, n. 1, p. 81-106, 1986.

LIA - Laboratório de Inteligência Artificial da UFC. **Expert SINTA versão 1.1: manual do usuário**. Fortaleza, 1996. Inclui o código-fonte da shell (Expert SINTA VCL) e a base SECAJU.

CODEWEAVERS. **CrossOver Mac**, versão 26. Disponível em: https://www.codeweavers.com/crossover.

WIKIDATA. Base de dados livre. Disponível em: https://www.wikidata.org. Consultas feitas em 1 dez. 2026.
