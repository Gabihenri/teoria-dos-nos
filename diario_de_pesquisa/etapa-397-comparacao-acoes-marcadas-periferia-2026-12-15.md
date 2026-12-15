# Etapa 397 — Comparação marcada das ações e do sistema periférico — 15/12/2026

## Objetivo

Comparar a ação cíclica \(\sigma\) da apresentação de Wirtinger com a ação de Artin \(\gamma\) da apresentação candidata, começando pela identificação provisória dos rótulos \(x_i\leftrightarrow m_i\). Essa identificação é uma hipótese de comparação, não um isomorfismo previamente demonstrado.

## Cálculo exato nos meridianos

A ação de Artin da Etapa 373 é
\[
\gamma(x_1)=x_1x_2x_1^{-1},\qquad
\gamma(x_2)=x_3,\qquad
\gamma(x_3)=x_3^{-1}x_1x_3.
\]
A ação cíclica de rótulos envia \(x_1\mapsto x_2\), \(x_2\mapsto x_3\), \(x_3\mapsto x_1\).

As imagens não são todas iguais como palavras livres. Entretanto, são conjugadas individualmente:
\[
\begin{aligned}
\gamma(x_1)&=q_1^{-1}x_2q_1,&q_1&=x_1^{-1},\\
\gamma(x_2)&=q_2^{-1}x_3q_2,&q_2&=1,\\
\gamma(x_3)&=q_3^{-1}x_1q_3,&q_3&=x_3.
\end{aligned}
\]
O certificado também compara as abelianizações: ambas as ações induzem exatamente a mesma permutação cíclica na homologia abeliana.

Isso mostra compatibilidade das classes de conjugação dos três meridianos sob a identificação provisória. Não mostra que as automorfias diferem por um único automorfismo interno, pois os conjugadores são distintos.

## Longitude do eixo

Para a palavra periférica candidata \(L=x_1x_2x_3\), o cálculo dá
\[
\gamma(L)=L,
\qquad
\sigma(L)=x_2x_3x_1=x_1^{-1}Lx_1.
\]
Assim, ambas preservam a classe de conjugação da longitude; \(\gamma\) fixa a palavra e \(\sigma\) a fixa apenas até conjugação.

## Interpretação e limite lógico

Há compatibilidade periférica de primeira ordem: a ação cíclica permuta as classes dos meridianos e preserva a classe da longitude. Essa é uma evidência mais forte que a mera coincidência na abelianização.

O passo decisivo ainda não está resolvido: a identificação \(x_i\mapsto m_i\) precisa ser demonstrada como isomorfismo entre os grupos apresentados, isto é, deve levar as relações de fecho da trança ao fecho normal dos relatores de Wirtinger e vice-versa. Além disso, os conjugadores meridianos diferentes impedem concluir, só com estes dados, que as ações são iguais em \(\mathrm{Out}(G)\).

Não se afirma equivalência das ações, homeomorfismo equivariantes ou isotopia ambiente.

## Reprodutibilidade

- Script: `scripts/borromean_stage397_marked_action_peripheral_comparison.py`.
- Certificado: `certificados/borromean_stage397_marked_action_peripheral_comparison.json`.
- Workflow: `.github/workflows/borromean-stage397.yml`.
- CI: execução [49515055199](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49515055199) concluída com `success`.

**Classificação:** compatibilidade exata das classes de conjugação dos meridianos e da longitude sob a identificação provisória; isomorfismo marcado e conjugação externa das ações ainda não provados.
