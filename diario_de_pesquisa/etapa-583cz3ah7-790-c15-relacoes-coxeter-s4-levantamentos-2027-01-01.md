# AH.7.790-C15 — relações de Coxeter para levantamentos de S4

**Data:** 2027-01-01  
**Estado:** verificador e CI criados; resultado aguardando execução.

## Objetivo

A AH.789 estudou dois transpositores adjacentes, mas isso não basta
para construir uma seção do quociente S4. Nesta etapa, tomamos os
geradores de Coxeter
s1=(12), s2=(23), s3=(34), com apresentação
\[
S_4=\langle s_1,s_2,s_3\mid
s_i^2=1,\ (s_1s_2)^3=(s_2s_3)^3=1,\ s_1s_3=s_3s_1\rangle.
\]

## Procedimento

Para cada modelo representativo M1,k=1; M1,k=2; M2,k=2; M3,k=2:
1. codificamos s1,s2,s3 como isometrias da forma de comutadores;
2. enumeramos os mapas centrais integrais compatíveis;
3. enumeramos os 64 twists de H=Hom(V,T) para cada mapa;
4. selecionamos os levantamentos que satisfazem individualmente s_i²=1;
5. testamos as duas relações de comprimento três e a comutação distante;
6. contamos triplas simultâneas que satisfazem toda a apresentação de Coxeter.

O teste verifica relações como igualdade de automorfismos nos sete
geradores da apresentação integral codificada. Ele é mais forte que
testar apenas a palavra (ba)^3 de AH.789.

## Limites

Mesmo que existam triplas para os casos testados, isso não prova
cisão para todos os k, todos os modelos, nem para o grupo original C15.
Se não houver triplas, o resultado elimina apenas as escolhas e casos
enumerados, salvo uma prova de exaustividade dos conjuntos de
levantamentos. A classe de Whitehead de C15 permanece independente
e em aberto.

