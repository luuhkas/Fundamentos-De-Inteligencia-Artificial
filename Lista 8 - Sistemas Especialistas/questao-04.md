# Questão 4

Permitir a inspeção é deixar a pessoa ver por dentro como o sistema chegou na resposta: quais regras ele usou, com que fatos, e por que fez cada pergunta. Quem faz isso na arquitetura é o mecanismo de explanação, que o slide define como o que permite responder as perguntas do tipo "por que" e "como".

O primeiro motivo é a confiança de quem usa. O sistema especialista é usado em decisão séria, tipo diagnóstico ou crédito. Uma resposta solta, "a bactéria é tal" ou "crédito negado", ninguém é obrigado a aceitar. Se junto vem "concluí isso porque o local da cultura é o sangue, a morfologia é bastonete e a mancha é gram-positiva", o médico consegue conferir com o que ele sabe e decidir se concorda. Um especialista humano também é cobrado assim, ninguém confia num médico que não explica o diagnóstico.

Também serve pro especialista validar o sistema. O professor falou na aula que a explicação serve até pro especialista humano ver se o sistema está se comportando de forma adequada, se está fazendo coisas logicamente certas. O conhecimento passou por duas mãos antes de chegar na base (do especialista pro engenheiro, do engenheiro pras regras), e pode ter se perdido no caminho. Só olhando o raciocínio dá pra saber se o sistema acertou pelo motivo certo.

Pro engenheiro de conhecimento, a inspeção é o jeito de achar erro. Quando a resposta sai errada, o histórico mostra exatamente qual regra disparou. Aí o conserto é naquela regra. Sem inspeção, o engenheiro teria que adivinhar em qual das centenas de regras está o problema (o MYCIN tinha por volta de 450).

E tem o lado de ensinar. O objetivo do sistema, pelo slide, é transferir a perícia pro computador "e então para outros humanos (não especialistas)". Quem lê a explicação aprende o raciocínio do especialista, não só a resposta.

Isso só é possível porque o conhecimento está em regras. Uma das propriedades das regras de produção no slide é que elas "podem explicar suas conclusões refazendo suas linhas de raciocínio e traduzindo a lógica de cada regra empregada em linguagem natural". Num programa comum a decisão está espalhada no código e não tem como mostrar isso pro usuário.

O manual do Expert Sinta fala a mesma coisa quando explica a proteção por senha. Ele deixa o autor esconder as regras, mas avisa que um sistema que não exibe as regras e não deixa acompanhar a execução "não merece a mesma confiabilidade" de um que dá acesso completo, e recomenda não esconder.

Na questão 14 dá pra ver na prática: se o cliente tem o crédito negado, a loja precisa conseguir dizer se foi por causa do SPC, do atraso ou do valor da compra.

## Resumo de como cheguei na solução

Liguei a palavra "inspeção" do enunciado com o mecanismo de explanação da arquitetura, que é a peça que o professor disse que ainda não tinha aparecido nas outras aulas. Os motivos saíram de pensar em quem é que olha a explicação: o usuário, o especialista, o engenheiro de conhecimento e quem está aprendendo. Depois fui no manual do Sinta ver se ele falava disso e achei o trecho da senha, que defende deixar as regras abertas.
