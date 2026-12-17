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

## 6. Resultado do censo exaustivo

A enumeração completa terminou com sucesso:

- Famílias ordenadas não vazias consideradas: (31^5=28.629.151).
- Famílias com incidência conectada: **23.679.901**.
- Máximo exato: **(M(5,5)=17)**.
- Maximizadores rotulados: **59.640**.
- Classes de isomorfismo que preservam a bipartição: **16**.
- Valor independente do ciclo C10: **17**.

Portanto, C10 é extremizante em 5×5, mas **não é o único tipo de extremizador**. A classe do ciclo tem representante canônico de máscaras
[
[3,5,10,20,24]
]
e contém 1.440 realizações rotuladas. As outras 15 classes também atingem 17.

### Estratificação por geradores unitários

| Número de geradores unitários | Classes de isomorfismo | Maximizadores rotulados |
|---:|---:|---:|
| 0 | 5 | 15.240 |
| 1 | 6 | 27.000 |
| 2 | 3 | 14.400 |
| 3 | 1 | 2.400 |
| 4 | 1 | 600 |
| **Total** | **16** | **59.640** |

O resultado é especialmente relevante: maximizadores existem tanto na classe sem geradores unitários quanto na classe com geradores unitários. Logo, a separação de AH.7.288 por esses dois casos não permite classificar os extremizadores por si só.

### Evidência e ressalva

A [CI final 50012329460](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50012329460) concluiu com sucesso: compilação, enumeração, validação do certificado e upload do artefato. O JSON contém as 16 máscaras canônicas e suas multiplicidades.

Artefato: `ah7289-exact-5x5-census`, ID `17095916774`, SHA-256 `e905ad47c4ead81f7b517ba4ea9f21e9028a3cc763d98c0677b34ea35ea7572c`.

Uma execução preliminar falhou porque o máximo foi inicializado com sentinela inteira sem sinal em vez de −1; a inicialização foi corrigida antes da execução final. A CI final usa o código corrigido.

**Conclusão exata:** (M(5,5)=17=mu(C_{10})), com 16 classes extremizantes. Isso confirma o valor conjecturado em dimensão 5, mas refuta a conjectura de unicidade do ciclo. Não prova (M(m,m)=mu(C_{2m})) para (mge6).
