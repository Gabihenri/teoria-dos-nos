# AH.7.808-C15 — conjugação de C0 sobre seções D8

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada; run 53143369645, job verify, etapa Verify bounded C0 conjugation on D8 sections.

## Configuração

Nos casos excepcionais M2/M3, k=1, tem-se C0=Γ(2), com
F=0. Enumeramos as 20 matrizes U∈GL(2,Z) com entradas
em [-2,2] e U≡I (mod 2). Para cada modelo, a busca de
AH.796 fornece 1024 pares de levantamentos (r,s) que
satisfazem as relações de D8.

## Resultado

Para cada uma das 20 matrizes U e cada uma das 1024 seções
enumeradas, construímos o automorfismo c_U∈C0 e calculamos
c_U r c_U⁻¹ e c_U s c_U⁻¹. Em todos os casos, os pares
conjugados satisfazem exatamente:
\[
r'^4=1,\quad s'^2=1,\quad s'r's'=r'^{-1}.
\]
Assim, todos os conjugados testados continuam sendo
levantamentos válidos de D8.

CI 53143369645: sucesso para M2 e M3; 20 matrizes por
modelo, 1024 seções por modelo.

## Correção metodológica

A primeira versão da CI tentou exigir que os conjugados
permanecessem dentro da coleção de levantamentos delimitada
por |U_{ij}|≤2. Isso falhou para U=[[-1,-2],[0,-1]]:
a conjugação pode levar uma seção para fora da caixa finita
de busca, embora as relações de D8 permaneçam verdadeiras.
A verificação corrigida testa as relações algébricas, não
o fechamento artificial da caixa de busca.

## Limites

A amostra de C0 é finita (20 matrizes), não todo Γ(2).
A etapa não classifica órbitas sob C0, não prova finitude
ou completude da classificação de seções e não decide
a cisão integral da extensão. Escopo: normalizadores
auxiliares M2/M3, k=1; Wh(C15) permanece em aberto.
