# Etapa 583-CZ.3-AH.7.450 — emparelhamento individual pelo lado comum dos pares

Data: 17/12/2026  
Frente: Teoria dos Nós  
Repositório: `Gabihenri/teoria-dos-nos`  
Branch: `main`

## Pergunta

A reciprocidade agregada da AH.449 admite um emparelhamento explícito, um a um, entre os pares que mudam de classe sob as duas árvores primárias? A correspondência pode ser determinada pela aresta comum que acompanha a aresta trocada?

## Hipótese operacional

Cada par da assinatura exclusiva `edge_01` contém a aresta (0,1) e uma aresta companheira. Cada par da assinatura exclusiva `edge_23` contém (2,3) e uma aresta companheira. Testaremos se os 16 pares reclassificados de cada lado compartilham exatamente o mesmo conjunto de arestas companheiras, produzindo uma bijeção, e se as transições geométricas de cada par emparelhado são reversas.

## Método e implementação

O verificador reutiliza os registros individuais da AH.446, sem recalcular resíduos. Extrai os pares reclassificados que contêm exclusivamente uma das arestas da diferença simétrica das árvores. Usa a outra aresta do par como chave de emparelhamento. Exige:
- 16 pares reclassificados de cada lado;
- igualdade dos conjuntos de arestas companheiras;
- unicidade das 16 chaves, formando bijeção;
- transições de classe reversas em cada correspondência;
- mesma quantidade de cenários por par emparelhado;
- preservação do único par que contém ambas as arestas trocadas;
- conservação global de 153 pares e 578 cenários.

Arquivos:
- Verificador: `scripts/verify_stage583cz3ah7_450_common_companion_pairing.py`
- Testes: `scripts/tests/test_stage583cz3ah7_450_common_companion_pairing.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-450.yml`

## Limites epistemológicos

A correspondência é uma hipótese combinatória para o censo AH.429 e para as duas árvores primárias examinadas. Mesmo que confirmada, não demonstra causalidade, invariância topológica, nem uma propriedade válida para outras árvores ou grafos. O emparelhamento por aresta companheira é uma estrutura explícita de correspondência de pares, não uma equivalência topológica.

## Estado

Implementação publicada; CI pendente. Não homologar antes da execução integral e dos quatro testes unitários.
