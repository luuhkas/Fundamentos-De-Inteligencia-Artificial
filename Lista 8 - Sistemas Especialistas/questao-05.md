# Questão 5

**Domínios**

O sistema especialista serve pra qualquer área em que exista um perito, o conhecimento dele caiba em regras e o problema seja pequeno e bem definido. Juntando o que apareceu na aula:

- medicina: diagnóstico e indicação de tratamento. É a área com mais sistemas famosos.
- química: identificar a estrutura de um composto a partir de resultado de análise.
- agricultura: identificar praga e doença em plantação. A base SECAJU, que vem junto com o Expert Sinta, é disso.
- finanças e comércio: decidir se libera crédito pra um cliente, que é o problema da questão 14.
- informática: depuração de código e configuração de redes de computadores (esse último é exemplo do manual do Sinta).
- meteorologia, com previsão do tempo, e educação, com instrução. O professor citou as duas na aula.
- indústria: monitoramento e controle de equipamento.

O professor comentou que tem muito sistema especialista no dia a dia sem a gente perceber. Acho que é verdade, porque quando uma loja ou um atendimento segue um roteiro de perguntas e no fim dá uma decisão, por trás tem uma base de regras.

**Três exemplos**

Os três são do slide "Exemplos de SE de Sucesso".

O MYCIN é o mais conhecido. Ele usa parâmetros de análises de sangue pra diagnosticar infecções bacterianas. A base tem cerca de 450 regras e foi construída ao longo de vários anos com conhecimento de vários especialistas. O desempenho chegou a superar o de especialistas. É todo feito com regras de produção, no formato objeto-atributo-valor, como a regra 102 que o slide mostra ("se o local da cultura for o sangue e a morfologia do organismo for bastonete...").

O DENDRAL foi o primeiro sistema especialista, de meados dos anos 60. Ele trata espectros de massa e respostas magnéticas a nível nuclear pra dar informação sobre a estrutura molecular de compostos desconhecidos. É o trabalho de um químico analisando o resultado do aparelho.

O INTERNIST é da medicina interna. A diferença pro MYCIN é que ele não fica num problema só: consegue combinar problemas separados que acontecem ao mesmo tempo no mesmo paciente. O slide diz que é um dos mais completos da medicina.

Fora os três, tem o SECAJU, que é brasileiro e foi feito pelo CNPAT. Ele pergunta o que o agricultor está vendo no cajueiro (galerias nos ramos, folhas com fumagina, castanha broqueada) e responde qual é a praga ou a doença, com grau de confiança.

## Resumo de como cheguei na solução

Separei a questão em duas. Pros domínios, olhei em que área está cada sistema que apareceu na aula e no material do Sinta e completei com as áreas que o professor citou falando (diagnóstico médico, previsão do tempo, depuração de código e instrução). Pros exemplos usei os três do slide, porque são os que eu tenho a descrição do professor, e coloquei o SECAJU por ser o que dá pra abrir e testar.
