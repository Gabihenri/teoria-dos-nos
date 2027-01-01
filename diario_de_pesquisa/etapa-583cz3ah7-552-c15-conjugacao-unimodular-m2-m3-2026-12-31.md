# AH.7.552-C15 — conjugação unimodular explícita entre M2 e M3

**Data:** 31/12/2026

## Objetivo

Decidir a equivalência integral dos pares distinguidos (H,a) para M2 e M3, que permaneceu inconclusiva após a redução módulo 2 em AH.551.

## Testemunha explícita

Foi encontrada a matriz

P = [[1,0,0,1],[-3,1,-2,0],[-3,0,-1,-2],[0,0,0,1]].

Seu determinante é -1, portanto P pertence a GL(4,Z). A verificação exata confirma

P H_M2 = H_M3 P,    P a_M2 = a_M3.

Logo, os pares integrais distinguidos (H_M2,a_M2) e (H_M3,a_M3) são conjugados por uma transformação unimodular. A inversa de P transporta o par M3 de volta a M2.

## Verificador

Arquivo: verificadores/ah7552_c15_explicit_m2_m3_unimodular_conjugacy.py. O programa usa SymPy para verificar determinant, as duas identidades e a conjugação inversa com aritmética exata.

## Correção metodológica em AH.550

A auditoria identificou que a busca inicial de testemunhas em AH.550 usava apenas a base do núcleo homogêneo do sistema afim, omitindo uma solução particular de P a1=a2. O verificador AH.550 foi corrigido para enumerar a família afim completa. As conclusões negativas daquela busca limitada não devem ser usadas; AH.551 fornece a obstrução independente para M1, e AH.552 fornece a testemunha explícita para M2–M3.

## Conclusões e limites

- **Demonstrado:** M2 e M3 são equivalentes como pares integrais (H,a).
- **Demonstrado por obstrução modular, sujeito à validação automatizada:** M1 não é equivalente a M2 nem a M3 como par integral distinguido.
- **Não demonstrado:** equivalência dos dados completos (c,b,q), classificação das extensões centrais, ou determinação da classe de Whitehead.

A equivalência dos pares (H,a) não implica automaticamente equivalência das extensões centrais completas. É necessário transportar e comparar os parâmetros centrais e suas mudanças de seção.

## Próximo passo

AH.553 deve transportar explicitamente os parâmetros (c,b,q) pela matriz P e verificar quais tuplas admissíveis de M2 correspondem às de M3, respeitando as convenções de comutadores e a normalização da seção.
