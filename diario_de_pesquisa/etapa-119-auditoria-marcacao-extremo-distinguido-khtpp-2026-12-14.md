# Etapa 119 — Auditoria da marcação do extremo distinguido no kht++ — 14/12/2026

## 1. Pergunta

A implementação kht++ contém algum dado que permita recuperar qual dos quatro extremos de um tangle é o extremo distinguido (*), usado para construir \(S^2_{4,*}\) em KWZ19?

## 2. Escopo e versão

Auditoria do repositório público \`cbz20/khtpp\`, commit:
\`a8be0afe9d8e80396449eeb891930b62f47a0cf8\`.

Arquivos examinados:
- \`docs/Input.md\`;
- \`sources/headers/Tangles.h\`;
- \`sources/modules/Tangles.cpp\`;
- \`sources/headers/Complex.h\`;
- \`sources/modules/Complex.cpp\`.

## 3. Estrutura de dados de Tangle

Em \`sources/headers/Tangles.h\`, a classe \`Tangle\` armazena:
- \`slices\): sequência de fatias elementares;
- \`cuts\): orientações dos cortes horizontais;
- \`symmetry\): booleano que indica se o diagrama representa um nó com inversão forte;
- \`fixed_orientations\): booleano que indica correção automática de orientações incompatíveis.

A interface fornece \`top_orient()\`, \`bot_orient()\`, \`is_symmetric()\`, \`tanglestring()\` e métodos de desenho/cálculo. Não há membro, argumento do construtor ou método que marque um dos quatro extremos como distinguished endpoint.

O construtor padrão recebe apenas a string de fatias, o vetor \`top_orient\` e a opção \`auto_correct\`.

## 4. O significado do prefixo s.

A documentação \`docs/Input.md\`, seção sobre inversões fortes, diz que o prefixo \`s.\` indica um nó fortemente invertível. O diagrama mostra um eixo vertical pontilhado e apenas metade do diagrama; a outra metade é obtida por rotação de \(180^\circ\) em torno do eixo.

No construtor de \`Tangles.cpp\`:
- \`symmetry\` começa falso;
- se a string começa por \`s\`, \`symmetry\` passa a verdadeiro;
- a orientação superior é adaptada para a codificação simétrica;
- o prefixo é removido antes de interpretar as fatias;
- cruzamentos no índice 0 recebem tratamento especial para impor a simetria.

Esse dado codifica uma inversão forte e o quociente diagramático correspondente. Não é um identificador de um puncture distinguido na fronteira do tangle.

## 5. Aplicação aos dados do atlas

As palavras auditadas para \(T_{4_1}\) e \(T_b\) não começam pelo prefixo \`s.\`. Seus vetores superiores são, respectivamente, \((1,0)\) e \((1,1)\).

Esses vetores descrevem apenas as orientações dos fios que atravessam o corte superior, ordenados da esquerda para a direita. Não designam um extremo da fronteira como especial.

Mesmo que uma representação equivalente de \(T_{4_1}\) fosse codificada com \`s.\`, isso registraria a escolha de uma inversão forte, não automaticamente a escolha do extremo distinguido de KWZ19. A literatura separa explicitamente os dados de tangle apontado e a estrutura de inversão forte.

## 6. Resultado lógico

**Conclusão da auditoria da implementação:** a marcação do extremo distinguido não é recuperável apenas da estrutura \`Tangle\` e dos dados de entrada descritos pelo kht++.

A afirmação é uma conclusão sobre o esquema de dados e a interface examinados, não uma impossibilidade de recuperar a marcação a partir de informação geométrica externa. Uma figura do tangle, uma descrição da involução e uma identificação explícita da fronteira podem fornecer dados adicionais que não estão codificados na string de Morse.

Em particular, a ausência do campo não prova que as quatro escolhas sejam geometricamente equivalentes. Significa que a implementação não registra qual delas foi escolhida.

## 7. Consequência para a pesquisa

1. Não inferir o puncture especial a partir de \((1,0)\), \((1,1)\), da ordem esquerda-direita ou da presença de \`s.\`.
2. Procurar nos dados originais KWZ21a, nas figuras de strong inversions do figure-eight e na construção geométrica de §7.6 qual extremo é distinguido na convenção usada pelos autores.
3. Para a soma de §7.8, reconstruir separadamente a identificação dos quatro pontos de cada fronteira e o transporte do ponto especial.
4. Só depois comparar a soma geométrica com as palavras do atlas.

## 8. Classificação

- **Verificado no código:** membros e métodos de \`Tangle\`, construtor, significado de \`s.\` e orientação dos cortes.
- **Conclusão estrutural:** a marcação * não é um campo da representação kht++ auditada.
- **Não determinado:** qual extremo os autores escolheram nos dados originais e como é transportado na soma.
- **Sem alegação de novidade.**

## 9. Referências e código

- Repositório kht++ no commit auditado: https://github.com/cbz20/khtpp/tree/a8be0afe9d8e80396449eeb891930b62f47a0cf8
- \`docs/Input.md\`: https://github.com/cbz20/khtpp/blob/a8be0afe9d8e80396449eeb891930b62f47a0cf8/docs/Input.md
- \`sources/headers/Tangles.h\`: https://github.com/cbz20/khtpp/blob/a8be0afe9d8e80396449eeb891930b62f47a0cf8/sources/headers/Tangles.h
- \`sources/modules/Tangles.cpp\`: https://github.com/cbz20/khtpp/blob/a8be0afe9d8e80396449eeb891930b62f47a0cf8/sources/modules/Tangles.cpp
- KWZ19, Definition 1.11 e Theorem 1.13.
- KWZ24, §§7.6 e 7.8.
