# Questão 8

Desenhei a arquitetura a partir da figura que o professor mostrou na aula (a do slide que tem o especialista, o engenheiro de conhecimento e o usuário), incluindo a memória de trabalho, que no slide aparece em outra figura.

![Arquitetura de um sistema especialista](imagens/questao-08.png)

O que está dentro do tracejado é o sistema. Fora ficam as três pessoas envolvidas.

O especialista humano é quem tem a perícia. O engenheiro de conhecimento tira esse conhecimento dele e escreve numa forma que a máquina entende, e o professor falou que ele faz o meio de campo. O usuário é quem consulta o sistema, normalmente alguém que não é especialista.

**As partes do sistema**

- Interface de aquisição: por onde o engenheiro coloca e altera o conhecimento. No Expert Sinta é o editor de bases.
- Base de conhecimento: guarda os fatos e as regras do domínio. É a parte que muda de um sistema pro outro.
- Máquina de inferência: o processador do sistema. Confronta os fatos da memória de trabalho com as regras da base pra tirar conclusões.
- Memória de trabalho: guarda os fatos da consulta atual, tanto os que o usuário informou quanto os que o sistema inferiu. O slide chama isso de contexto da sessão. Ela começa vazia a cada consulta.
- Mecanismo de explanação: responde "por que" e "como", mostrando as regras que foram usadas.
- Interface do usuário: faz as perguntas, recebe as respostas e mostra o resultado e a explicação.

**O sistema como um todo**

Funciona em dois momentos. O primeiro é a construção, que é o lado esquerdo da figura: o especialista passa a perícia pro engenheiro, que usa a interface de aquisição pra montar a base de conhecimento. Isso acontece antes de qualquer consulta e continua depois, toda vez que a base precisa de correção.

O segundo é a consulta, o lado direito. O usuário abre o sistema e a máquina de inferência começa a procurar o objetivo nas regras. Quando uma regra precisa de um fato que não está na memória de trabalho, a interface pergunta pro usuário e a resposta vai pra memória. Quando as premissas de uma regra casam com o que está na memória, a conclusão da regra também vai pra memória, e pode servir de premissa pra outra regra. Isso repete até o objetivo ser atingido ou não ter mais regra pra aplicar. No fim a interface mostra a conclusão, que o slide "Como funciona um SE" chama de perícia: o usuário entra com fatos e recebe perícia de volta. Se ele quiser saber de onde veio a conclusão, o mecanismo de explanação mostra o caminho.

O conhecimento novo que o usuário traz se junta com o conhecimento prévio que está na base, e disso saem fatos novos. É a mesma ideia da Lista 5, só que agora com todas as peças em volta.

A divisão em partes também explica a shell. Tudo que está no tracejado menos a base de conhecimento é igual pra qualquer domínio. O Expert Sinta entrega essas partes prontas e quem cria o sistema só preenche a base e as perguntas.

## Resumo de como cheguei na solução

Juntei duas figuras do slide numa só: a da arquitetura geral, que tem as pessoas, a aquisição e o mecanismo de explanação, e a da memória de trabalho, que mostra ela entre o usuário e a base. O professor comentou que até essa aula a gente não tinha visto a arquitetura completa, e que a memória de trabalho e o mecanismo de explanação eram as partes novas, então fiz questão de ter as duas no desenho. Pra descrever o sistema como um todo segui uma consulta do começo ao fim, porque assim cada parte aparece na hora em que é usada.
