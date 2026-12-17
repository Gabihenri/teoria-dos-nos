# Etapa 583-CZ.3-AH.7.447 — certificado de incidência das arestas de troca

Data: 17/12/2026  
Frente: Teoria dos Nós  
Repositório: `Gabihenri/teoria-dos-nos`  
Branch: `main`

## Pergunta

A mudança de classe geométrica entre as duas árvores primárias mínimas examinadas na AH.446 ocorre exatamente nos pares que contêm ao menos uma aresta da diferença simétrica entre as árvores?

## Base e hipótese operacional

A AH.446 homologou 153 pares, 578 cenários, 32 mudanças de classe e 121 pares estáveis. As duas árvores diferem pelas arestas (0,1) e (2,3). A tabulação exploratória encontrou 33 pares incidentes a essas arestas: 32 mudam de classe e um, formado justamente pelas duas arestas trocadas, permanece corda–árvore.

A AH.447 transforma essa observação em verificações executáveis independentes sobre a saída reproduzível da AH.446.

## Método e invariantes

1. Recuperar as duas árvores certificadas e calcular sua diferença simétrica como conjuntos de arestas não orientadas.
2. Reclassificar os 153 pares já calculados pela AH.446 em incidentes e não incidentes à diferença simétrica.
3. Exigir 33 pares incidentes e 120 não incidentes.
4. Exigir que os 32 pares que mudam de classe sejam todos incidentes, sem mudança entre os 120 não incidentes.
5. Exigir exatamente um par incidente estável: ((0,1),(2,3)), com classe corda–árvore preservada.
6. Preservar os 578 cenários.

## Implementação

- Verificador: `scripts/verify_stage583cz3ah7_447_exchange_edge_incidence.py`
- Testes: `scripts/tests/test_stage583cz3ah7_447_exchange_edge_incidence.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-447.yml`

O verificador falha explicitamente se a diferença simétrica, as partições ou a exceção não coincidirem com os invariantes declarados. Os testes verificam a diferença simétrica, a partição de pares, a equivalência entre mudança e incidência neste censo, a exceção e a conservação dos cenários.

## Limites epistemológicos

O resultado é um certificado computacional finito e condicionado às duas árvores primárias já examinadas. A igualdade entre incidência e mudança de classe neste conjunto não estabelece causalidade, regra universal para outras árvores/grafos, nem invariância topológica. A AH.447 não recalcula resíduos nem amplia a família de árvores minimizadoras.

## Resultado e homologação

CI dedicada `50091261617` aprovada: execução integral do verificador e os quatro testes unitários concluíram com sucesso. O job `exchange-edge-incidence` terminou com `success`.

O certificado confirma, para o conjunto finito examinado: diferença simétrica {(0,1),(2,3)}; 33 pares incidentes e 120 não incidentes; 32 mudanças de classe, todas incidentes; zero mudanças entre os não incidentes; e uma única exceção incidente estável, ((0,1),(2,3)), classificada como corda–árvore nas duas árvores. Foram preservados os 153 pares e 578 cenários.

**AH.7.447 homologada.** A conclusão permanece restrita às duas árvores primárias mínimas examinadas; não estabelece causalidade, universalidade ou invariância topológica.
