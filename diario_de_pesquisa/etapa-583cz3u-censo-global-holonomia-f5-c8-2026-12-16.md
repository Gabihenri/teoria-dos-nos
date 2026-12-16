# Etapa 583-CZ.3-U — censo global ponderado da holonomia F5 em ciclos C8

**Data:** 16/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`, branch `main`  
**Status:** homologada com duas execuções independentes aprovadas em CI e artefatos conferidos.

## Objetivo

Calcular a distribuição global da holonomia alternada nos ciclos simples (C_8) da matriz esparsa rotulada sobre (mathbb F_5), separando as classes de inversão ({1,4}) e ({2,3}). O cálculo parte das assinaturas dos caminhos simples de três arestas materializadas em CZ.3-T e usa a inclusão-exclusão ponderada validada em CZ.3-S.

Para um caminho orientado (P=(C_1-R_a-C_a-R_1)), usa-se
[
s(P)=\frac{a_{R_a,C_1}a_{R_1,C_a}}{a_{R_a,C_a}}\pmod 5.
]
Para dois caminhos que formam um ciclo com arestas cruzadas de coeficientes (x_1,x_2), a holonomia é
[
h(C)=\frac{s(P)s(Q)}{x_1x_2}\pmod 5.
]
A classe não orientada identifica (h) com (h^{-1}), produzindo as classes ({1,4}) e ({2,3}).

## Método global

O verificador `scripts/borromean_stage583czu_global_f5_c8_holonomy.cpp` processa os componentes separadamente. Para cada junção de pares de extremos, combina histogramas multiplicativos em (mathbb F_5^*), removendo interseções de vértices internos por inclusão-exclusão exata:
- exclusão dos extremos opostos antes da agregação;
- correção de caminhos que compartilham uma linha interna;
- correção de caminhos que compartilham uma coluna interna;
- restauração da interseção de pares internos idênticos.

As primeiras 10.000 junções foram comparadas com enumeração direta dos pares de caminhos válidos, bin a bin. A execução também exige a concordância com os totais estruturais previamente certificados: caminhos, pares de extremos, junções candidatas e total global de ciclos (C_8). As decomposições válidas e cada classe de holonomia são verificadas quanto à divisibilidade por quatro, pois cada ciclo possui quatro decomposições não ordenadas equivalentes no censo.

## Resultado

A fonte original auditada contém 1.629.156 linhas, 791.676 colunas e 2.984.225 coeficientes não nulos em (mathbb F_5). Seu arquivo gzip foi validado pelo SHA-256:
`ee23e3e54046911524a7f18a9c228cbf11f96c408e3dd92d1d7cf178245f4215`.

| Grandeza | Resultado |
|---|---:|
| Componentes com caminhos | 35.294 |
| Caminhos simples de comprimento 3 | 188.735.227 |
| Pares distintos de extremos | 41.436.748 |
| Junções candidatas processadas | 747.421.394 |
| Decomposições válidas | 629.743.355.272 |
| Ciclos simples (C_8) | **157.435.838.818** |
| Holonomia na classe ({1,4}) | **98.306.121.241** |
| Holonomia na classe ({2,3}) | **59.129.717.577** |

A soma das duas classes é exatamente:
[
98.306.121.241+59.129.717.577=157.435.838.818.
]
E o número de decomposições válidas satisfaz:
[
629.743.355.272/4=157.435.838.818.
]

## Custo computacional

- Maior componente: 26.626.772 caminhos, 6.689.209 pares de extremos e 151.431.985 junções candidatas.
- Tempo da execução: 422.016 ms.
- Pico de RSS: 1.050.704 KiB (aproximadamente 1,00 GiB).

## CI e artefato

- Workflow run: `49743939812`
- Job: `153238946995`
- Conclusão: `success`
- Artefato: `16974595711`, `borromean-stage583czu-global-f5-c8-holonomy`
- SHA-256 ZIP: `bcaa70bf569b398f5c855bd6724e40f44d90b7b2dc64df60a494ec8874588d74`
- SHA-256 JSON: `67aa6d01080a9e7c67ba0ca9f958eb51c4a5c48db9cb5117f6dd595028227fc3`
- Certificado: `certificados/borromean_stage583czu_global_f5_c8_holonomy.json`

Uma segunda execução foi disparada por commit separado para testar reprodutibilidade; ela deverá ser confrontada com os mesmos totais antes de elevar o status para homologação por duplicação independente.

## Interpretação e limites

O resultado é um censo exato da holonomia algébrica dos ciclos (C_8) na **matriz rotulada fornecida**, com coeficientes em (mathbb F_5^*). A invariância sob reescala diagonal é uma propriedade de gauge da expressão algébrica; não implica, por si só, invariância sob movimentos de Reidemeister ou equivalência topológica de enlaces. Portanto, **não se afirma que a distribuição obtida seja um invariante topológico do enlace Borromeano**.

## Próxima etapa

A etapa CZ.3-V deverá estudar a estabilidade e a estrutura da distribuição sob transformações de gauge e sob representações equivalentes da mesma estrutura de dados, separando cuidadosamente invariância algébrica, invariância combinatória e eventual invariância topológica. Qualquer passagem para uma afirmação topológica dependerá de uma demonstração independente que relacione a matriz e sua holonomia às operações topológicas admissíveis.

## Reprodutibilidade independente — homologação final

A segunda execução foi concluída sobre o mesmo commit de código e a mesma fonte auditada, em execução CI separada:

- Workflow run: `49746044959`
- Job: `153245818713`
- Conclusão: `success`
- Artefato: `16974608026`
- SHA-256 ZIP: `b3ce4de5abc250e3166bcf41fc1d01ab9f140ec352f8677a8ffca90276253fde`
- SHA-256 JSON: `3c92f1a69bd624130d38a6492c41be5ada12ff33e49c6bf8dced25687cafb405`
- Tempo: 498.818 ms
- Pico RSS: 1.050.540 KiB

O JSON do segundo artefato foi extraído e conferido. As duas execuções coincidem exatamente em todos os totais centrais: 35.294 componentes, 188.735.227 caminhos, 41.436.748 pares de extremos, 747.421.394 junções candidatas, 10.000 verificações pelo oráculo direto, 629.743.355.272 decomposições válidas, 157.435.838.818 ciclos C8, 98.306.121.241 ciclos na classe {1,4} e 59.129.717.577 na classe {2,3}. Também coincidem as métricas de maior componente e junções máximas. Tempo e RSS variam entre execuções, como esperado.

**Conclusão:** CZ.3-U está homologada com reprodutibilidade independente. A homologação certifica o censo algébrico da matriz rotulada, não um invariante topológico do enlace.
