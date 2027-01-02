# Auditoria visual e bibliográfica — amostra EN, build 371

**Artefato independente:** `volume-I-english-sample`, run 371, artifact `18483608269`.
**PDF:** 31 páginas físicas; `pdfinfo`: `Tagged: yes`.
**Escopo:** capítulos 1–4 e capítulo avançado 38.

## Referências e citações

- `fig:chapter-map` e `fig:generic-crossing`: ambos os ambientes `figure` e os respectivos `\label` existem no capítulo 4. O PDF renderiza as figuras 4.1 e 4.2 com legendas PT/EN; extração textual confirma os títulos.
- `Reidemeister1932`, `Queffelec2025`, `Kawauchi1996`: as três entradas existem em `references.bib`, são citadas no capítulo 4 e aparecem no `.bbl` final da amostra. O PDF mostra as citações como [2, 3] e [1–3] conforme o contexto. Não foram criadas fontes novas.
- O log final da compilação independente `sample-en.log` não contém ocorrências de `undefined` ou `Overfull`; o `.bbl` contém exatamente as três entradas citadas. As mensagens de referências/citações indefinidas observadas no log agregado do job `build` pertencem à compilação intermediária/duplicada, não ao artefato independente final.

## Auditoria visual dedicada

| Elemento | Página física | Resultado | Observação |
|---|---:|---|---|
| Capítulo 4 — título e caixa Concept | 16 | APROVADO | Hierarquia e caixa legíveis, sem corte. |
| Figura 4.1 — chapter map | 17 | APROVADO | Diagrama legível, legenda PT/EN íntegra. |
| Figura 4.2 — generic crossing | 18 | APROVADO | Sobrepassante contínuo e lacuna do subpassante visíveis; legenda PT/EN íntegra. |
| TN-V-006 — Reidemeister I | 18 | APROVADO | Figura, sinal +1 e legenda bilíngue presentes; escala pequena, mas legível. |
| TN-V-009 — Reidemeister I espelhado | 19 | APROVADO | Sinal −1 e oposição ao TN-V-006 explicitados. |
| Lema 4.1 | 19 | APROVADO | Caixa sem clipping ou sobreposição. |
| TN-V-007 — Reidemeister II | 20 | APROVADO | Dois cruzamentos e legenda bilíngue. |
| Lema 4.3 | 20 | APROVADO | Caixa legível. |
| TN-V-008 — Reidemeister III | 21 | APROVADO | Três cruzamentos e legenda bilíngue. |
| Lema 4.5 / proposição 4.7 | 21–22 | APROVADO | Caixas e texto sem cortes observados. |
| Capítulo avançado 38 | 29–31 | APROVADO | Texto e equações legíveis; nenhuma quebra visual crítica observada. |
| Bibliografia | 31 | APROVADO | Três referências da amostra renderizadas e legíveis. |

## Overfulls e outros avisos

- O artefato independente `sample-en.log` não contém avisos `Overfull\hbox`; o overfull de 59.15721 pt visto no log do mestre ocorre no capítulo 32, linhas 109–116, em uma linha de caminho `docs/pesquisa/32-torcao-whitehead-autoequivalencias-`. Não pertence ao conteúdo da amostra EN (que inclui capítulos 1–4 e 38). Corrigir no capítulo 32 do mestre com `\path{...}` é uma tarefa separada.
- O log agregado do job mestre contém avisos de Babel, `fancyhdr`, substituição de fonte RSFS e destinos de página duplicados. Eles não invalidam o PDF da amostra, mas requerem tratamento editorial no mestre.
- A advertência tagpdf sobre `mcid` e rerun apareceu em compilação intermediária; o PDF final da amostra informa `Tagged: yes` e o gate estrutural verificou `/StructTreeRoot` e `/Alt`.

## PDF/UA

- CI verificou no PDF da amostra: `Tagged: yes`, `/StructTreeRoot` presente e `/Alt` presente.
- veraPDF não está instalado nem integrado ao workflow atual; portanto, não foi executada validação normativa veraPDF e não se declara conformidade PDF/UA integral.
- A inspeção estrutural básica não substitui validação de todos os requisitos de acessibilidade, ordem de leitura, idioma, tabelas e semântica.

**Conclusão:** a amostra EN build371 está aprovada na auditoria visual dedicada e não apresenta referências/citações indefinidas nem overfulls no log final independente. Não é uma aprovação editorial/científica final nem certificação PDF/UA integral.
