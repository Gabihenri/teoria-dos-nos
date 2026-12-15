# Etapa 408 — redundância exata de um relator de fecho — 15/12/2026

## Resultado

A Etapa 373 certifica que \(\beta=\gamma^3\) preserva exatamente a palavra de bordo
\[
L=x_1x_2x_3.
\]
Defina os relatores completos de fecho por
\[
r_i=x_i^{-1}\beta(x_i),\qquad \beta(x_i)=x_i r_i.
\]
Então
\[
\beta(L)=x_1r_1x_2r_2x_3r_3=L.
\]
Cancelando \(x_1\) e multiplicando à direita por \((x_2x_3)^{-1}\), obtemos a identidade no grupo livre
\[
r_1\,(x_2r_2x_2^{-1})\,((x_2x_3)r_3(x_2x_3)^{-1})=1.
\]
O script constrói os três relatores como palavras livres, calcula os conjugados e reduz o produto livremente. O resultado é a palavra vazia. Também verifica diretamente que o terceiro conjugado é o inverso do produto dos dois primeiros.

## Consequência algébrica

\[
\boxed{\langle\!\langle r_1,r_2,r_3\rangle\!\rangle
=\langle\!\langle r_1,r_2\rangle\!\rangle.}
\]
Logo, um dos três relatores da apresentação do fecho da trança é redundante. A apresentação candidata pode ser escrita com apenas dois relatores, por exemplo \(r_1,r_2\).

Este resultado é uma identidade exata em \(F_3\), não uma busca limitada. Ele é mais forte do que a evidência de busca da Etapa 407 quanto à redundância do terceiro relator.

## Limites

- A identidade reduz a apresentação candidata de três relatores para dois.
- Ainda não identifica o par restante com os dois relatores semissimpliciais da Etapa 329.
- A identificação periférica/topológica entre o eixo da trança candidata e o eixo geométrico original continua separada e não foi provada.
- A igualdade dos grupos apresentados completos sob a marcação em estudo continua em aberto.

## Reprodutibilidade

- Script: `scripts/borromean_stage408_redundant_closure_relator.py`.
- Certificado: `certificados/borromean_stage408_redundant_closure_relator.json`.
- Workflow: `.github/workflows/borromean-stage408.yml`.
- CI: [49518941240](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49518941240), conclusão `success`.

**Classificação:** redundância exata de um relator por identidade de preservação da palavra de bordo; nenhuma equivalência completa entre as duas apresentações foi concluída.
