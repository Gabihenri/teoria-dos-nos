# Etapa 583-CZ.3-AH.7.435 — decomposição dos pares com resíduos não nulos

Data: 17/12/2026  
Frente: Teoria dos Nós  
Repositório: `Gabihenri/teoria-dos-nos`  
Branch: `main`

## Motivação

A AH.7.434 homologou o censo de 578 cenários e localizou 15 resíduos escalares não nulos em oito pares. Esta etapa torna esses oito pares explicitamente auditáveis, registrando, para cada um, todas as direções válidas, os resíduos não nulos, a classe geométrica e a separação entre custo primário e escore secundário.

## Método

- Reutilizar os registros exatos da AH.7.429, sem recalcular por aproximação.
- Canonicalizar cada par de arestas mantendo cada incremento/decremento associado à sua aresta original.
- Agrupar os cenários por par, mantendo cenários com resíduos nulos dentro dos pares selecionados.
- Calcular descritores geométricos com a árvore-base AH.421 via classificador da AH.7.434.
- Produzir contagens direcionais e contagens separadas de resíduos primários/secundários.
- Exigir consistência com os totais homologados da AH.7.434: 15 cenários não nulos e oito pares.

## Arquivos

- Verificador: `scripts/verify_stage583cz3ah7_435_nonzero_pair_decomposition.py`
- Testes: `scripts/tests/test_stage583cz3ah7_435_nonzero_pair_decomposition.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-435.yml`

## Estado

Implementação publicada; aguardando CI e dois testes automatizados. Não registrar os perfis numéricos detalhados nem homologar antes da conclusão com sucesso.

## Escopo lógico

Esta etapa descreve oito pares dentro de um grafo ponderado finito e de uma árvore-base fixa. A direção é ordenada pela ordem canônica das arestas; a canonicalização preserva a associação entre aresta e sinal da perturbação. Nenhuma conclusão probabilística, causal, topológica ou universal é inferida.
