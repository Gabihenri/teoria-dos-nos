# Etapa 583-BM — estrutura do quociente de Fox sobre F5

**Data:** 16/12/2026  
**Base verificada:** Etapa 583-BL, commit 6bf35f08e8792ed849f1c85b820b207ec4d86a4f, CI aprovada.  
**Estado:** homologada pela CI 49700085151, execução concluída com sucesso no commit ce01e1229b6cbfa6dcb3da116bd0c65ddd63a95d.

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

## 4. Resultados homologados

A execução sobre a entrada arquivada (SHA-256 `819e2bd7e174b803576aa201c905b01dbcd073ad8f4f02fcdd7354744ebfb533`) confirmou:

- dimensão ambiente: 1.875;
- dimensão do submódulo M: 296;
- dimensão do quociente Q: 1.579;
- postos de A1–A4 menos identidade: 305 cada;
- postos de B1–B4 menos identidade: 303 cada;
- dimensão dos coinvariantes globais Q_H: 75;
- dimensão dos invariantes globais Q^H: 86;
- para o primeiro fator S5: coinvariantes 359 e invariantes 359;
- para o segundo fator S5: coinvariantes 367 e invariantes 367;
- 36 relações de Coxeter/comutação verificadas na apresentação dos geradores.

A diferença global 86−75=11 é significativa: se Q fosse semissimples como módulo de F5[H], as multiplicidades de cópias do módulo trivial calculadas por invariantes e coinvariantes coincidiriam. Portanto, Q **não é semissimples** como F5[H]-módulo. Essa conclusão é sobre o módulo finito explicitamente construído.

## 5. Interpretação e limites

Invariantes e coinvariantes medem, respectivamente, vetores fixos e o maior quociente trivial. Eles não fornecem, isoladamente, uma decomposição em fatores de composição nem uma classificação do módulo. Como o corpo tem característica 5, não se pode aplicar Maschke a H, pois 5 divide |H|=14400.

Nenhum resultado positivo no quociente demonstra pertencimento ao fecho normal; nenhum resultado sobre o módulo substitui a verificação topológica/periférica. O estudo permanece em andamento, sem alegações de originalidade ou prioridade; bibliografia preliminar. O certificado JSON está anexado à execução da CI.
