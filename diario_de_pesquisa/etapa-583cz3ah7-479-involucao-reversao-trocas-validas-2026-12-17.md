# Etapa 583-CZ.3-AH.7.479 — involução de reversão das trocas válidas

**Data:** 17/12/2026  
**Frente:** Teoria dos Nós  
**Branch:** `main`

## Observação motivadora

Na estratificação corrigida AH.478, algumas classes de incidência têm histogramas refletidos em pares; classes auto-reversas apresentam histogramas simétricos. A reversão de uma troca válida fornece uma explicação geral.

## Lema

Para uma troca válida (T'=T-f+g), mantendo (e), a operação reversa é (T=T'-g+f). Ela troca a assinatura
[
(a,b,c,u)=(|e\cap f|,|e\cap g|,|f\cap g|,|V(e)\cup V(f)\cup V(g)|)
]
por
[
(b,a,c,u),
]
e troca o sinal da variação:
[
\Delta m(T';e,g,f)=-\Delta m(T;e,f,g).
]
A reversão é uma involução sem pontos fixos, pois (f) e (g) trocam seus papéis de aresta da árvore e aresta fora da árvore.

## Consequências

- Classes ((a,b,c,u)) e ((b,a,c,u)) têm a mesma cardinalidade e histogramas refletidos.
- Quando (a=b), a classe é auto-reversa, seu histograma é simétrico e sua soma assinada é zero.
- O número de trocas direcionadas válidas é par; cada troca tem uma reversa distinta.

## Auditoria

O verificador reutiliza a estratificação corrigida AH.478 e compara todas as classes com suas imagens reversas.

- Lema: `fundamentals/lemma-involucao-reversao-troca-arvore.md`
- Verificador: `scripts/verify_stage583cz3ah7_479_reversal_involution_audit.py`
- Testes: `scripts/tests/test_stage583cz3ah7_479_reversal_involution_audit.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-479.yml`

## Estado

Pendente de cálculo, artefato, testes e CI verde.
