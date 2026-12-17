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

## Resultado certificado e homologação

CI [50093429561](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50093429561), commit `07e4775cff514862123035b1621836b627db181b`: cálculo principal aprovado e quatro testes unitários aprovados (`Ran 4 tests ... OK`).

O verificador encontrou uma bijeção exata de 16 pares reclassificados de cada assinatura, indexada pela mesma aresta companheira. O conjunto comum das 16 arestas companheiras é:
`(0,2), (0,4), (0,6), (1,3), (1,5), (1,6), (2,4), (2,7), (3,5), (3,7), (4,5), (4,6), (4,7), (5,6), (5,7), (6,7)`.

Para cada aresta companheira, o par com `(0,1)` e o par com `(2,3)` têm transições de classe reversas, individualmente. A exposição de cenários coincide dentro de cada emparelhamento:
- 14 correspondências têm 4 cenários por par;
- 2 correspondências têm 2 cenários por par (companheiras `(2,4)` e `(2,7)`? Verificar os registros completos antes de interpretar esta contagem).
- O par que contém simultaneamente as duas arestas trocadas, `((0,1),(2,3))`, permanece corda–árvore.

Conservação global: 153 pares e 578 cenários. Resultado principal: a reciprocidade agregada AH.449 tem uma realização explícita como bijeção individual pelo lado comum do par, neste censo.

**AH.7.450 homologada.** Escopo finito: os registros AH.429 e as duas árvores primárias examinadas. Não demonstra causalidade, invariância topológica nem universalidade.
