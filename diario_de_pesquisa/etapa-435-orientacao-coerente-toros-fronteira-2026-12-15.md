# Etapa 435 — orientação coerente dos toros de fronteira — 15/12/2026

## Objetivo

Construir uma orientação combinatória explícita em cada uma das três triangulações de fronteira e certificar o ciclo fundamental integral correspondente.

## Método

Cada 2-simplexo da subdivisão baricêntrica é uma cadeia ordenada (v<e<f). Sua fronteira simplicial é
[
[e,f]-[v,f]+[v,e].
]
Em cada aresta da fronteira, exigimos que as contribuições dos dois triângulos incidentes se cancelem. Isso propaga sinais (s_f\in\{+1,-1\}) por todo o grafo dual dos triângulos. Atribuímos (+1) ao primeiro triângulo na ordem determinística, escolhendo uma das duas orientações possíveis.

## Critérios

- Cada aresta deve incidir em exatamente dois triângulos distintos.
- A propagação deve ser consistente em todo o componente.
- O grafo dual deve ser conexo.
- A soma assinada dos triângulos deve ter fronteira integral nula.

## Interpretação e limite

Uma orientação interna coerente não é automaticamente a orientação induzida pela orientação ambiente do núcleo nem a orientação escolhida no diagrama do enlace. O sinal absoluto continua arbitrário até uma comparação com a orientação ambiente. A etapa não calcula ainda a forma de interseção meridiano–longitude.

**Status:** aguardando execução do verificador.
