# Etapa 98 — Auditoria visual dos diagramas T_{4_1} e T_b — 14/12/2026

## 1. Fontes visuais primárias

Foram inspecionadas as páginas do PDF oficial de KWZ24 por captura das páginas:
- p. 1512, Tabela 1, diagrama de \(T_{4_1}\);
- p. 1519, Tabela 2, diagrama de \(T_b\).

PDF oficial:
https://www.cambridge.org/core/services/aop-cambridge-core/content/view/7E6B29AF00C22F45123EED9AE7F1EEA8/S0010437X24007152a.pdf/thin-links-and-conway-spheres.pdf

A página 1518 (§7.8) afirma que \(T_b\) é soma de duas cópias de \(T_{4_1}\), uma delas rotacionada por \(\pi/2\). A página 1519 traz o diagrama de \(T_b\) e sua multicurva. A página 1512 traz o diagrama de \(T_{4_1}\), além de seus invariantes.

## 2. O que os diagramas permitem observar

Os diagramas fornecem representações dos tangles como projeções com quatro extremidades. Eles permitem acompanhar a forma geral dos fios e a apresentação diagramática escolhida pelos autores.

Entretanto, as figuras das Tabelas 1 e 2 não marcam:
- os quatro punctures por rótulos persistentes;
- qual puncture é o ponto distinguido \(*\);
- os dois arcos parametrizadores da esfera quatro-puncturada;
- uma identificação explícita entre os quatro pontos de \(T_{4_1}\) antes e depois da rotação;
- a correspondência dos pontos de fronteira dos dois fatores no momento da soma.

A legenda e o texto de §7.8 também não fornecem esses dados. Portanto, a inspeção visual não determina uma matriz de \(\mathrm{PSL}(2,\mathbb Z)\).

## 3. Distinção entre rotação da construção e parametrização

A rotação por \(\pi/2\) mencionada em §7.8 é uma operação na construção do tangle \(T_b\). Já a ação de \(\mathrm{Mod}(S^2_{4,*})\) em §5.3 depende de uma marcação apontada: ponto distinguido e sistema de arcos.

Mesmo que uma projeção sugira uma rotação plana de um diagrama, isso não identifica automaticamente a ação sobre slopes. É necessário saber como a rotação transporta a marcação e como o tangle resultante é reidentificado com o modelo-padrão de \(S^2_{4,*}\).

Também não se deve confundir a rotação de §7.8 com a rotação usada na convenção de colagem da Figura 1. São contextos distintos no artigo.

## 4. Conclusão

A auditoria visual melhora a documentação da forma diagramática dos tangles, mas não fecha a lacuna de marcação de fronteira. Os diagramas publicados, sem uma marcação adicional, não determinam a correspondência pontual necessária para calcular a matriz da rotação.

A reconstrução geométrica só poderá avançar até uma matriz se forem obtidos:
1. um diagrama com os quatro endpoints rotulados de modo consistente;
2. o puncture distinguido e os dois arcos parametrizadores;
3. a identificação desses dados antes e depois da rotação;
4. a convenção de orientação da esfera e a base de slopes.

## 5. Classificação

- **Confirmado:** KWZ24 publica diagramas de \(T_{4_1}\) (Tabela 1, p. 1512) e \(T_b\) (Tabela 2, p. 1519).
- **Confirmado:** §7.8 descreve a soma com rotação de \(\pi/2\).
- **Não determinado pelos diagramas:** a permutação marcada dos quatro punctures, o transporte de \(*\) e a matriz em \(\mathrm{PSL}(2,\mathbb Z)\).
- **Sem alegação de novidade.**
