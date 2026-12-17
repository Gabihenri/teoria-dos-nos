# Etapa 583-CZ.3-AH.7.374 — colagem de apresentações CW por componentes de fronteira

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Pergunta

Dadas duas apresentações CW finitas de superfícies compactas com fronteira, quando a identificação de componentes circulares da fronteira produz uma apresentação CW bem definida, e como controlar as células e a característica de Euler do quociente?

## Dados de entrada

Cada complexo é fornecido por:
- conjunto finito de vértices;
- arestas orientadas por seus extremos;
- palavras de incidência das 2-células;
- componentes de fronteira como ciclos orientados de vértices e arestas.

Cada ciclo de fronteira deve ser um subcomplexo circular: a aresta (e_i) liga (v_i) a (v_{i+1}), índices módulo (n). Componentes distintas devem ser disjuntas como subcomplexos.

## Colagem reversora

Para componentes de mesmo número (n) de arestas e deslocamento (s), a aplicação simplicial reversora é:
[
v_i^{(L)}\sim v_{s-i}^{(R)},qquad
e_i^{(L)}\sim e_{s-i-1}^{(R)},
]
com índices módulo (n). A segunda identificação reverte a orientação da aresta, pois o extremo inicial de (e_i^{(L)}) corresponde ao extremo final da aresta direita identificada.

A implementação usa união–busca para classes de vértices e arestas, verifica a compatibilidade dos extremos no quociente e reescreve as palavras de incidência das faces com os novos identificadores e sinais. As 2-células dos dois lados permanecem distintas; apenas células da fronteira são identificadas.

## Justificativa topológica

A fronteira escolhida é um subcomplexo CW. Uma aplicação simplicial que leva vértices a vértices e arestas a arestas, respeitando incidências, é uma aplicação celular. O quociente de dois complexos CW pela identificação de subcomplexos via homeomorfismo celular herda uma estrutura CW: as células não pertencentes ao subcomplexo são mantidas e as células identificadas passam a formar células do quociente.

A estrutura resultante pode não ser regular, pois as aplicações de incidência das faces podem percorrer células identificadas mais de uma vez. Isso não impede que seja uma apresentação CW.

Como cada componente colada é um círculo, (chi(S^1)=0). Para (k) colagens disjuntas:
[
chi(X\cup Y)=\chi(X)+\chi(Y)-k\chi(S^1)
=\chi(X)+\chi(Y).
]
O verificador calcula a característica diretamente a partir das células do quociente e compara com a soma das características de entrada.

## Exemplos

1. **Dois discos colados pela fronteira:** a saída tem 4 vértices, 4 arestas e 2 faces; (chi=2), compatível com uma esfera.
2. **Anel quadrilateral colado a um disco por uma das fronteiras:** a saída tem 8 vértices, 12 arestas e 5 faces; (chi=1), e a outra componente de fronteira do anel permanece sem colagem.
3. **Dois anéis colados pelas duas fronteiras:** a saída tem 8 vértices, 16 arestas e 8 faces; (chi=0), compatível com uma superfície fechada de característica de Euler zero. A identificação combinatória, isoladamente, não substitui a classificação orientável/não orientável do resultado.
4. Os quatro deslocamentos cíclicos no caso quadrilateral são testados; todos preservam a característica de Euler.

## Implementação

- `scripts/verify_stage583cz3ah7_374_boundary_cw_gluing.py`
- `scripts/tests/test_stage583cz3ah7_374_boundary_cw_gluing.py`
- `.github/workflows/verify-stage583cz3ah7-374.yml`

A suíte cobre discos, anel mais disco, colagem de duas fronteiras, deslocamentos cíclicos, compatibilidade dos extremos, subdivisões desiguais, deslocamentos inválidos e prevenção de reutilização de uma componente.

## Estado epistemológico e limites

**Demonstrado pelo argumento celular:** colar dois complexos CW ao longo de subcomplexos circulares por um homeomorfismo celular produz um quociente CW. A regularidade não é garantida.

**Verificado pelo código (escopo finito):** os identificadores e as incidências são coerentes nos exemplos; as palavras das faces são reescritas no quociente; a contagem de Euler coincide com a soma das características de entrada.

**Ainda aberto:** a integração automática desta rotina com a saída completa de AH.7.373; a normalização de subdivisões desiguais por refinamento comum; colagens que identifiquem mais do que uma componente de fronteira de modo não disjunto; e a classificação da orientabilidade e do gênero do resultado em todos os casos.

## CI

A homologação computacional depende da execução bem-sucedida do verificador e da suíte de testes do workflow AH.7.374. A CI não é usada como substituto da justificativa topológica geral acima.


## Homologação computacional

- [Execução 50049695471](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50049695471) — sucesso.
- [Execução 50049741303](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50049741303) — sucesso, após o registro do diário.
- O verificador principal e a suíte de testes passaram nas duas execuções.
- A suíte contém 12 casos efetivos, incluindo os quatro deslocamentos cíclicos.
- Escopo homologado: colagem celular de fronteiras circulares com subdivisões iguais e exemplos finitos descritos nesta etapa.
