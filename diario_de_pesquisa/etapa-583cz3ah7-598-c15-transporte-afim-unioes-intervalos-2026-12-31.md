# AH.7.598-C15 — transporte afim das uniões normalizadas de intervalos

**Data:** 31/12/2026

## Construção

Para cada classe de suporte transladado, os intervalos são expressos no parâmetro da direção inteira primitiva canônica. Sob a transformação afim \(x\mapsto Hx+a\), a direção \(d\) é enviada a \(Hd=cD\), onde \(D\) é a direção primitiva canônica da classe-alvo e \(c\in\mathbb Z\setminus\{0\}\) é o fator exato de reparametrização.

O ponto-base transformado é alinhado ao suporte representativo da classe-alvo por uma translação inteira. O parâmetro de cada intervalo é então transportado pela aplicação afim unidimensional correspondente, incluindo o fator \(c\). As uniões de intervalos são comparadas como listas ordenadas de intervalos racionais fechados.

## Critério

A etapa exige que a transformação induza uma permutação bijetiva das classes e que, para cada classe, a união transportada coincida exatamente com a união normalizada da classe-alvo.

## Limites

A auditoria depende da enumeração finita de segmentos de AH.583 e das classes de suportes derivadas dela. Mesmo uma CI aprovada não demonstra que essas uniões finitas sejam todas as arestas ou células unidimensionais do arranjo toroidal, nem constrói o poset CW completo.

## Próximo passo

AH.599: verificar involutividade da ação induzida sobre classes e intervalos normalizados, incluindo o retorno exato após duas aplicações.
