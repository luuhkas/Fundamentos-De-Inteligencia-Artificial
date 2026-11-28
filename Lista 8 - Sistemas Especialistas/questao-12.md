# Questão 12

A aula não tem um slide com esse título, então montei a resposta com o que ela fala sobre como o sistema especialista chega numa solução.

Um processo de resolução de problemas é o caminho que vai da situação inicial, em que se tem um problema e alguns fatos sobre ele, até a solução, passando por uma sequência de passos de raciocínio. No sistema especialista esses passos são as inferências: cada regra aplicada tira dos fatos conhecidos um fato novo, até aparecer o fato que responde o problema.

Um especialista humano resolve assim, e o sistema imita:

1. recebe o problema e define o que precisa descobrir (o objetivo)
2. levanta os fatos do caso, perguntando e observando
3. compara esses fatos com o que ele sabe
4. tira conclusões intermediárias, que levam a novas perguntas
5. chega na conclusão final e consegue justificar

No sistema, o passo 1 é a variável objetivo, o 2 são as perguntas da interface e a memória de trabalho, o 3 e o 4 são a máquina de inferência casando as premissas das regras com a memória e guardando as conclusões, e o 5 é o resultado junto com o mecanismo de explanação. O processo acaba, pelo slide do mecanismo de inferência, "quando detecta-se que um objetivo foi atingido ou que mais nenhuma regra se aplica".

No exemplo do vinho: o problema é escolher um vinho. O usuário informa que o prato principal é peixe e que o sabor é delicado. A regra 3 conclui `melhor cor = branco` e a regra 2 conclui `melhor corpo = leve`. São conclusões intermediárias, que ninguém perguntou mas que são necessárias. Com elas (e a suavidade) a regra 5 conclui `vinho = chenin blanc`. O processo de resolução foi essa cadeia: fatos, regra 3, regra 2, regra 5, solução.

Nas Listas 1 e 2 resolver um problema era buscar: sair do estado inicial e gerar sucessores até achar a meta. Aqui também tem um ponto de partida, um objetivo e passos entre os dois, mas quem escolhe o próximo passo é o conhecimento. Uma das características do slide é que o conhecimento é "usado para guiar e restringir a busca por soluções". O sistema não testa todos os vinhos, ele só segue as regras que os fatos permitem.

O processo pode andar em dois sentidos. No encadeamento pra frente parte-se dos fatos e aplicam-se as regras até chegar numa conclusão, que foi como contei o exemplo do vinho. No encadeamento pra trás parte-se do objetivo e procura-se o que é preciso pra provar ele, que é como o Expert Sinta trabalha e como a máquina resolve a meta `avo(X, lucas)` no exemplo do slide.

## Resumo de como cheguei na solução

Como não achei a definição pronta no slide, procurei onde a aula descreve o sistema resolvendo alguma coisa. Usei o slide "Mecanismo e Estratégia de Inferência", que dá os passos e a condição de parada, e a característica do conhecimento guiando a busca. Depois comparei com o jeito que um especialista de verdade resolve, que é o que o sistema copia, e com a busca das primeiras listas, que era o que "resolver problema" significava no começo da disciplina. Os dois sentidos de encadeamento estão no manual do Expert Sinta.
