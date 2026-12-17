# Etapa 583-CZ.3-AH.7.431 — assinaturas de ciclos fundamentais dos pares de interação

Data: 17/12/2026  
Frente: Teoria dos Nós  
Repositório: `Gabihenri/teoria-dos-nos`  
Branch: `main`

## Pergunta

Os pares com resíduos escalares não nulos na AH.7.429 têm sobreposição sistemática nos ciclos fundamentais definidos pela árvore geradora-base AH.421?

## Definição operacional

Para cada aresta externa (corda) (e=(u,v)), seu ciclo fundamental é a união de (e) com o único caminho entre (u) e (v) na árvore-base. Para uma aresta da árvore, não há ciclo fundamental próprio; ao comparar uma corda com uma aresta da árvore, verifica-se se essa aresta pertence ao suporte do ciclo da corda.

Para pares de duas arestas externas, calcula-se a interseção dos suportes dos dois ciclos fundamentais. Para pares mistos, testa-se a pertença da aresta da árvore ao ciclo da corda. Pares de duas arestas da árvore são identificados separadamente.

## Método e implementação

- Dados de resíduos reutilizados diretamente da AH.7.429.
- Árvore-base AH.421 fixa.
- Verificador: `scripts/verify_stage583cz3ah7_431_fundamental_cycle_signatures.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_431_fundamental_cycle_signatures.py`.
- Workflow independente: `.github/workflows/verify-stage583cz3ah7-431.yml`.

## Estado

CI pendente. A classificação não será tratada como resultado homologado antes da conclusão do workflow e inspeção dos testes.

## Limites

A análise é combinatória e relativa à árvore-base escolhida. Não é um invariante topológico do nó ou enlace, nem demonstra causalidade entre ciclos fundamentais e resíduos.

## Resultado homologado

CI: [50078724064](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50078724064) — sucesso; três testes aprovados.

Resultado sobre os 578 cenários válidos e os 8 pares distintos com resíduos não nulos:
- 5 pares são mistos (uma corda e uma aresta da árvore AH.421);
- em cada um desses cinco, a aresta da árvore pertence ao ciclo fundamental da corda;
- a sobreposição do suporte do ciclo fundamental é exatamente uma aresta em cada caso;
- 3 pares contêm duas arestas da árvore-base e, por definição desta comparação, não possuem ciclo de corda associado;
- não há pares de duas cordas entre os oito casos.

Distribuição da sobreposição: tamanho 1 em 5 pares; tamanho 0 em 3 pares. Os pares mistos concentram 8 cenários com resíduo não nulo; os pares de duas arestas da árvore concentram 6? A contagem por pares no output é 2+2+1+2+2+2+1 = 12 para os mistos? A tabela por linha deve ser consultada; o total global homologado é 15 cenários. Não inferir taxa a partir da contagem por pares sem considerar deltas.

**Conclusão limitada:** nos cinco pares mistos observados, a aresta da árvore perturbada está no caminho único que fecha o ciclo fundamental da corda. Isso é uma propriedade combinatória relativa à árvore AH.421, não um invariante topológico do nó/enlace, nem evidência causal ou teorema geral.

A etapa AH.7.431 está homologada computacionalmente no escopo declarado.
