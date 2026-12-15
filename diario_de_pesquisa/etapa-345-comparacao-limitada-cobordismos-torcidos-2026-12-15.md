# Etapa 345 — Comparação limitada por cobordismos torcidos — 15/12/2026

## Pergunta

Entre os cociclos para os quais a Etapa 344 conseguiu certificar a equação de norma no grupo apresentado \(K\), quais admitem uma testemunha explícita da forma
\[
g=h^{-1}\sigma(h)?
\]
Essa é a condição de cobordo torcido (com a convenção adotada nesta pesquisa).

## Procedimento

O verificador lê a lista positiva da Etapa 344 e enumera todas as palavras reduzidas \(h\) de comprimento no máximo dois nos nove geradores de Schreier e seus inversos. Para cada uma calcula
\[
\delta(h)=h^{-1}\sigma(h).
\]
Em seguida compara \(g\) com \(\delta(h)\). A igualdade é aceita se:
1. ocorre por redução livre; ou
2. a diferença \(g\delta(h)^{-1}\) é expressa como produto de até dois conjugados dos relatores de Schreier, com conjugadores de comprimento no máximo um.

A busca inclui somente certificados positivos verificáveis por expansão e redução livre. Também verifica que cada \(\delta(h)\) tem norma livre trivial, como esperado da identidade telescópica quando \(\sigma^3=1\).

## Arquivos

- Script: \texttt{scripts/borromean_stage345_bounded_twisted_coboundary_comparison.py}
- Certificado de saída: \texttt{certificados/borromean_stage345_bounded_twisted_coboundary_comparison.json}
- Dependência: certificado da Etapa 342 e lista certificada da Etapa 344.
- CI: execução adicionada após a Etapa 344.

## Interpretação e limites

Uma testemunha encontrada prova que o cociclo examinado é cobordo torcido no grupo apresentado, desde que os relatores usados sejam os da apresentação de \(K\). A ausência de testemunha dentro dos limites não prova não trivialidade. A lista de entrada é limitada e depende da busca da Etapa 344.

A ação induzida em \(K\) ainda deve ser tratada com a cautela indicada no certificado da Etapa 342: a preservação explícita dos oito relatores como apresentação independente precisa de certificado próprio. A ação ambiente e a invariância do núcleo fornecem a justificativa conceitual, mas não substituem a checagem de cada identidade reescrita.

**Classificação:** comparação finita de cobordismos torcidos com testemunhas positivas; nenhuma classificação completa de \(H^1(C_3,K)\) ou \(H^1(C_3,G)\) é afirmada.
