# Questão 7

O slide "Sistemas Convencionais x Sistemas Especialistas" resume a diferença assim: o sistema convencional manipula dados e o sistema especialista manipula conhecimento.

O convencional representa e usa dados (o cadastro do cliente, o valor da compra). O especialista representa e usa conhecimento, que são as regras de como decidir a partir desses dados. Pelo slide do especialista, dado com processamento vira informação, e informação com experiência e treinamento vira conhecimento.

O jeito de resolver também muda. O convencional é algorítmico, segue sempre a mesma sequência de passos que o programador escreveu, em processos repetitivos. O especialista usa heurística e processo de inferência. A ordem em que as regras vão ser usadas não está escrita em lugar nenhum, a máquina de inferência decide durante a consulta conforme as respostas do usuário.

A última linha do slide é sobre no que cada um é bom: o convencional manipula bem grandes bases de dados, e o especialista grandes bases de conhecimento.

Olhando a arquitetura dá pra tirar mais três diferenças que não estão nesse slide.

A primeira é onde fica o conhecimento. Num programa comum a regra de negócio está dentro do código, num monte de if e else. Pra mudar uma regra precisa de um programador, e mexer num if pode quebrar outro. No sistema especialista a base de conhecimento é separada da máquina de inferência, então muda-se a regra na base e o programa continua o mesmo. É isso que permite a shell: a mesma máquina de inferência do Expert Sinta roda o SECAJU ou a base de crédito.

A segunda é a explicação. O programa comum dá o resultado e pronto. O sistema especialista tem o mecanismo de explanação e mostra por que perguntou e como concluiu.

A terceira é a incerteza. O programa comum precisa de todas as entradas e dá uma resposta exata. O especialista aceita resposta com grau de confiança, aceita "não sei" e devolve a conclusão com um CNF, tipo "crédito liberado com 60% de confiança".

Um exemplo com a questão 14. Num sistema comum de loja, a liberação de crédito seria uma função com as condições escritas no código. Funciona, mas quando a loja mudar a política (passar o limite do menor de idade de R$ 300 pra R$ 500, por exemplo) alguém tem que alterar e testar o programa. No sistema especialista o gerente de crédito, que é o especialista, altera a regra 7 e acabou.

A regra de produção também é um se-então, e o professor mesmo falou que "são regras literalmente de if e else". Mas o if do programa é um comando que executa naquela linha, e a regra é um dado que a máquina de inferência consulta quando precisa.

## Resumo de como cheguei na solução

Comecei pelas duas colunas do slide e expliquei cada linha. Depois olhei pra figura da arquitetura procurando o que existe ali e não existe num programa normal, e saíram a base separada, o mecanismo de explanação e o grau de confiança. O exemplo do crédito eu coloquei porque fazendo a questão 14 percebi que eu poderia ter escrito aquilo tudo como um programa com if, e o que muda é quem consegue manter depois.
