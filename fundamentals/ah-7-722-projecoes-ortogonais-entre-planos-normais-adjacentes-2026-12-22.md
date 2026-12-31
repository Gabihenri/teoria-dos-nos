# AH.7.722 — projeções ortogonais entre planos normais adjacentes

**Data:** 22/12/2026  
**Branch:** main

## Objetivo

A AH.721 calculou mudanças de coordenadas entre referenciais completos de segmentos adjacentes. Esta etapa testa uma identificação geométrica mais específica: a projeção ortogonal do plano normal de um segmento sobre o plano normal do segmento seguinte.

## Definição

Se (d_i) e (d_{i+1}) são os vetores tangentes orientados, os planos normais são (N_i=d_i^\perp) e (N_{i+1}=d_{i+1}^\perp). A projeção ortogonal é
[
P_{i+1}(v)=v-\frac{v\cdot d_{i+1}}{d_{i+1}\cdot d_{i+1}}d_{i+1}.
]
Usando as bases orientadas ((n_i,m_i)) e ((n_{i+1},m_{i+1})) da AH.720, calculamos a matriz (2\times2) da restrição (P_{i+1}|_{N_i}).

## Resultados exatos

Para a fixture espacial da AH.683, os produtos escalares tangenciais adjacentes são:
[
(d_1\cdot d_2,d_2\cdot d_3,d_3\cdot d_4,d_4\cdot d_5)
=(0,-4,-3,-4).
]

As matrizes da projeção, nas bases normais orientadas, são:
[
M_1=\begin{pmatrix}1/3&0\\1/6&0\end{pmatrix},quad
M_2=\begin{pmatrix}1&1\\0&-1\end{pmatrix},
]
[
M_3=\begin{pmatrix}7/10&1/2\\-1/10&-1/2\end{pmatrix},quad
M_4=\begin{pmatrix}52/45&-36/5\\-4/15&-4/5\end{pmatrix}.
]

Seus determinantes são:
[
(0,-1,-3/10,-128/45).
]

Consequências:
- Na primeira junção, (d_1\cdot d_2=0), e a projeção tem posto 1: não é isomorfismo entre os planos normais.
- Nas outras três junções, a projeção é invertível, mas inverte orientação relativamente às orientações induzidas pelos tangentes.

## Interpretação

A projeção ortogonal é uma escolha natural, mas **não** fornece a trivialização contínua e orientada desejada ao longo de todo o arco. A primeira junção é degenerada, e as outras três transições são invertíveis com orientação negativa.

Este é um diagnóstico exato contra a estratégia específica de colar as seções normais usando projeções ortogonais sucessivas. Não é uma obstrução topológica ao tubo nem à isotopia ambiente: outras identificações entre os planos normais podem existir.

## Implementação

Criados:
- `scripts/audit_normal_plane_orthogonal_projections.py`
- `scripts/tests/test_normal_plane_orthogonal_projections.py`

O auditor calcula as matrizes e determinantes com frações exatas, registra os produtos escalares tangenciais e classifica posto e orientação. Testes verificam os quatro resultados e a rejeição de arco degenerado. Workflow atualizado para push e pull request.

## Limites e próxima rota

A próxima estratégia deve evitar a projeção ortogonal como identificação de fibra. Uma possibilidade é construir rotações/identificações orientadas entre os planos normais, ou escolher um campo de dois vetores transversais que permaneça independente ao longo de cada vértice. A construção deve ser explícita e controlar a geometria tridimensional do tubo.

Não foi construído tubo PL, não foi provada isotopia ambiente R1 e G2 permanece não homologada.

## CI

CI Verify oriented tangle transcription, execução 51214721802, job 158189792882: 224 testes, OK, success.
