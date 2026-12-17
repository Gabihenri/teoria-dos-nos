# Etapa 583-CZ.3-AH.7.449 — reciprocidade dos fluxos de transição entre assinaturas

Data: 17/12/2026  
Frente: Teoria dos Nós  
Repositório: `Gabihenri/teoria-dos-nos`  
Branch: `main`

## Pergunta

As matrizes direcionais de transição das assinaturas exclusivas `edge_01` e `edge_23`, identificadas na AH.448, são exatamente transpostas uma da outra? Se forem, os fluxos líquidos entre as três classes geométricas se cancelam?

## Método

A etapa reutiliza o resultado certificado da AH.448. Interpreta cada entrada `classe_inicial->classe_final` como fluxo orientado, compara cada transição da assinatura `edge_01` com a transição reversa na assinatura `edge_23`, e calcula o balanço líquido por classe (entradas menos saídas). Não recalcula resíduos nem altera as classificações individuais.

## Implementação

- Verificador: `scripts/verify_stage583cz3ah7_449_reciprocal_transition_flows.py`
- Testes: `scripts/tests/test_stage583cz3ah7_449_reciprocal_transition_flows.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-449.yml`

O verificador exige igualdade exata das multiplicidades de cada transição e sua reversa, 16 mudanças em cada assinatura, conservação de 153 pares e 578 cenários, e cancelamento do balanço líquido por classe.

## Previsão a testar, não resultado homologado

A AH.448 sugere:
- `edge_01`: corda–corda → corda–árvore (10) e corda–árvore → árvore–árvore (6);
- `edge_23`: corda–árvore → corda–corda (10) e árvore–árvore → corda–árvore (6).

Se confirmada, essa correspondência significa que, no censo fixo, as transições se emparelham reversivelmente e a alteração das frequências de classe se anula quando as duas assinaturas são consideradas em conjunto. Trata-se de uma identidade finita de fluxos combinatórios, não de causalidade nem de uma lei universal.

## Limites epistemológicos

A comparação está condicionada às duas árvores primárias mínimas examinadas e ao censo AH.429. Não demonstra invariância para outras árvores, grafos ou escolhas de classificação, tampouco uma propriedade topológica geral. A igualdade de balanços agregados não implica que cada par individual preserve sua classe.

## Estado

Implementação publicada; CI pendente. Não homologar antes da execução integral e dos quatro testes unitários.
