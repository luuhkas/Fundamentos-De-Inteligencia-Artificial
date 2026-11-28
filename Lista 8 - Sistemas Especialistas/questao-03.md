# Questão 3

O slide lista três características, e junto de cada uma escrevi como eu faria num programa. Depois coloquei mais três que aparecem em outros slides da aula.

**a) Faz inferências e deduções a partir de informações fornecidas pelo usuário.**

No programa isso são duas partes. A primeira é a interface, que faz uma pergunta pra cada dado que falta e guarda a resposta numa estrutura chamada memória de trabalho (pode ser um dicionário `variável → valor`). A segunda é a máquina de inferência, que é um laço em cima das regras. O slide "Mecanismo e Estratégia de Inferência" já dá o algoritmo:

```
repita
    para cada regra da base
        se todas as premissas da regra estão na memória de trabalho
            então coloca a conclusão da regra na memória de trabalho
            senão passa para a próxima regra
até atingir o objetivo ou nenhuma regra se aplicar mais
```

**b) O conhecimento é aplicado na solução do problema, pra guiar e restringir a busca.**

Aqui o ponto é que o conhecimento não fica misturado no código. As regras ficam numa base separada, como dados: uma lista em que cada item tem as premissas (variável, operador, valor), a conclusão e o grau de confiança. O programa só sabe ler regra, ele não sabe nada de vinho nem de crédito. E é o conhecimento que restringe a busca: em vez de testar todas as combinações de respostas, como uma busca cega faria, o sistema só segue as regras que levam ao objetivo e só pergunta o que essas regras precisam.

**c) A área do problema é pequena e bem definida.**

Isso se implementa na hora de definir as variáveis. Cada variável tem uma lista fechada de valores, e o usuário responde escolhendo num menu, não digitando texto livre. O objetivo também é uma variável com valores fixos (os vinhos possíveis, liberar ou não liberar). Tudo que está fora dessas listas o sistema simplesmente não trata.

**d) Explica como chegou na resposta.**

Enquanto a máquina de inferência roda, ela guarda a lista das regras que foram aceitas e em que ordem. Pra responder "como", o programa mostra essa lista. Pra responder "por que está me perguntando isso", mostra a regra que está sendo avaliada naquele momento.

**e) Trabalha com incerteza.**

Cada valor na memória de trabalho guarda também um número de 0 a 100, e cada regra tem o seu CNF. Na hora de aplicar a regra o programa faz as contas do slide: multiplica as confianças quando as premissas estão ligadas por E, usa c1 + c2 - c1 x c2 quando é OU, e multiplica o resultado pelo CNF da conclusão. Se der menos que 50%, a regra não é aceita.

**f) É fácil de modificar e de aumentar.**

Como a base é separada e as regras são independentes umas das outras, colocar conhecimento novo é acrescentar regra, sem mexer no programa. Pra isso o programa precisa de um editor de base, que é a interface de aquisição da questão 10.

## Resumo de como cheguei na solução

Parti das três características do slide e, pra cada uma, pensei em qual pedaço da arquitetura é responsável por ela, porque implementar a característica é implementar esse pedaço: a inferência é a máquina de inferência mais a memória de trabalho, o conhecimento guiando a busca é a base separada do código, e a área bem definida são as variáveis com valores fechados. As outras três tirei do slide do mecanismo de explanação, dos slides de cálculo de confiança do Expert Sinta e do slide das vantagens das regras.
