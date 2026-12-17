# Diário — reciprocidade e normalização do polinômio de Alexander

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Resultado
Para (V) de dimensão (2g), definimos (D_V(t)=det(V-tV^T)). Retirando (t^{-1}) das (2g) linhas e usando invariância do determinante por transposição:
[
D_V(t^{-1})=t^{-2g}det(tV-V^T)=t^{-2g}D_V(t).
]
Assim, (t^{-g}D_V(t)) é simétrico sob (tleftrightarrow t^{-1}).

A matriz (V-V^T) representa a forma de interseção da superfície de Seifert. Como essa forma é unimodular simplética para superfície conexa com uma componente de bordo, (det(V-V^T)=1), logo (D_V(1)=1).

## Aplicação ao tréfoil
A matriz registrada anteriormente produz (D_V(t)=t^2-t+1); para (g=1), a forma simétrica é (t^{-1}-1+t).

## Fronteira lógica
A reciprocidade e a normalização foram demonstradas sob as hipóteses matriciais/topológicas indicadas. A independência da superfície de Seifert continua condicionada à equivalência-S, cuja prova topológica não foi feita nesta etapa.

## Arquivos
- `fundamentals/alexander-polynomial-reciprocity-normalization.md`
- `diario_de_pesquisa/estudo-reciprocidade-alexander-2026-12-17.md`
