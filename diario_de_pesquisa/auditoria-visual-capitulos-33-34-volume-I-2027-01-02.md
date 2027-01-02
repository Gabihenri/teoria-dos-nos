# Auditoria visual — Capítulos 33–34 do Volume I

Data: 02/01/2027  
Artefato: `volume-I-latex-proof`, ID `18446968858`  
Workflow: `53251999188`, conclusão success  
Commit do PDF: `5df22420a39706e3e429c81b75dd44c618e2e5b8`  
PDF: `latex/volume-I/main.pdf`, 165 páginas.

## Páginas examinadas

As páginas físicas do PDF correspondentes aos capítulos são 153–162:
- Capítulo 33: páginas físicas 153–156; paginação impressa 139–142.
- Capítulo 34: páginas físicas 157–162; paginação impressa 143–148.

## Resultado visual

- Hierarquia de títulos e numeração dos capítulos/seções consistente.
- Equações do modelo espacial, cruzamentos racionais, sequências de eventos e tabelas textuais estão legíveis.
- Quebras de página preservam continuidade de parágrafos e títulos; não foram observadas fórmulas cortadas, colisões ou sobreposição de texto.
- As páginas finais do Capítulo 34 apresentam espaço em branco, mas não há conteúdo truncado; é uma consequência do fim do capítulo.
- **Problema tipográfico confirmado:** nas páginas físicas 153 e 157, o caminho longo da fonte Markdown ultrapassa a margem direita e fica visualmente cortado. O PDF foi gerado antes das alterações de `\path` para `\url` já submetidas nas fontes. A correção precisa de rebuild e reinspeção.
- O restante das páginas examinadas não apresenta defeitos de composição que impeçam a leitura.

## Log e acessibilidade

- `pdfinfo`: 165 páginas; `Tagged: no`.
- Fontes incorporadas no PDF.
- Overfulls do log incluem: 0.31857 pt em conteúdo antigo do Capítulo 18; 298.28241 pt no caminho de referência AH.886 do Capítulo 30; 195.4948 pt e 111.42386 pt em caminhos longos dos capítulos anteriores; 187.4894 pt e 172.70894 pt em referências longas adicionais; 165.47453 pt em outro caminho de fonte. Parte desses caminhos já foi convertida de `\path` para `\url` em commits posteriores ao PDF auditado, sem confirmação de rebuild.
- PDF/UA e estrutura semântica permanecem pendentes.

## Classificação

**APROVADO COM CORREÇÕES TIPOGRÁFICAS PENDENTES DE REBUILD.** O conteúdo das páginas dos capítulos 33–34 está legível e sem cortes matemáticos, mas as duas referências longas visivelmente ultrapassam a margem. A aprovação visual não é aprovação matemática, bibliográfica, de figuras ou de acessibilidade.

## Ressalvas científicas

AH.854 permanece não homologada. AH.886 é homologada somente no escopo restrito do censo de cruzamentos projetados nas células abertas, não substitui AH.854 nem certifica sozinha a coerência over/under em todos os instantes críticos. A identificação topológica da colagem original C15 e sua torção em (Wh(C_{15})) permanecem em aberto.
