# Auditoria — suavização relativa e isotopia PL (14/12/2026)

## Pergunta

Podemos suavizar uma isotopia PL entre enlaces poligonais, mantendo controle dos extremos, para aplicar a prova suave de Reidemeister por transversalidade?

## Resultado da auditoria

A resposta não pode ser afirmada apenas pelo fato de que cada enlace poligonal isolado admite arredondamento local dos vértices.

É preciso distinguir:
- suavização de cada enlace em separado;
- suavização da família inteira de embeddings parametrizada por t;
- controle relativo dos extremos para preservar os diagramas inicial e final (ao menos até isotopia planar).

A primeira é uma construção local padrão: arredondam-se vértices em pequenas bolas disjuntas do restante do enlace. Mantida a vizinhança suficientemente pequena, o tipo é preservado. Manturov, *Knot Theory*, 2ª ed. (2018), §2.1, adverte que a aproximação poligonal precisa ser suficientemente boa para que o arredondamento preserve a classe.

Isso não prova a segunda nem a terceira afirmação.

## Lema necessário ainda não demonstrado

Para uma concordância PL level-preserving F:S¹×I→R³×I entre enlaces poligonais, seria necessário obter uma família suave G_t de embeddings, com controle relativo dos extremos e preservação da isotopia representada por F.

Não foi encontrada, nesta rodada, uma fonte consultada que forneça exatamente essa afirmação com as condições de extremos requeridas. Portanto, o lema permanece pendente e não será usado tacitamente.

## Decisão

Manter a prova de Queffelec como comparação suave independente. Priorizar uma reconstrução diretamente PL do argumento de Kawauchi:
1. escrever explicitamente a família local associada a um disk move sobre 2-simplexo;
2. escolher subdivisão e perturbação PL em posição geral;
3. classificar as singularidades da projeção no filme PL;
4. verificar a informação de sobre/baixo;
5. tratar arestas e vértices compartilhados entre os 2-símplices.

## Referência consultada

V. Manturov, *Knot Theory*, 2nd ed., CRC Press, 2018, §2.1, especialmente a discussão de polygonal links e aproximação/suavização. A fonte é usada apenas para a observação sobre suavização de um enlace individual, não para uma afirmação relativa sobre famílias.

## Estado

- Suavização local de enlace poligonal: aceita como construção local padrão, com vizinhança suficientemente pequena.
- Suavização de isotopia PL relativa aos extremos: não demonstrada.
- Prova PL independente de Kawauchi: ainda em auditoria.
- Nenhuma conclusão nova sobre o Teorema de Reidemeister foi proclamada.
