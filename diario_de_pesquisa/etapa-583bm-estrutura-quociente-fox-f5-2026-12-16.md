# Etapa 583-BM — estrutura do quociente de Fox sobre F5

**Data:** 16/12/2026  
**Base verificada:** Etapa 583-BL, commit 6bf35f08e8792ed849f1c85b820b207ec4d86a4f, CI aprovada.  
**Estado:** implementação publicada; resultados numéricos aguardam CI.

## 1. Objeto

Seja V=F5^1875 o espaço ambiente das três derivadas de Fox e M o submódulo H-invariante gerado pelas translações dos vetores dos relatores, com dimensão 296. Estuda-se o módulo quociente Q=V/M, de dimensão 1579.

## 2. Ação induzida

Para cada uma das oito transposições adjacentes que geram H=S5×S5, o programa aplica a permutação de linhas no espaço ambiente e reduz o resultado à forma normal módulo M. Isso produz a ação linear induzida em Q.

A base do quociente é indexada pelas 1.579 coordenadas não pivô da base escalonada de M. A forma normal torna a representação computável sem construir uma matriz densa completa de dimensão 1.579².

## 3. Verificações

O verificador testa, em cada vetor da base de Q:
- as relações s_i²=1;
- as relações de trança s_i s_{i+1} s_i=s_{i+1}s_i s_{i+1};
- a comutação de geradores não adjacentes;
- a comutação entre os dois fatores S5.

Calcula também:
- postos de cada operador s_i−I;
- dimensão dos coinvariantes Q_H=Q/⟨(h−1)Q:h∈H⟩;
- dimensão dos invariantes Q^H;
- dimensões análogas para cada fator S5.

## 4. Interpretação e limites

Invariantes e coinvariantes medem, respectivamente, vetores fixos e o maior quociente trivial. Eles não fornecem, isoladamente, uma decomposição em fatores de composição nem uma classificação do módulo. Como o corpo tem característica 5, não se pode aplicar Maschke a H, pois 5 divide |H|=14400.

Nenhum resultado positivo no quociente demonstra pertencimento ao fecho normal; nenhum resultado sobre o módulo substitui a verificação topológica/periférica. O estudo permanece exploratório, sem alegações de originalidade ou prioridade; bibliografia preliminar.
