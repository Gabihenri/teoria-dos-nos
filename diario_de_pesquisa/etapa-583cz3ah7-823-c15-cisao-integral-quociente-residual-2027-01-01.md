# AH.7.823-C15 — seção integral do quociente residual do núcleo

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada; runs 53151906362 e 53151901377, jobs verify concluídos com sucesso.

## Objetivo

A AH.761 identificou C0/Gamma(2) como C2³ quando
dim(W)=1, e trivial quando dim(W)=2. Esta etapa constrói
uma seção integral explícita da redução
C0→C0/Gamma(2), sem confundir esse resultado com a
cisão da extensão total de automorfismos.

## Construção em dim(W)=1

Escolha w≠0 gerador de W. Tome P∈GL(2,Z) cuja primeira
coluna módulo 2 seja w e defina
R=P [[1,1],[0,-1]] P⁻¹.
Então R²=I, det(R)=-1, Rw=w mod 2 e R mod 2 é a
involução não trivial no estabilizador de w.

Para os modelos/níveis testados, o verificador encontrou
P=((-1,-2),(0,-1)) e R=((1,-3),(0,-1)), com
R²=I e redução mod 2 igual a [[1,1],[0,1]].
As matrizes F∈M₂(F₂) com Fw=0 formam Ann(W), de ordem
quatro. Os oito pares (F,U), U∈{I,R}, formam um grupo
abeliano elementar C₂³ e projetam bijetivamente no
resíduo C0/Gamma(2).

## Caso dim(W)=2

Para M2/M3, k=1, C0=Gamma(2), de modo que o quociente
residual é trivial e a seção é a identidade.

## CI

Runs 53151906362 e 53151901377 aprovados. O verificador
cobriu M1, k=1,…,8; M2/M3, k=1 e k=2,…,8.

## Limites

A construção prova a cisão de C0→C0/Gamma(2), não a
cisão de 1→K→Aut(N_v)→G→1. Ainda falta compatibilizar
a ação de G sobre o núcleo integral, incluindo Gamma(2),
e os levantamentos integrais dos geradores de G.
Não identifica os modelos com a colagem original C15
nem determina Wh(C15).
