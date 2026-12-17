# Etapa 583-CZ.3-AH.7.448 — decomposição das transições por assinatura de incidência

Data: 17/12/2026  
Frente: Teoria dos Nós  
Repositório: `Gabihenri/teoria-dos-nos`  
Branch: `main`

## Pergunta

Entre os 32 pares que mudam de classe geométrica na AH.446, como se distribuem as mudanças segundo a presença da aresta (0,1), da aresta (2,3), de ambas ou de nenhuma das arestas da diferença simétrica das árvores primárias?

## Método

A etapa reutiliza os registros de pares da AH.446, sem recalcular resíduos. Calcula a diferença simétrica entre as árvores e atribui cada par a uma assinatura exclusiva:
- `edge_01`: contém (0,1), mas não (2,3);
- `edge_23`: contém (2,3), mas não (0,1);
- `both`: contém as duas;
- `neither`: não contém nenhuma.

Para cada assinatura, contabiliza pares, mudanças/preservações de classe e matriz de transições direcionais entre classes. Verifica unicidade dos pares e conservação dos 153 pares e 578 cenários. Os invariantes herdados da AH.447 são: 120 pares `neither`, um par `both`, 32 mudanças incidentes e nenhuma mudança em `neither` ou `both`.

## Implementação

- Verificador: `scripts/verify_stage583cz3ah7_448_exchange_signature_decomposition.py`
- Testes: `scripts/tests/test_stage583cz3ah7_448_exchange_signature_decomposition.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-448.yml`

O verificador calcula os subtotais por assinatura diretamente dos registros AH.446, sem codificar antecipadamente as frequências detalhadas das transições.

## Resultados certificados

CI corrigida: [50091969160](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50091969160), commit `7d7f455a0443e5742b473b4123ca7cb88834b981). O cálculo integral terminou com sucesso e os quatro testes unitários passaram. A execução anterior `50091924037` continuava ativa na última consulta, mas não é necessária para homologar a versão corrigida.

Conservação:
- 153 pares únicos;
- 578 cenários;
- assinaturas: `edge_01` = 16 pares; `edge_23` = 16; `both` = 1; `neither` = 120.

Mudanças e preservações:
- `edge_01`: 16 mudanças, 0 preservações;
- `edge_23`: 16 mudanças, 0 preservações;
- `both`: 0 mudanças, 1 preservação;
- `neither`: 0 mudanças, 120 preservações.

Transições por assinatura (classe inicial → classe alternativa):
- `edge_01`: corda–corda → corda–árvore: 10; corda–árvore → árvore–árvore: 6.
- `edge_23`: corda–árvore → corda–corda: 10; árvore–árvore → corda–árvore: 6.
- `both`: corda–árvore → corda–árvore: 1.
- `neither`: corda–corda → corda–corda: 45; corda–árvore → corda–árvore: 60; árvore–árvore → árvore–árvore: 15.

Assim, as 32 reclassificações dividem-se igualmente entre as duas assinaturas exclusivas: 16 pares em `edge_01` e 16 em `edge_23`. As direções não são idênticas: a assinatura `edge_01` contém 10 transições corda–corda para corda–árvore e 6 corda–árvore para árvore–árvore; `edge_23` contém 10 transições corda–árvore para corda–corda e 6 árvore–árvore para corda–árvore.

## Limites epistemológicos

É uma decomposição combinatória descritiva, condicionada às duas árvores primárias mínimas e ao censo fixo AH.429. A presença de uma aresta trocada não é interpretada como causa da reclassificação. A simetria no número de mudanças (16/16) não implica simetria das transições direcionais. Não há afirmação universal para outras árvores ou grafos, nem inferência de invariância topológica.

## Homologação

**AH.7.448 homologada** após sucesso da CI corrigida `50091969160`, incluindo cálculo integral e quatro testes unitários aprovados.
