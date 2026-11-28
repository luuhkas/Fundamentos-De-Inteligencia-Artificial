# Questão 15

O sistema de meios instrucionais não aparece nos slides nem no vídeo da aula 9, que usam os exemplos da praia, do vinho e do SECAJU. Encontrei ele no livro do Negnevitsky, que está nas referências da aula: é o MEDIA ADVISOR, do capítulo 2. Ele recomenda o meio pra dar um treinamento (oficina, aula, vídeo) conforme o trabalho da pessoa que vai ser treinada. Traduzi os nomes pro português e escrevi as regras na sintaxe do Expert Sinta. Os botões e as janelas que cito são os do manual do Sinta.

O professor resumiu a criação em quatro passos no slide (estabelecer variáveis, estabelecer objetivos, estabelecer interfaces, criar as regras). Coloquei esses quatro e o que vem antes e depois deles.

**1. Planejar a base**

Antes de abrir o programa, define-se o que o sistema vai responder e de que informações ele precisa. No sistema de meios instrucionais a resposta é o meio instrucional, e ela depende de três informações sobre quem será treinado: com que tipo de material a pessoa lida no trabalho, o que ela faz no trabalho e se precisa de retorno sobre o progresso durante o treinamento. Entre as perguntas e a resposta existem dois conceitos intermediários, a situação de estímulo e a resposta ao estímulo.

Depois, no Sinta, cria-se a base em Arquivo | Novo. Ela é salva num arquivo .BCM.

**2. Criar as variáveis e os valores**

Na janela da base (Knowledge-in-a-Box), botão Variáveis. Cada variável é adicionada com a sua lista de valores, e pra cada uma se marca se é numérica, univalorada ou multivalorada. O Sinta obriga a criar as variáveis antes das regras, porque as regras são montadas escolhendo variável e valor em listas.

```
ambiente               papéis, manuais, documentos, livros-texto,
                       figuras, ilustrações, fotografias, diagramas,
                       máquinas, edificações, ferramentas,
                       números, fórmulas, programas de computador      multivalorada

trabalho               palestrar, aconselhar, orientar,
                       construir, consertar, diagnosticar defeitos,
                       escrever, digitar, desenhar,
                       avaliar, raciocinar, investigar                 multivalorada

feedback               necessário, não necessário                      univalorada

situação de estímulo   verbal, visual, objeto físico, simbólica        multivalorada

resposta ao estímulo   oral, prática, documentada, analítica           multivalorada

meio instrucional      oficina, aula expositiva com tutorial,
                       videocassete, dramatização                      multivalorada
```

A univalorada só guarda um valor por consulta. O `feedback` é assim, porque ou ele é necessário ou não é. Quando a máquina procura uma univalorada, ela para no primeiro valor que achar. A multivalorada pode acumular vários valores, e a máquina continua procurando até passar por toda a base. Marquei `ambiente` e `trabalho` como multivaloradas porque uma pessoa pode lidar com manuais e com máquinas no mesmo emprego, e na tela isso muda o menu de escolha única pra múltipla escolha. Com isso as variáveis concluídas a partir delas também precisam ser multivaloradas, senão o segundo valor apagaria o primeiro. No livro o exemplo é respondido com um valor só em cada pergunta, e nesse caso o resultado é o mesmo dos dois jeitos.

Nesse sistema não tem variável numérica. Seria o caso se existisse algo como "quantidade de alunos na turma".

**3. Definir a variável objetivo**

Botão Objetivos. A janela tem duas listas, a das variáveis comuns e a das variáveis objetivo, e passa-se pra segunda o que o sistema deve descobrir.

Aqui a variável objetivo é `meio instrucional`. É por ela que a máquina de inferência começa. Sem objetivo definido o Sinta não faz nada na consulta. As variáveis `situação de estímulo` e `resposta ao estímulo` também são concluídas por regras, mas não são objetivo: elas são passos intermediários e o usuário não precisa ver.

**4. Criar as regras**

Botão Nova Regra. Cada premissa é montada com conectivo (E, OU), variável, operador e valor. A conclusão só aceita o operador de atribuição e recebe o grau de confiança. Se o campo ficar vazio, vale 100%. A ordem das regras pode ser mudada arrastando na lista.

São 14 regras. As quatro primeiras classificam o ambiente numa situação de estímulo:

```
Regra 1
SE ambiente = papéis
OU ambiente = manuais
OU ambiente = documentos
OU ambiente = livros-texto
ENTÃO situação de estímulo = verbal CNF 100%

Regra 2
SE ambiente = figuras
OU ambiente = ilustrações
OU ambiente = fotografias
OU ambiente = diagramas
ENTÃO situação de estímulo = visual CNF 100%

Regra 3
SE ambiente = máquinas
OU ambiente = edificações
OU ambiente = ferramentas
ENTÃO situação de estímulo = objeto físico CNF 100%

Regra 4
SE ambiente = números
OU ambiente = fórmulas
OU ambiente = programas de computador
ENTÃO situação de estímulo = simbólica CNF 100%
```

As quatro seguintes classificam o trabalho numa resposta ao estímulo:

```
Regra 5
SE trabalho = palestrar
OU trabalho = aconselhar
OU trabalho = orientar
ENTÃO resposta ao estímulo = oral CNF 100%

Regra 6
SE trabalho = construir
OU trabalho = consertar
OU trabalho = diagnosticar defeitos
ENTÃO resposta ao estímulo = prática CNF 100%

Regra 7
SE trabalho = escrever
OU trabalho = digitar
OU trabalho = desenhar
ENTÃO resposta ao estímulo = documentada CNF 100%

Regra 8
SE trabalho = avaliar
OU trabalho = raciocinar
OU trabalho = investigar
ENTÃO resposta ao estímulo = analítica CNF 100%
```

E as seis últimas concluem o objetivo:

```
Regra 9
SE situação de estímulo = objeto físico
E resposta ao estímulo = prática
E feedback = necessário
ENTÃO meio instrucional = oficina CNF 100%

Regra 10
SE situação de estímulo = simbólica
E resposta ao estímulo = analítica
E feedback = necessário
ENTÃO meio instrucional = aula expositiva com tutorial CNF 100%

Regra 11
SE situação de estímulo = visual
E resposta ao estímulo = documentada
E feedback = não necessário
ENTÃO meio instrucional = videocassete CNF 100%

Regra 12
SE situação de estímulo = visual
E resposta ao estímulo = oral
E feedback = necessário
ENTÃO meio instrucional = aula expositiva com tutorial CNF 100%

Regra 13
SE situação de estímulo = verbal
E resposta ao estímulo = analítica
E feedback = necessário
ENTÃO meio instrucional = aula expositiva com tutorial CNF 100%

Regra 14
SE situação de estímulo = verbal
E resposta ao estímulo = oral
E feedback = necessário
ENTÃO meio instrucional = dramatização CNF 100%
```

As regras 1 a 8 só usam OU e as regras 9 a 14 só usam E. Isso é bom porque não depende da precedência entre E e OU, que no Sinta é uma opção de configuração.

**5. Fatores de confiança**

No livro esse sistema não tem incerteza, então todas as regras ficaram com CNF 100%. Mas o Sinta calcula a confiança em toda consulta, e dá pra mostrar as contas do slide com ele.

O grau de confiança entra por dois lugares: no CNF que o autor coloca na conclusão de cada regra, e na resposta do usuário, que pode dizer o quanto tem certeza. Supondo que o usuário responda `ambiente = máquinas` com 80% de certeza, `trabalho = consertar` com 100% e `feedback = necessário` com 100%:

```
Regra 3   premissa com 80%, CNF da regra 100%
          situação de estímulo = objeto físico com 0,80 x 1,00 = 80%

Regra 6   resposta ao estímulo = prática com 1,00 x 1,00 = 100%

Regra 9   três premissas ligadas por E: 0,80 x 1,00 x 1,00 = 0,80
          meio instrucional = oficina com 0,80 x 1,00 = 80%
```

Se o autor achasse que a regra 9 nem sempre vale e colocasse CNF 90% nela, o resultado seria 0,80 x 0,90 = 72%.

O caso do OU aparece se o usuário marcar dois ambientes do mesmo grupo, por exemplo `máquinas` com 80% e `ferramentas` com 70%. A premissa da regra 3 fica com 0,80 + 0,70 - 0,80 x 0,70 = 0,94 = 94%.

A mesma fórmula serve quando a variável recebe o mesmo valor duas vezes. As regras 10, 12 e 13 concluem `aula expositiva com tutorial`. Se numa consulta com várias respostas marcadas duas delas forem aceitas, uma com 80% e outra com 60%, o valor final é 0,80 + 0,60 - 0,80 x 0,60 = 0,92 = 92%.

O Sinta só considera uma igualdade verdadeira se a confiança for de pelo menos 50%. Abaixo disso a regra não é aceita.

**6. Montar a interface**

Botão Interface. Pra cada variável que o usuário vai responder, escreve-se a pergunta e, se quiser, um texto de explicação que aparece quando o usuário pede o motivo da pergunta. Também se marca se a resposta pode ter grau de confiança. Os menus o Sinta monta sozinho com os valores da variável. Sem a pergunta escrita, ele mostraria "Qual o valor de ambiente?".

```
ambiente   Com que tipo de material o treinando lida no trabalho?
           motivo: o material indica a situação de estímulo do treinamento.

trabalho   O que o treinando faz no trabalho?
           motivo: a atividade indica como ele deve responder durante o treinamento.

feedback   É necessário dar retorno ao treinando sobre o seu progresso durante o treinamento?
           motivo: alguns meios, como o videocassete, não permitem retorno.
```

Só essas três têm pergunta. As outras são sempre concluídas por regras. No botão Informações dá pra colocar o nome da base, os autores e um texto de abertura.

**7. Consultar**

A consulta é iniciada pelo menu ou pela barra de ferramentas. Usei o mesmo caso do livro: um treinando que lida com máquinas, trabalha consertando e precisa de feedback. Acompanhei na mão o que a máquina de inferência do Sinta faz, com encadeamento pra trás.

```
objetivo: meio instrucional

Regra 9 é a primeira que conclui o objetivo. Precisa de situação de estímulo.
    Regra 1 conclui situação de estímulo. Precisa de ambiente.
        nenhuma regra conclui ambiente -> PERGUNTA 1   resposta: máquinas
    Regra 1 falha. Regra 2 falha.
    Regra 3 aceita -> situação de estímulo = objeto físico
    Regra 4 falha.
  primeira premissa da regra 9, ok. Precisa de resposta ao estímulo.
    Regra 5 conclui resposta ao estímulo. Precisa de trabalho.
        nenhuma regra conclui trabalho -> PERGUNTA 2   resposta: consertar
    Regra 5 falha.
    Regra 6 aceita -> resposta ao estímulo = prática
    Regras 7 e 8 falham.
  segunda premissa da regra 9, ok. Precisa de feedback.
        nenhuma regra conclui feedback -> PERGUNTA 3   resposta: necessário
Regra 9 aceita -> meio instrucional = oficina (100%)
Regras 10 a 14 falham (o objetivo é multivalorado, então a máquina olha todas).
```

Resultado: `meio instrucional = oficina`, que é a mesma resposta do livro (workshop).

**8. Explicações**

Durante a consulta, cada pergunta tem o botão de por quê, que mostra o motivo escrito na interface. Também dá pra entrar no modo de acompanhamento, em que o depurador mostra a regra que está sendo analisada e a consulta avança passo a passo.

No final, a janela de resultados tem quatro abas:

- Resultados: os valores do objetivo com o grau de confiança. Aqui, oficina com 100%.
- Histórico: a árvore de pesquisa, com o caminho das regras até a conclusão. Na consulta acima ela mostraria a regra 9 aceita, e dentro dela a regra 3 e a regra 6, que forneceram as duas primeiras premissas.
- Todos os valores: o valor de todas as variáveis no fim da consulta, inclusive as intermediárias (`situação de estímulo = objeto físico`, `resposta ao estímulo = prática`).
- O sistema: todas as regras da base.

É com o histórico que se responde "como": a oficina foi recomendada porque o treinando lida com máquinas, que são objeto físico (regra 3), trabalha consertando, que é resposta prática (regra 6), e precisa de feedback (regra 9). E é nessa hora que o especialista confere se o sistema raciocinou do jeito que ele raciocinaria, como na questão 4.

## Resumo de como cheguei na solução

A primeira coisa foi achar o sistema de meios instrucionais, que não estava no material da aula. Fui nas referências do slide e ele está no Negnevitsky. Depois li o manual do Expert Sinta que veio no zip da aula pra saber a ordem dos passos e o nome de cada janela, e fui encaixando o sistema do livro em cada passo.

Os objetos do livro viraram variáveis com lista de valores. Como o livro não tem variável multivalorada nem fator de confiança, e o enunciado pede pra explicitar os dois, marquei como multivaloradas as variáveis em que cabe mais de uma resposta e fiz as contas de confiança supondo respostas com menos de 100% de certeza, com as fórmulas dos slides. A consulta eu fiz com o mesmo caso do livro, pra poder comparar o resultado.
