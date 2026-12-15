# Etapa 318 — Redução por transformações de Tietze do laço de diferença — 15/12/2026

## Objetivo

Testar a palavra não abeliana do laço da Etapa 314 na apresentação semissimplicial de \(\pi_1\), sem confundir redução livre com trivialidade no grupo apresentado.

A palavra inicial, na base determinística \(g_1,\ldots,g_{673}\), é

\[
W=g_{181}^{-1}g_{141}g_{142}^{-1}g_{52}g_{51}^{-1}g_{581}^{-1}g_{185}.
\]

## Método

O script `scripts/borromean_stage318_tietze_loop_reduction.py` parte da apresentação obtida por `scripts/borromean_semisimplicial_pi1.py`. Elimina um gerador quando ele aparece exatamente uma vez em algum relator, resolvendo esse relator para o gerador e substituindo-o em todos os demais relatores e na palavra-alvo. Cada passo é uma transformação elementar de Tietze válida.

## Primeiro resultado computacional

A execução da CI [49480588528](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49480588528) completou a etapa de verificação com sucesso e registrou:

- 670 eliminações de Tietze;
- 673 geradores iniciais reduzidos a 3;
- 1.248 relatores iniciais reduzidos a 14;
- palavra-alvo residual de comprimento 6.

A palavra residual foi

\[
g_{68}^{-1}g_{665}g_{668}^{-1}g_{665}^{-1}g_{668}g_{68}.
\]

Ela é conjugada de uma palavra comutadora. O algoritmo de eliminações, isoladamente, não a reduziu a vazio. Portanto, a conclusão correta é **inconclusiva**, não não trivialidade.

## Refinamento em andamento

Foi acrescentada ao verificador uma segunda camada de substituições de Dehn: uma subpalavra de um relator é substituída pelo inverso do complemento cíclico somente quando a substituição diminui estritamente o comprimento. Cada substituição será registrada para auditoria. Essa regra preserva a igualdade no grupo apresentado.

O certificado JSON ampliado foi preservado como artefato e incorporado ao repositório. Como o teste de Dehn não decidiu a palavra, foi iniciada a Etapa 319: um candidato de homomorfismo para S₃ é usado para tentar detectar a palavra residual. O novo verificador reconstrói as imagens dos 673 geradores originais, invertendo a sequência de Tietze, e testa diretamente os 1.248 relatores da apresentação original. A CI [49480966842](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49480966842) está verificando esse certificado; ainda não se assume sucesso.

## Interpretação e limites

- A eliminação de 670 geradores é uma simplificação válida da apresentação, não uma prova de trivialidade da palavra.
- O residual tem a forma de um comutador conjugado, mas não se pode concluir que seja não trivial sem usar os relatores restantes.
- Mesmo uma eventual redução a vazio provaria trivialidade na apresentação semissimplicial, condicionada à correção do modelo e da palavra inicial; não identificaria automaticamente os geradores com meridianos de Wirtinger.

## Próximo passo

Concluir a camada de Dehn, inspecionar os 14 relatores residuais e, se ainda inconclusiva, buscar uma apresentação marcada menor ou um certificado de homotopia explícita. Não inferir não trivialidade a partir de uma palavra residual não vazia.
