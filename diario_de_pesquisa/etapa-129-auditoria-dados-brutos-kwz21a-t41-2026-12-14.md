# Etapa 129 — Auditoria dos dados brutos KWZ21a para T₄₁ — 14/12/2026

## 1. Objetivo

Verificar diretamente a página pública do atlas kht++ citada por KWZ24 como fonte dos dados brutos e das orientações usadas nos cálculos de \(\widetilde{\mathrm{Kh}}(T_{4_1})\). A pergunta é se essa fonte permite recuperar a palavra de Morse, as orientações usadas na normalização absoluta de \(\delta\), a direção da strong inversion e o extremo distinguido \(*\) da esfera \(S^2_{4,*}\).

## 2. A referência primária identifica explicitamente a função do atlas

KWZ24, Table 1, afirma que os cálculos de \(\widetilde{\mathrm{Kh}}\) foram feitos com kht++ e remete a KWZ21a para os dados brutos e as orientações dos tangles usadas para fixar a graduação absoluta \(\delta\). A bibliografia de KWZ24 identifica KWZ21a como “Database of Khovanov tangle invariants that are used in this paper and that were computed with kht++”, com link direto para o atlas.

Fontes:
- KWZ24, Table 1, linhas 1065–1071: https://www.cambridge.org/core/journals/compositio-mathematica/article/thin-links-and-conway-spheres/7E6B29AF00C22F45123EED9AE7F1EEA8
- Atlas: https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres.html

## 3. Conteúdo efetivamente exposto na página T₄₁

A página individual do atlas, intitulada T_4_1, expõe em “Input data and context”:

\[
\texttt{r1.y0.y2.l4.y3.y3.y2.y2.y2.u1.y1.y1.u0}
\]

e, na linha seguinte, o vetor de orientação superior:

\[
(1,0).
\]

A página identifica o diagrama associado por uma imagem SVG e lista saídas de Bar–Natan e Khovanov. Para cxKhr-c0, o cabeçalho registra:
- arquivo: examples/ThinLinksAndConwaySpheres/T_4_1/cxKhr-c0;
- versão: kht++ v0.1-18-g2cfd40e;
- data de geração: 1 de maio de 2021, 09:28:53 GMT.

A saída cxKhr-c0 apresenta três componentes, incluindo uma componente racional \(r(4)\) e duas componentes especiais \(s_4(\infty)\), com as graduações mostradas na página. Esses resultados são dados de saída do cálculo, não marcações de fronteira.

Fonte direta: https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres/T_4_1.html

## 4. O que as orientações efetivamente registram

A entrada do atlas registra o vetor superior \((1,0)\). Pela convenção de docs/Input.md e pela propagação do construtor Tangle, auditadas nas Etapas 110 e 116:
- \(1\) significa seta para cima;
- \(0\) significa seta para baixo;
- a palavra de Morse propaga as orientações pelas fatias;
- o vetor inferior calculado para \(T_{4_1}\) é \((0,1)\).

A propagação reproduzida na Etapa 116 é:
\[
(1,0)\xrightarrow{r1}(1,1,0,0)
\xrightarrow{l4}(1,1,0,0,0,1)
\xrightarrow{u1}(1,0,0,1)
\xrightarrow{u0}(0,1),
\]
com as permutações adjacentes causadas pelos cruzamentos intermediários.

Portanto:
\[
\operatorname{top}(T_{4_1})=(1,0),\qquad
\operatorname{bot}(T_{4_1})=(0,1).
\]

Mas essas setas pertencem aos fios no retângulo de Morse. Não são uma marcação de um dos quatro punctures como especial, nem identificam qual half-axis de Sakuma foi escolhido.

## 5. Comparação com a estrutura de dados do programa

A Etapa 119 auditou o código kht++ no commit a8be0afe9d8e80396449eeb891930b62f47a0cf8, especialmente:
- docs/Input.md;
- sources/headers/Tangles.h;
- sources/modules/Tangles.cpp;
- sources/headers/Complex.h;
- sources/modules/Complex.cpp.

A classe Tangle recebe a palavra de fatias e o vetor de orientação superior, propaga as orientações e pode registrar simetria por meio do prefixo s. Não há campo para a direção de Sakuma, o half-axis selecionado, um extremo distinguido entre os quatro extremos ou o puncture especial * na parametrização \(S^2_{4,*}\).

A entrada publicada de \(T_{4_1}\) também não usa o prefixo s. Ela codifica diretamente o tangle de Morse com suas orientações, não a strong inversion marcada.

A interface da página apresenta os controles “show all invariants” e “show all metadata”. A versão textual consultável expõe a palavra, o vetor superior, os arquivos e as versões de saída; não fornece uma marcação textual de *. Não afirmamos ter inspecionado metadados dinâmicos não expostos no conteúdo textual. A conclusão sobre a ausência do campo na representação de entrada, porém, decorre da auditoria do código e da assinatura do construtor, não apenas da aparência da página.

## 6. Consequência para a identificação geométrica

Com as Etapas 126–128:
1. Uma direção de Sakuma, para uma strong inversion fixa, seleciona um dos dois arcos fixos no exterior e o orienta.
2. O extremo inicial do arco quociente fornece um apontamento geométrico natural.
3. Para identificar esse extremo com o puncture especial do modelo KWZ, ainda é necessário um homeomorfismo marcado da fronteira.
4. A palavra de Morse e as orientações superior/inferior de kht++ não registram a direção nem o extremo especial.
5. Os gradings e as multicurvas calculadas não fornecem, sem um argumento adicional de naturalidade/invariância, uma etiqueta intrínseca que recupere o extremo omitido.

A nota de KWZ24 sobre o atlas deve ser lida com precisão: os dados e as orientações ali citados servem para fixar a graduação absoluta \(\delta\). Ela não afirma que o atlas codifique o apontamento de \(S^2_{4,*}\) ou a direção da inversão forte.

## 7. Resultado e classificação

- **Fato publicado e verificado:** KWZ24 remete ao atlas KWZ21a para os dados brutos e orientações usados na normalização absoluta de \(\delta\).
- **Dado primário recuperado:** palavra de Morse de \(T_{4_1}\): r1.y0.y2.l4.y3.y3.y2.y2.y2.u1.y1.y1.u0.
- **Dado primário recuperado:** orientação superior \((1,0)\).
- **Reprodução a partir do código:** orientação inferior \((0,1)\).
- **Dado de execução recuperado:** cxKhr-c0, kht++ v0.1-18-g2cfd40e, 1 maio 2021, 09:28:53 GMT.
- **Verificado no esquema de dados:** não há campo para direção de Sakuma ou extremo distinguido.
- **Não determinado:** qual dos quatro extremos do diagrama \(T_{4_1}\) é o puncture especial da parametrização KWZ.
- **Não determinado:** qual direção de Sakuma está associada à entrada de Morse publicada.
- **Sem alegação de originalidade ou prioridade.**

## 8. Próximo passo

A próxima etapa deve testar uma via de recuperação indireta: verificar se as duas strong inversions, suas orientações e os invariantes absolutos publicados impõem uma identificação canônica do extremo especial, ou se existe uma simetria do tangle que torna essa escolha não recuperável a partir dos invariantes apresentados. O teste deve distinguir invariância do objeto apontado de coincidência numérica dos gradings.

## 9. Referências

- A. Kotelskiy, L. Watson e C. Zibrowius, “Thin Links and Conway Spheres”, Compositio Mathematica 160 (2024), 1467–1524, Table 1, Table 2, §5.1, §§7.6–7.8. DOI: 10.1112/S0010437X24007152. https://doi.org/10.1112/S0010437X24007152
- KWZ21a, “Database of Khovanov tangle invariants that are used in this paper and that were computed with kht++” (2021). https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres.html
- Página do exemplo T_4_1: https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres/T_4_1.html
- Repositório kht++ auditado, commit a8be0afe9d8e80396449eeb891930b62f47a0cf8: https://github.com/cbz20/khtpp/tree/a8be0afe9d8e80396449eeb891930b62f47a0cf8
- Diário de pesquisa, Etapas 108, 110, 116, 119 e 126–128.
