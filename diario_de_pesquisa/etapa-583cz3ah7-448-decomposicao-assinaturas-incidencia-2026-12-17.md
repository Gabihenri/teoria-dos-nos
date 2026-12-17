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

Para cada assinatura, contabiliza pares, mudanças/preservações de classe e matriz de transições direcionais entre classes. Verifica unicidade dos pares e conservação dos 153 pares e 578 cenários. Os invariantes herdados da AH.447 são: 120 pares `neither), um par `both), 32 mudanças incidentes e nenhuma mudança em `neither) ou `both).

## Implementação

- Verificador: `scripts/verify_stage583cz3ah7_448_exchange_signature_decomposition.py`
- Testes: `scripts/tests/test_stage583cz3ah7_448_exchange_signature_decomposition.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-448.yml`

O verificador calcula os subtotais por assinatura diretamente dos registros AH.446, sem codificar antecipadamente as frequências detalhadas das transições.

## Limites epistemológicos

É uma decomposição combinatória descritiva, condicionada às duas árvores primárias mínimas e ao censo fixo AH.429. A presença de uma aresta trocada não é interpretada como causa da reclassificação. Não há afirmação universal para outras árvores ou grafos, nem inferência de invariância topológica.

## Estado

Implementação publicada; CI dedicada pendente. A homologação depende da execução integral e dos quatro testes unitários.
