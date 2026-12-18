# Etapa 583-CZ.3-AH.7.467 — extensão relativa à fronteira — 18/12/2026

**Branch:** `research/ah7-467-relative-boundary-extension`  
**Base:** AH.7.466, branch `research/ah7-466-combinatorial-map-isomorphism`.

## Auditoria bibliográfica
O princípio de Heffter–Edmonds–Ringel identifica sistemas de rotação com embeddings celulares de grafos em superfícies orientadas. Gross & Tucker (2021), seção 2, DOI 10.54550/ECA2021V1S1S1, expõem a composição da rotação com a involução de reversão para obter as caminhadas faciais e registram a equivalência topológica por sistemas de rotação. Mohar & Thomassen (2001), *Graphs on Surfaces*, teorema 3.2.4, afirmam a unicidade da embedding celular orientada a menos de homeomorfismo dada a rotação.

## Passagem ao disco
Para patches em disco, o modelo deve ser aumentado por um ciclo de fronteira simples. A fronteira é uma caminhada facial distinguida após considerar o grafo no 2-esfera. A hipótese de genus zero e conectividade é verificada por V-E+F=2. A isomorfia deve preservar a ordem cíclica orientada de todos os vértices da fronteira, não apenas os portos de cruzamento. A face externa identifica o lado a remover ao restringir a esfera ao disco.

Sob essas hipóteses, o princípio de rotação fornece equivalência de embeddings. Com a fronteira integralmente marcada e parametrizações correspondentes nas arestas, a equivalência pode ser escolhida ponto a ponto relativa à fronteira. O Alexander trick implica que um homeomorfismo do disco fixando a fronteira ponto a ponto é isotópico à identidade relativamente à fronteira.

## Verificação computacional
Fixtures sintéticas: patch triangular com vértice interior e renomeação completa de darts; caso com dart externo marcado incorretamente. O verificador confere α, σ, conectividade, ciclo de fronteira simples, face externa, Euler χ=2 e isomorfismo marcado. Sete testes cobrem também duplicação de portos, fronteira não simples, conectividade e condições de permutação.

## Limites
O resultado não é novo: é uma aplicação do princípio clássico com a fronteira explicitamente marcada. A garantia vale para mapas codificados que satisfazem as hipóteses; não valida a transcrição da figura G2. A fronteira AH.7.466 marca portos associados a darts, mas não codifica por si só toda a subdivisão e parametrização do ciclo de fronteira. O certificado AH.7.467 exige essa estrutura adicional. As etapas AH.7.370–379 sobre costura celular e colapso relativo são complementares, mas não substituem a verificação de que o patch G2 corresponde ao modelo aumentado.
