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
- palavra-alvo residual após redução cíclica de comprimento 4 (confirmada na CI mais recente).

A palavra residual foi

\[
g_{665}g_{668}^{-1}g_{665}^{-1}g_{668}.
\]

A redução cíclica removeu o conjugador comum. A tentativa de Dehn não encontrou substituição estritamente redutora (zero passos); logo, por si só, continua **inconclusiva**. A não trivialidade foi decidida depois, por quociente finito na Etapa 319.

## Refinamento em andamento

Foi acrescentada ao verificador uma segunda camada de substituições de Dehn: uma subpalavra de um relator é substituída pelo inverso do complemento cíclico somente quando a substituição diminui estritamente o comprimento. Cada substituição será registrada para auditoria. Essa regra preserva a igualdade no grupo apresentado.

O certificado JSON ampliado foi incorporado ao repositório. Como o teste de Dehn não decidiu a palavra, a Etapa 319 construiu um homomorfismo para S₃. As execuções [49480966842](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49480966842) e [49481363082](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49481363082) reconstruíram as imagens dos 673 geradores originais, verificaram diretamente os 1.248 relatores e detectaram o laço por uma imagem não identidade. O certificado final registra o residual cíclico de comprimento 4. Assim, sua não trivialidade foi certificada por quociente finito. O registro completo está na Etapa 319.

## Interpretação e limites

- A eliminação de 670 geradores é uma simplificação válida da apresentação, não uma prova de trivialidade da palavra.
- O residual cíclico é o comutador \([g_{665},g_{668}^{-1}]\). A tentativa de Dehn não o reduz, mas a representação em \(S_3\) demonstra que ele é não trivial na apresentação.
- Mesmo uma eventual redução a vazio provaria trivialidade na apresentação semissimplicial, condicionada à correção do modelo e da palavra inicial; não identificaria automaticamente os geradores com meridianos de Wirtinger.

## Próximo passo

Concluir a camada de Dehn, inspecionar os 14 relatores residuais e, se ainda inconclusiva, buscar uma apresentação marcada menor ou um certificado de homotopia explícita. Não inferir não trivialidade a partir de uma palavra residual não vazia.
