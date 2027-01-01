# AH.7.670-C15 — invariância exata de incidência sob transformações afins

**Data:** 01/01/2027  
**Estado:** homologada computacionalmente.  
**Verificador:** `verificadores/ah7670_c15_exact_affine_incidence.py`  
**CI:** `53088677072` — sucesso.

## Objetivo

Verificar se a relação de incidência entre hiperplanos e vértices é preservada quando pontos, hiperplanos e domínio ambiente são submetidos simultaneamente a transformações afins racionais invertíveis.

## Método

Para (x'=Ax+b), com (A\in GL(4,\mathbb Q)), um hiperplano (n^Tx=c) é transportado pela ação dual:
[
n'=A^{-T}n,\qquad c'=c+(A^{-T}n)^Tb.
]
Cada vértice é transportado por (x'=Ax+b). A relação de incidência foi recalculada com aritmética racional exata, sem tolerâncias numéricas.

Foram testadas 12 transformações: seis cisalhamentos, quatro escalas diagonais racionais não nulas e duas translações racionais.

## Resultados

- **Família transportada:** 56 hiperplanos, 126 vértices e 581 incidências preservadas.
- **Família padrão:** 36 hiperplanos, 155 vértices e 768 incidências preservadas.
- Nas 12 transformações, as matrizes de incidência antes e depois coincidiram exatamente.
- CI concluída com PASS.

## Interpretação

A preservação da incidência é consequência estrutural da bijeção afim: (n^Tx=c) se e somente se ((A^{-T}n)^T(Ax+b)=c+(A^{-T}n)^Tb). O teste computacional confirma a implementação e os dados finitos examinados; não constitui prova independente do teorema geral.

A preservação combinatória da incidência não significa preservação de comprimentos, ângulos ou margens métricas. Também não significa que a configuração recortada permaneça a mesma se o arranjo for transformado e o domínio original for mantido fixo.

## Limites

O teste trata de 12 transformações racionais explícitas e da transformação simultânea de pontos, hiperplanos e domínio. Não afirma invariância de um recorte em domínio fixo, nem equivalência topológica global além da correspondência afim explícita.

**Conclusão:** AH.670-C15 homologada computacionalmente. A incidência combinatória é preservada sob as transformações afins invertíveis simultâneas testadas; a distinção em relação às propriedades métricas permanece essencial.
