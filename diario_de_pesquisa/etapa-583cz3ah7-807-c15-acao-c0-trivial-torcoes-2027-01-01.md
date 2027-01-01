# AH.7.807-C15 — ação de C0 sobre os twists centrais

**Data:** 2027-01-01  
**Estado:** verificador e workflow criados; CI pendente.

## Pergunta

O fator integral C0 do núcleo K=H×C0, identificado em AH.754,
pode introduzir transformações lineares adicionais no módulo
de twists centrais H=Hom(V,T)≅F₂⁶?

## Resultado estrutural esperado

Por definição, C0 atua trivialmente em V e em T. A ação
induzida sobre H é
\[
(c\cdot\phi)(v)=c_T\phi(c_V^{-1}v)=\phi(v).
\]
Logo, C0 fixa cada um dos 64 twists. O verificador reconstrói
as classes residuais C0 mod 2 para cada modelo e k=1,…,8,
confere seus tamanhos (8 quando dim W=1; 1 quando dim W=2)
e verifica a identidade da ação em todo H.

## Limites

Isso determina a ação de C0 sobre H, não a conjugação de C0
sobre levantamentos escolhidos de elementos de G nem sobre
seções completas. A estrutura de K como produto direto não
decide a cisão de 1→K→Aut(N)→G→1. O escopo segue sendo
os normalizadores canônicos dos modelos codificados.
