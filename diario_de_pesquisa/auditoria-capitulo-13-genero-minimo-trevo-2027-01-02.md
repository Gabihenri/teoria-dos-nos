# Auditoria do Capítulo 13 — gênero mínimo do trevo via Alexander

**Data:** 02/01/2027  
**Fonte:** `docs/pesquisa/13-genero-minimo-trevo-alexander.md`  
**Classificação:** CORRIGIR/VERIFICAR BIBLIOGRAFIA antes da liberação editorial.

## Verificação algébrica

A matriz proposta
[
V=\begin{pmatrix}1&0\\-1&1\end{pmatrix}
]
satisfaz (V-V^T=\begin{pmatrix}0&1\\-1&0\end{pmatrix}), forma simplética unimodular esperada para uma base de uma superfície orientável de gênero um. Com a convenção (\Delta_K(t)\doteq\det(V-tV^T)),
[
V-tV^T=\begin{pmatrix}1-t&t\\-1&1-t\end{pmatrix},
qquad \det(V-tV^T)=1-t+t^2.
]
A forma simétrica é (t^{-1}-1+t), até unidade. O span é 2.

## Cotas de gênero

A construção do Capítulo 12 fornece uma superfície de Seifert de gênero 1, logo (g_3(3_1)\leq1). Aplicando o teorema clássico (\operatorname{span}\Delta_K\leq2g_3(K)), obtemos (2\leq2g_3(3_1)), logo (g_3(3_1)\geq1). Portanto (g_3(3_1)=1), condicionado à validade da matriz de Seifert para a superfície/diagrama orientado adotado.

## Verificador

`simulacoes/certificado_genero_trevo.py` calcula exatamente o determinante esparso e verifica o span e a aritmética das cotas. O script codifica a matriz e a forma de Alexander esperadas; não deriva a matriz a partir de um diagrama nem prova o teorema geral. A justificação topológica da matriz e a desigualdade geral permanecem argumentos matemáticos apoiados em referências.

## Ressalvas editoriais

- A fonte deve explicitar a realização/derivação da matriz de Seifert a partir da superfície do trevo, ou citar uma referência precisa para a matriz/convenção.
- A referência do teorema do span deve apontar para enunciado localizável (capítulo/seção/página), não apenas uma lista genérica de livros.
- A forma (t-1+t^{-1}) e sua unidade (\pm t^k) devem manter a convenção declarada.
- O script não certifica minimalidade sozinho; a conclusão depende do teorema clássico.

## Decisão

O argumento de cotas é matematicamente correto sob as hipóteses declaradas. Conversão LaTeX pode prosseguir como rascunho de trabalho, sem liberação editorial até completar a justificação bibliográfica e verificar a compilação/inspeção visual. Não há alegação de originalidade ou prioridade.
