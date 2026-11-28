# Questão 1

O sistema especialista é uma tentativa de copiar o especialista humano dentro de uma área só, então as semelhanças são as partes que foram copiadas.

A primeira é que os dois sabem muito de um assunto pequeno. O slide define o especialista como o "conhecedor, perito", alguém com conhecimento estendido de uma tarefa específica. O sistema é igual: a área do problema dele é pequena e bem definida. O MYCIN só entende de infecção no sangue, do mesmo jeito que um infectologista não é chamado pra opinar sobre fratura. O professor falou na aula que fazer uma tarefa só não é ser limitado, é ser muito bom naquilo.

Os dois resolvem o problema do mesmo jeito, juntando o que já sabem com os fatos do caso. O médico não sai receitando, ele pergunta o que o paciente sente, compara com o que estudou e conclui. O sistema faz a mesma coisa: pergunta pro usuário, guarda as respostas na memória de trabalho e a máquina de inferência cruza isso com as regras da base de conhecimento até chegar numa conclusão. A base faz o papel do que o especialista tem na cabeça, e a máquina de inferência faz o papel do raciocínio dele.

O conhecimento dos dois vem de fora e é do tipo prático. O humano adquire por treinamento, leitura e experiência. O sistema adquire do próprio humano, com o engenheiro de conhecimento passando a perícia pra base. E nos dois casos boa parte desse conhecimento é heurística, regra de quem já viu muito caso ("se aparecer isso e isso, provavelmente é aquilo"), e não fórmula.

Os dois conseguem explicar a resposta. Se eu pergunto pro médico por que ele pediu um exame, ele explica. O sistema especialista tem o mecanismo de explanação, que responde as perguntas do tipo "por que" e "como" mostrando as regras que usou.

E os dois trabalham com incerteza. O especialista raramente fala com 100% de certeza, ele fala "é bem provável que seja". No Expert Sinta isso vira o grau de confiança da regra (CNF), tipo `suspeita de praga = mosca branca CNF 70%`.

A semelhança para aí. Pelos dois quadros do slide, o humano é criativo, se adapta, tem senso comum e experiência sensorial, e o sistema é "sem inspiração", só sabe o que ensinaram e trabalha com símbolos. Já o conhecimento do sistema é permanente, fácil de copiar e de documentar, consistente e barato. O professor falou que o humano sempre vai ser um especialista muito melhor, e que a máquina entra pra ajudar em áreas específicas.

## Resumo de como cheguei na solução

Peguei a definição de especialista e de sistema especialista do slide e fui colocando uma do lado da outra, parte por parte da arquitetura: o que no humano é a memória virou a base de conhecimento, o que é o raciocínio virou a máquina de inferência, a consulta virou as perguntas da interface. Os dois quadros "especialistas humanos x artificiais" do slide são de diferenças, então usei eles só no final, pra marcar até onde a comparação vale.
