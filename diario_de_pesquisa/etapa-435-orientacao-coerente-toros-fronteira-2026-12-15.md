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


## Execução verificada

- GitHub Actions run [49530461368](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49530461368), job `verify-stage435`: **success**.
- Componente 1: 24 triângulos, 24 arestas; cada aresta tem exatamente duas incidências.
- Componente 2: 144 triângulos, 216 arestas; cada aresta tem exatamente duas incidências.
- Componente 3: 24 triângulos, 24 arestas; cada aresta tem exatamente duas incidências.
- Nos três casos, a propagação de sinais foi consistente, o grafo dual foi conexo e a soma assinada dos triângulos teve fronteira integral exatamente zero.

**Conclusão verificada:** as três superfícies de fronteira são orientáveis e os certificados contêm ciclos fundamentais integrais explícitos. A escolha de sinal é interna e determinística; ainda não foi comparada à orientação ambiente do núcleo. Portanto, não se atribui ainda sinal absoluto à interseção meridiano–longitude.
