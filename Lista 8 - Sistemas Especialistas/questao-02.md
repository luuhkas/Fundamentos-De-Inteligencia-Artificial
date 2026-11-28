# Questão 2

Criar um sistema especialista é fazer o que o slide chama de transferência de habilidade: passar a perícia de um especialista pra um programa, e depois do programa pra quem não é especialista. O slide lista quatro atividades, e eu coloquei mais uma no começo e uma no fim porque sem elas o processo fica solto.

**1. Escolher o problema**

Tem que ser uma área pequena e bem definida, que hoje só um especialista resolve. "Medicina" não serve, "identificar a bactéria de uma infecção no sangue" serve. Aqui também se define o objetivo, ou seja, que resposta o sistema vai dar no final.

**2. Aquisição do conhecimento**

O engenheiro de conhecimento senta com o especialista e tira dele como ele decide: o que ele pergunta, o que ele observa, que conclusão tira de cada combinação. O professor falou que essa é a parte mais difícil de todas, e não por causa da programação. O especialista sabe fazer, mas não sabe explicar como faz, e quase nunca tem isso documentado.

**3. Representação do conhecimento**

O que foi tirado do especialista precisa ser escrito num formalismo que a máquina entenda. O slide cita regras, redes semânticas e cálculo de predicados. Na aula a escolha foi regra de produção, SE condição ENTÃO conclusão. Antes das regras vem a definição dos objetos, atributos e valores do problema (no exemplo do vinho: prato principal, molho, cor, corpo), porque as regras são escritas em cima deles. Tudo isso forma a base de conhecimento.

**4. Inferência**

Com a base pronta, precisa de uma máquina de inferência que percorra as regras e chegue nas conclusões. Hoje ninguém programa isso do zero. Usa-se uma shell, que é um sistema especialista com a máquina de inferência, a interface e a explicação já prontas, só faltando a base. O professor comparou com uma casca em que a gente troca a parte de dentro. O Expert Sinta é uma shell.

**5. Transferência pro usuário**

É montar a interface: que pergunta aparece pra cada variável, como o resultado é mostrado e como o sistema explica o que concluiu.

**6. Testar e corrigir com o especialista**

Roda-se o sistema em casos que o especialista já sabe a resposta. Quando o sistema erra, o mecanismo de explanação mostra qual regra levou ao erro, e o engenheiro corrige a base. Como as regras são independentes, dá pra ir aumentando a base aos poucos e testando a cada regra nova, e isso continua depois que o sistema está em uso.

## Resumo de como cheguei na solução

A base foi o slide "Transferência de Habilidade", que dá as quatro atividades (aquisição, representação, inferência e transferência pro usuário), e a figura da arquitetura, que mostra quem faz o quê: o especialista fornece, o engenheiro de conhecimento codifica. A escolha do problema eu tirei da característica "área pequena e bem definida", e o teste com o especialista veio do que o professor falou sobre o mecanismo de explanação servir pro humano ver se o sistema está se comportando direito.
