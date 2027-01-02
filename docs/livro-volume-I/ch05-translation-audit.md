# Chapter 5 English translation audit — pass 1

**Date:** 2027-01-01  
**Source:** `docs/pesquisa/05-no-trivial-e-enlace-de-hopf.md`  
**Target:** `manuscrito/en/ch05-unknot-hopf-link-draft.md`  
**Status:** faithful working translation created; mathematical, figure, bibliography, and copy-editing review remain open.

## 1. Translation scope

The English draft preserves the six-part structure of the Portuguese source:
1. aim and conventions;
2. the unknot;
3. the positive Hopf link, including linking number, crossing minimality, exterior and fundamental group, multivariable Alexander polynomial, and Jones polynomial;
4. comparison table;
5. lessons about invariants;
6. epistemic status, traceability, and references.

The draft uses English-language knot-theory terms consistently: *unknot*, *link*, *linking number*, *writhe*, *exterior*, *fundamental group*, *Seifert matrix*, and *Kauffman bracket*. Mathematical claims and internal stage references have not been strengthened.

## 2. Mathematical and figure review flags

### 2.1 Orientation and positive crossing convention

The source defines the positive Hopf link as the closure of the positive braid `σ₁²` and then computes linking number (+1). This is internally consistent as an abstract braid-and-orientation convention. The current SVG, however, has no orientation arrows on either component. Its visual appearance alone cannot certify the sign.

### 2.2 Over/under data in the Hopf SVG

In `diagramas/hopf-link.svg`, the white gap paths are followed by black paths on the same coordinates. The later black strokes therefore cover the intended gaps. The figure does not yet display unambiguous over/under information. Do not use it as a production figure or as visual evidence for the positive crossing signs until corrected and independently reviewed.

### 2.3 Alexander polynomial convention

The source states (Delta_H(x,y)=1) up to Laurent units under its declared multivariable convention. The cellular complex and the assertion that (ker d_1=operatorname{im}d_2) need a self-contained derivation or a precise reference, including the coefficient ring and the exact Alexander module whose order is being taken. Do not silently replace this convention with a different normalization used in another source.

### 2.4 Jones normalization

The convention (delta=-A^2-A^{-2}), (V_L(q)=(-A^3)^{-w(D)}langle Dangle), (q=A^{-4}) is retained. The displayed values for the positive Hopf link and the two-component unlink must be checked against a standard reference using exactly this variable and mirror convention. The state-sum implementation covers the encoded braid closure, not arbitrary diagrams.

### 2.5 Exterior and complement

The statement that the Hopf-link exterior is (T^2	imes I) is standard. The English draft clarifies that (S^3setminus H) is the link complement and has the same fundamental group as the exterior. Retain this distinction.

## 3. Bibliography

The source provides complete-looking records for Alexander, Fox, and Kauffman, but the Rolfsen and Adams entries are incomplete. Verify the exact editions, publisher data, and relevant page references actually consulted. No page numbers or DOIs have been invented.

## 4. Release decision

**Not released as a sample.** Before release:
1. repair the Hopf SVG with explicit orientations and effective over/under gaps;
2. independently check the linking-number sign against that SVG;
3. give a self-contained Alexander-module calculation or precise reference;
4. check Jones values under the exact declared normalization;
5. complete Rolfsen and Adams bibliography;
6. obtain independent mathematical review and academic English copy-editing.

CI may validate file presence and formatting, but it cannot certify these mathematical claims or replace external refereeing.


## 5. Gate visual do Capítulo 5 — 02/01/2027

A auditoria dedicada está registrada em [Inventário visual do Volume I, seção 6](visual-inventory.md#6-auditoria-visual-preliminar--capitulo-5). TN-V-010 (unknot/RI) e TN-V-011 (Hopf) estão classificados como **CORRIGIR**: ambos os SVGs redesenham um traço preto sobre a lacuna branca, cobrindo a indicação de subpassagem; o Hopf também não tem setas de orientação. A tabela comparativa TN-T-005 está classificada como **CORRIGIR / AGUARDAR PROVA**, pois ainda não foi convertida para LaTeX nem inspecionada no PDF.

Nenhum desses elementos deve ser incorporado à amostra LaTeX até que a correção seja renderizada e inspecionada no PDF e no site, com classificação e reconferência registradas. A revisão matemática das convenções de Alexander e Jones permanece separada e pendente.


## 6. Reinspeção de tabelas, legendas bilíngues e alt text — build 304 (02/01/2027)

As duas tabelas da amostra LaTeX foram atualizadas em `ch05-table-unknot-hopf-unlink.tex`: legendas PT/EN com `\\bicaption` e descrições com `\\alttext`. O manifesto `figures/alt-text.md` agora contém os IDs `ch05-tab-01-structure` e `ch05-tab-02-polynomials`.

Build 304 (run `53266069306`, artefato `18452063287`) concluiu com sucesso. Inspeção visual dedicada das páginas físicas 39–44 confirmou:
- duas legendas com as linhas Português/English;
- tabela estrutural completa, com três linhas e três colunas legíveis;
- tabela polinomial completa, com Alexander e Jones em colunas separadas;
- nenhuma colisão, corte ou sobreposição observados.

**Estado das tabelas: APROVADAS VISUALMENTE nesta prova.** Não é aprovação matemática das normalizações nem da afirmação `Δ_H(x,y) doteq 1`. A revisão independente das convenções de Alexander/Jones, da orientação/sinal do Hopf e da bibliografia Rolfsen/Adams continua pendente. Os SVGs TN-V-010/TN-V-011 não foram incorporados ao PDF e permanecem em gate separado; não confundir a aprovação das tabelas com a aprovação das figuras.
