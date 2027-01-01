# Etapa editorial 014 — modelo espacial explícito de Reidemeister III

**Data:** 2027-01-01  
**Frente:** fundamentos topológicos / Livro Volume I.  
**Resultado:** lema local demonstrado por isotopia ambiente explícita; CI do verificador aprovada (run 53179215034).

## Construção

Três fios:
\[
A(x)=(x,0,1),\quad B(x)=(x,x,0),\quad C_t(x)=(x,-x+t,-1).
\]
Definiu-se \(f(z)=z(z-1)/2\) e
\[
F_t(x,y,z)=(x,y+t f(z),z).
\]
Como \(f(1)=f(0)=0\) e \(f(-1)=1\), F_t fixa A e B e envia C_0 para C_t. A inversa é \(F_t^{-1}(x,y,z)=(x,y-tf(z),z)\). Portanto F_t é uma isotopia ambiente explícita em R³.

## Evento na projeção

As interseções projetadas têm abscissas x_AB=0, x_AC=t e x_BC=t/2. A ordem é AC<BC<AB para t<0 e AB<BC<AC para t>0. Em t=0 ocorre um ponto triplo somente na projeção. Os três pontos espaciais têm alturas 1,0,−1 e são distintos.

## Limites registrados

- A prova vale para o modelo de três fios não compactos em R³.
- A versão com suporte compacto e fronteira fixa de um disco local requer controle adicional dos colares.
- A identificação exata entre esse modelo normal-form e os caminhos poligonais de TN-V-008 ainda não foi construída.
- Não se transfere a conclusão para Reidemeister I/II, para a colagem C15 ou para Wh(C15).

## Implementação

- Verificador: `verificadores/reidemeister_III_spatial_isotopy.py`.
- Workflow: `.github/workflows/reidemeister-iii-spatial-isotopy.yml`; execução **53179215034** concluída com sucesso.
- Capítulo: `docs/pesquisa/33-modelo-espacial-explicito-reidemeister-III.md`.

O verificador usa Fractions para evitar tolerâncias numéricas na ordem dos cruzamentos e nas alturas. O texto contém a demonstração explícita da isotopia e de sua inversa.
