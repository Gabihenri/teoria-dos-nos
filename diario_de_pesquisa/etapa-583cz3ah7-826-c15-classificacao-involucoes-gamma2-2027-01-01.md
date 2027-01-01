# AH.7.826-C15 — classificação das involuções integrais de Γ(2)

**Data:** 2027-01-01  
**Estado:** verificador e workflow criados; CI pendente.

## Enunciado

Classificar as matrizes X∈GL(2,Z) que satisfazem
X²=I e X≡I (mod 2), pois elas parametrizam o bloco livre
da relação D8 por X=U_s U_r.

## Prova

Se X≠±I, seus autoespaços racionais para +1 e −1 são
retas distintas. Escolha vetores primitivos p,q∈Z² nesses
autoespaços e ponha P=(p q), d=det(P)≠0. Então
X=P diag(1,−1) P⁻¹ e
\[
X-I=-2q\ell,\qquad
\ell(v)=\frac{\det(p,v)}{d}.
\]
Como X≡I (mod 2), a matriz qℓ tem entradas inteiras.
Como q é primitivo, os coeficientes de ℓ são inteiros.
Como p é primitivo, gcd(p₁,p₂)=1; logo d divide ambos
p₁ e p₂ e necessariamente |d|=1. Assim P∈GL(2,Z).

Reciprocamente, para qualquer P∈GL(2,Z),
X=P diag(1,−1)P⁻¹ é uma involução integral e
X≡I (mod 2).

## Classes de conjugação

Duas reflexões X(P₁),X(P₂) são conjugadas por Γ(2)
se e somente se P₂P₁⁻¹≡I (mod 2), isto é,
P₁≡P₂ (mod 2), pois o centralizador de
diag(1,−1) em GL(2,Z) é formado pelas matrizes diagonais
com entradas ±1, todas congruentes à identidade módulo 2.
Portanto as classes de conjugação Γ(2) das reflexões
não centrais são parametrizadas por GL(2,F₂), de ordem 6.

Além delas existem as duas involuções centrais I e −I,
cada uma formando sua própria classe. Assim, Γ(2) contém
exatamente oito classes de conjugação de involuções:
seis reflexões e duas centrais.

## Verificação computacional

O verificador constrói seis representantes, comprova que
suas reduções são os seis elementos de GL(2,F₂), e examina
todas as involuções não centrais em uma caixa de entradas
[-20,20], recuperando uma base própria unimodular.

## Limites

A classificação reduz a família de blocos livres U_sU_r
a seis classes não centrais sob conjugação simultânea Γ(2),
mais I e −I. Ainda é necessário estudar como as condições
dos twists centrais se transformam entre essas classes e
se cada classe admite uma seção D8 completa. Não classifica
todas as seções de Aut(N_v), nem identifica os modelos
auxiliares com a colagem topológica original C15, nem
determina Wh(C15).
