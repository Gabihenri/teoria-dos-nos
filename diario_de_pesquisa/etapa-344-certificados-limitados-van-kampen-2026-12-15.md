# Etapa 344 — Certificados limitados de Van Kampen para normas — 15/12/2026

## Objetivo

Melhorar o teste de cociclos das Etapas 343 e 342. A igualdade relevante no núcleo apresentado é igualdade módulo o fecho normal dos oito relatores de Schreier, não apenas igualdade no grupo livre.

## Certificado procurado

Para palavras candidatas \(g\) nos geradores de Schreier, calculamos formalmente
\[
N_\sigma(g)=g\,\sigma(g)\,\sigma^2(g).
\]
Em vez de exigir que \(N_\sigma(g)\) se reduza à palavra vazia, procuramos uma identidade explícita
\[
N_\sigma(g)=\prod_{j=1}^{k}u_jR_{i_j}^{\varepsilon_j}u_j^{-1},
\qquad k\leq2,
\]
com \(u_j\) de comprimento no máximo um. O verificador testa a identidade por redução livre depois de expandir os dois lados.

Cada certificado encontrado é uma prova finita válida de que a palavra candidata tem norma trivial no grupo apresentado \(K\), desde que os relatores usados sejam os oito relatores da apresentação de Reidemeister–Schreier da Etapa 342.

## Domínio finito

- Palavras candidatas reduzidas de comprimentos um e dois.
- Conjugadores de comprimento zero ou um.
- Produtos de até dois conjugados dos relatores e seus inversos.
- Igualdade verificada literalmente no grupo livre dos nove geradores.

O espaço é finito e reproduzível. A falha em encontrar certificado dentro desses limites é inconclusiva.

## Arquivos e CI

- Script: \texttt{scripts/borromean_stage344_bounded_van_kampen_norms.py}
- Certificado gerado pela CI: \texttt{certificados/borromean_stage344_bounded_van_kampen_norms.json}
- A etapa foi adicionada ao workflow Python depois da geração dos certificados das Etapas 342 e 343.

## Limites

O procedimento ainda não é um algoritmo geral de decisão do problema da palavra para \(K\). Não examina todas as palavras, não permite número arbitrário de células e não prova completude da lista de cociclos. Nenhuma classe não trivial é declarada apenas porque uma busca limitada falhou.

**Classificação:** busca finita de certificados positivos de norma, com verificação exata das identidades encontradas; classificação global de \(H^1(C_3,K)\) e \(H^1(C_3,G)\) permanece aberta.
