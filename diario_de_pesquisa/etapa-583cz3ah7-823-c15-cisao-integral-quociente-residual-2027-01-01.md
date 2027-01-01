# AH.7.823-C15 — seção integral do quociente residual do núcleo

**Data:** 2027-01-01  
**Estado:** verificador e workflow criados; CI pendente.

## Objetivo

A AH.761 identificou C0/Gamma(2) como C2³ quando
dim(W)=1, e trivial quando dim(W)=2. A presente etapa
constrói uma seção integral explícita da redução
C0→C0/Gamma(2), sem confundir esse resultado com a
cisão da extensão total de automorfismos.

## Construção em dim(W)=1

Escolha w≠0 gerador de W. Tome P∈GL(2,Z) cuja primeira
coluna módulo 2 seja w e defina
R=P [[1,1],[0,-1]] P⁻¹.
Então R²=I, det(R)=-1, Rw=w mod 2 e R mod 2 é a
involução não trivial no estabilizador de w.

As matrizes F∈M₂(F₂) com Fw=0 formam Ann(W), de ordem
quatro. Os oito pares (F,U), U∈{I,R}, formam um grupo
abeliano elementar C2³ e projetam bijetivamente no
resíduo C0/Gamma(2). A verificação inclui os modelos
e níveis com dim(W)=1.

## Caso dim(W)=2

Aqui C0=Gamma(2), de modo que o quociente residual é
trivial e a seção é a identidade.

## Limites

A construção prova a cisão de C0→C0/Gamma(2), não a
cisão de 1→K→Aut(N_v)→G→1. Ainda falta compatibilizar
a ação de G sobre o núcleo integral, incluindo Gamma(2),
e os levantamentos integrais dos geradores de G.
Não identifica os modelos com a colagem original C15
nem determina Wh(C15).
