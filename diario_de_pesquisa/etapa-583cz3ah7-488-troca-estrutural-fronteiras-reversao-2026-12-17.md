# Etapa 583-CZ.3-AH.7.488 — troca estrutural das fronteiras sob reversão

**Data:** 17/12/2026  
**Frente:** Teoria dos Nós  
**Branch:** `main`

## Pergunta

A transposição dos momentos mistos observada em AH.485 pode ser explicada diretamente pela geometria combinatória das componentes, sem depender de enumeração numérica dos momentos?

## Resultado estrutural

Para uma troca válida (T'=T-f+g), remover as arestas retida (e) e removida (f) da árvore original produz três componentes (U,W,B), orientadas por (e:U-B), (f:U-W) e (g:W-B).

Na árvore reversa (T'), remover (e) e (g) preserva as mesmas três componentes. A orientação canônica reversa é (U'=B), (W'=W), (B'=U). Logo:
[
X'=|E(W',B')|=|E(W,U)|=Y,
]
[
Y'=|E(U',W')|=|E(B,W)|=X.
]

Portanto, a transposição (Xleftrightarrow Y) é uma consequência estrutural da reversão de cada troca válida, não uma coincidência dos momentos calculados. Para quaisquer inteiros (p,qge0), a bijeção implica (S_{s^*}(p,q)=S_s(q,p)), desde que as classes reversas sejam definidas pela assinatura AH.479.

## Auditoria computacional

O verificador percorre o censo de trocas válidas, reconstrói a partição reversa e confirma a preservação das três componentes, a orientação reversa e a troca exata das contagens (X,Y).

## Artefatos

- Proposição: `fundamentals/proposition-structural-boundary-swap-under-reversal.md`
- Verificador: `scripts/verify_stage583cz3ah7_488_structural_boundary_swap.py`
- Testes: `scripts/tests/test_stage583cz3ah7_488_structural_boundary_swap.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-488.yml`

## Estado

Pendente de CI, inspeção do artefato e testes unitários.

## Escopo

A proposição diz respeito às fronteiras de trocas válidas de árvores geradoras no grafo auxiliar. Não é invariante de nó ou enlace nem uma afirmação probabilística.


## Homologação

**Homologada** na CI `50121129013`: [execução](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50121129013). Cálculo, resumo, artefato e três testes unitários concluídos com sucesso. O artefato `result.json` foi baixado e inspecionado: 828.696 trocas direcionadas válidas, oito classes, preservação das três componentes e identidade estrutural (X_{reverso}=Y_{original}), (Y_{reverso}=X_{original}) em todos os casos.

A demonstração estrutural implica a transposição dos momentos para todos os expoentes inteiros não negativos, sem restringir-se aos graus finitos previamente calculados. O escopo permanece o grafo auxiliar de árvores geradoras.
