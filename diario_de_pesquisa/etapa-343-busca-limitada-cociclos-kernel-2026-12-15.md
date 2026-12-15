# Etapa 343 — Busca limitada de cociclos no núcleo de Schreier — 15/12/2026

## Objetivo

Iniciar o estudo computacional da equação de norma
\[
g\,\sigma(g)\,\sigma^2(g)=1,\qquad g\in K,
\]
usando a apresentação de Reidemeister–Schreier construída na Etapa 342.

## Método

O alfabeto de busca é formado pelos nove geradores de Schreier e seus inversos. O script enumera palavras reduzidas de comprimento no máximo três. Para cada palavra \(g\), calcula por substituição
\[
N_\sigma(g)=g\,\sigma(g)\,\sigma^2(g)
\]
e testa se o resultado é a palavra vazia por redução livre.

Para cada candidato com norma livremente trivial, procura-se um testemunho \(h\) de comprimento no máximo dois para
\[
g=h^{-1}\sigma(h).
\]
Um testemunho encontrado certifica que o cociclo é uma coboundary, na convenção de conjugação torcida adotada.

O script também verifica se a substituição induzida satisfaz \(\sigma^3=1\) literalmente no grupo livre de Schreier. Se essa igualdade falhar, o dado é reportado como falha/limitação, sem substituí-la por uma afirmação no quociente.

## Interpretação rigorosa

A busca é deliberadamente limitada e tem duas limitações fundamentais:

1. Um cociclo de \(K\) pode ter norma que não seja trivial por redução livre, mas seja trivial módulo o fecho normal dos oito relatores de Schreier. Esse teste não o encontra.
2. A ausência de testemunho \(h\) até comprimento dois não prova que o candidato seja uma classe não trivial.

Assim, os resultados são evidência exploratória reproduzível, não uma classificação de \(H^1(C_3,K)\) ou \(H^1(C_3,G)\).

## Reprodutibilidade

- Script: \texttt{scripts/borromean_stage343_bounded_kernel_cocycle_search.py}
- Certificado gerado na CI: \texttt{certificados/borromean_stage343_bounded_kernel_cocycle_search.json}
- A execução da CI também gera o certificado da Etapa 342 antes de executar esta busca.

## Próxima obrigação matemática

O próximo avanço deve substituir o teste de redução livre por um procedimento com certificados no grupo apresentado: verificar normas como produtos explícitos de conjugados dos relatores de Schreier e produzir decomposições de conjugação torcida. A prova de completude continua separada.

**Classificação:** experimento finito limitado; nenhuma conclusão de trivialidade ou não trivialidade global de cohomologia é afirmada.
