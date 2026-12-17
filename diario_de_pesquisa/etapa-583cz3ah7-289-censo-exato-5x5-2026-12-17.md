# Etapa 583-CZ.3-AH.7.289 — censo exato de extremizadores em 5×5

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## 1. Pergunta

O caso 4×4 tem máximo `mu=10`, atingido exclusivamente pela classe bipartida do ciclo C8. O próximo caso testa a conjectura de que o ciclo C10 continua maximizando o número de uniões distintas de uma família conectada de cinco subconjuntos não vazios de um universo de cinco elementos.

## 2. Universo de busca

São consideradas todas as famílias ordenadas ((B_1,ldots,B_5)), com cada (B_i) subconjunto não vazio de ({0,1,2,3,4}). Há exatamente
[
(2^5-1)^5=31^5
]
famílias antes do filtro de conectividade. Cada família corresponde a um grafo bipartido simples rotulado 5×5, sem vértices isolados do lado dos geradores; a conectividade também exige que todos os cinco elementos do universo apareçam e que o grafo de sobreposição dos geradores seja conectado.

Para cada família, calcula-se exatamente o número de uniões distintas de subfamílias, incluindo a união vazia. A implementação usa programação dinâmica sobre as 32 subfamílias.

## 3. Classificação

Os maximizadores rotulados são agrupados sob isomorfismos que preservam os dois lados da bipartição. A canonização permuta os cinco elementos do universo, transforma as máscaras dos geradores e ordena essas máscaras, eliminando também permutações dos geradores.

O censo não pressupõe que o ciclo seja ótimo: compara o máximo encontrado com o valor independente de C10. Se houver valor maior, o certificado preserva a classe testemunha; se houver igualdade, fornece as classes de todos os maximizadores.

## 4. Arquivo e CI

- `scripts/borromean_stage583cz3ah7_289_exact_5x5_census.cpp`
- `.github/workflows/verify-stage583cz3ah7-289.yml`
- certificado: `artifacts/ah7289-exact-5x5-census.json`

O programa percorre todo o espaço finito de famílias. A CI valida a estrutura do certificado e publica o JSON. A execução computacional prova o resultado finito 5×5 apenas após conferência do censo completo; não estabelece um teorema para dimensões arbitrárias.

## 5. Limites

Não se infere que os ciclos maximizem para m≥6. O resultado 5×5, qualquer que seja, deve ser interpretado como classificação finita exata e evidência para a conjectura, não como prova geral.
