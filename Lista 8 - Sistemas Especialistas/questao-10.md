# Questão 10

Um sistema especialista conversa com dois tipos de pessoa: quem coloca o conhecimento e quem usa. Cada um tem a sua interface.

**Interface de aquisição**

É a parte do sistema por onde o conhecimento entra na base. Na figura da arquitetura é a caixa "Aquisição de Conhecimento", que fica entre o engenheiro de conhecimento e a base.

Sem ela, colocar ou mudar uma regra seria programar. Com ela o engenheiro de conhecimento, ou o próprio especialista, cria variáveis, escreve regras e corrige a base sem mexer em código. Como a base cresce aos poucos e é corrigida muitas vezes, isso pesa bastante. Ela também evita erro. No Expert Sinta a regra é montada escolhendo a variável e o valor em listas, então não tem como escrever uma regra com um valor que não existe.

Pra implementar, o jeito mais simples seria um arquivo de texto com as regras num formato fixo, que o programa lê. O Expert Sinta faz com um editor visual, a janela "Knowledge-in-a-Box", que tem um botão pra cada parte da base:

- Variáveis: cria a variável, os valores dela e marca se é univalorada, multivalorada ou numérica
- Objetivos: escolhe quais variáveis o sistema deve descobrir
- Nova Regra: abre o editor de regra, onde cada premissa é montada com conectivo, variável, operador e valor, e a conclusão recebe o grau de confiança
- Interface: escreve a pergunta de cada variável
- Informações: nome da base, autores e texto de abertura

**Interface do usuário**

É a parte que conversa com quem está consultando. Ela faz as perguntas, recebe as respostas e mostra o resultado e a explicação.

O usuário normalmente não é especialista nem programador, e não vai ler regra. A interface pega o que a máquina de inferência precisa ("o valor da variável molho") e transforma numa pergunta que a pessoa entende ("O prato tem molho? Qual?"). O professor falou que a interface vai conduzindo as perguntas, e que as respostas do usuário é que levam o sistema a tomar a decisão. Ela só pergunta o necessário, porque quem pede a pergunta é a regra que está sendo avaliada.

No Expert Sinta ela é construída sozinha pela shell a partir das variáveis. Cada pergunta vira um menu com os valores da variável, de escolha única se a variável é univalorada e de múltipla escolha se é multivalorada, e variável numérica vira um campo pra digitar o número. O autor da base só escreve o texto da pergunta, e se não escrever o Sinta pergunta um genérico "Qual o valor de x?". Pode ter um campo pro usuário dizer o grau de confiança da resposta, e ele pode deixar tudo em branco quando não sabe responder. No final vem a janela de resultados, com o valor do objetivo e o CNF, e as abas de histórico, de todos os valores e das regras do sistema.

Num programa próprio daria pra fazer com um formulário ou até no terminal, com pergunta e resposta, só que as opções de resposta teriam que ser fechadas.

A de aquisição é usada poucas vezes, por quem entende do domínio e monta a base. A do usuário é usada em toda consulta, por alguém que não precisa nem saber que existem regras por trás.

## Resumo de como cheguei na solução

Localizei as duas na figura da arquitetura do slide, uma de cada lado da base de conhecimento, e isso já mostrou quem usa cada uma. Como o slide não detalha a implementação, fui no manual do Expert Sinta, que tem um capítulo pra cada lado: o capítulo II é a interface de aquisição (variáveis, objetivos, regras, perguntas) e o capítulo III é a interface do usuário (os menus e a janela de resultados). Em cada uma respondi o que o enunciado pede: o que é, pra que serve e como implementar.
