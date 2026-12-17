# Diário — invariância algébrica da matriz de Seifert

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Questão
A fórmula (det(V-tV^T)) depende da base ou da superfície de Seifert?

## Resultado algébrico
Para mudança integral de base (V'=P^TVP), com (Pin GL_n(mathbb Z)), obteve-se
[
V'-tV'^T=P^T(V-tV^T)P
]
e (D_{V'}=D_V).

Para a ampliação em bloco
[
V'=egin{pmatrix}V&a&0\b^T&c&1\0^T&0&0end{pmatrix},
]
a expansão do determinante pela última linha fornece
[
D_{V'}(t)=tD_V(t).
]
Como (t) é unidade no anel de Laurent, a classe do polinômio é preservada. Reduções inversas também preservam a classe.

## Distinção essencial
A conta prova invariância algébrica sob operações elementares. A afirmação topológica de que matrizes de Seifert do mesmo nó são equivalentes-S é um teorema separado. Não foi apresentada como demonstrada por esta conta.

## Checagem adicional
Em (t=1), (V-V^T) é a matriz da forma de interseção da superfície de Seifert; para a superfície conexa orientável com uma componente de bordo, essa forma é unimodular simplética. Isso é compatível com (Delta_K(1)=1).

## Arquivos
- `fundamentals/alexander-seifert-matrix-invariance.md`

## Próxima etapa
Estudar a prova topológica da equivalência-S via modificações de superfícies de Seifert; depois auditar a simetria e a normalização com referências bibliográficas precisas. Só então consolidar verificador simbólico.
