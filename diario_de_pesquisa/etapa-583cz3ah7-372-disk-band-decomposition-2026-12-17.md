# Etapa 583-CZ.3-AH.7.372 — decomposição em discos de vértice e bandas

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Pergunta

Como enriquecer o mapa ribbon ((D,\alpha,\sigma)) para registrar não apenas os ciclos de fronteira, mas a construção topológica da superfície espessada?

## Construção

Para cada ciclo de `sigma`, cria-se um disco de vértice (0-handle) com uma sequência cíclica de intervalos de fixação, um para cada dart incidente, alternados com arcos livres da fronteira. A ordem dos intervalos é exatamente a ordem cíclica dada por `sigma`.

Para cada par de `alpha`, cria-se uma banda retangular (1-handle). Seus dois lados curtos são fixados nos intervalos correspondentes aos dois darts do par. Os dois lados longos permanecem expostos na fronteira. Na categoria de mapas ribbon orientáveis, a banda é untwisted; a orientação da superfície determina a compatibilidade das fixações.

A saída registra:
- discos de vértice e sua ordem cíclica;
- bandas e seus dois extremos;
- correspondência entre cada extremo de banda e o intervalo do disco;
- lados livres das bandas;
- ciclos de fronteira `phi = sigma o alpha`;
- contagem de Euler e gênero.

## Justificativa topológica

A construção de uma superfície ribbon como vizinhança regular de um grafo é, por definição, feita por discos em vértices e bandas em arestas, fixadas segundo a ordem cíclica. Portanto, o registro reproduz a construção padrão do espessamento orientável do grafo ribbon; não é uma inferência a partir da fronteira apenas.

A contagem de Euler é compatível com a decomposição por handles: cada disco contribui (+1); cada banda, fixada por dois intervalos disjuntos, contribui (-1). Assim,
[
\chi=V-E.
]
O número de componentes de fronteira continua sendo o número de ciclos de `phi`; para uma superfície conexa orientável,
[
\chi=2-2g-b.
]

## Exemplos exatos

1. **Disco:** dois discos de vértice e uma banda-ponte. (V=2), (E=1), (b=1), (chi=1), (g=0).
2. **Anel:** um disco e uma banda de laço não torcida. (V=1), (E=1), (b=2), (chi=0), (g=0).
3. **Toro com um vértice e duas bandas:** rotação ((a,b,A,B)), com emparelhamentos ((a,A)), ((b,B)). (V=1), (E=2), (b=1), (chi=-1), (g=1).

Em todos os exemplos, cada dart aparece exatamente uma vez como intervalo de fixação de um disco e uma vez como extremo de uma banda.

## Implementação e testes

- `scripts/verify_stage583cz3ah7_372_disk_band_decomposition.py`
- `scripts/tests/test_stage583cz3ah7_372_disk_band_decomposition.py`
- `.github/workflows/verify-stage583cz3ah7-372.yml`

Os testes cobrem os três tipos de superfície, preservação da ordem cíclica, incidências disco–banda, dois lados livres por banda, contagem de Euler e rejeição de grafos ribbon desconexos ou entradas inválidas.

## Limite epistemológico

**Construído:** uma decomposição explícita em blocos/handles de discos e bandas, que registra a superfície ribbon espessada com suas fixações.

**Justificado pela construção padrão:** o espaço obtido é a vizinhança regular orientável do grafo ribbon codificado por ((D,\alpha,\sigma)).

**Ainda não realizado:** achatar todos os blocos em uma única apresentação poligonal CW global com mapas de colagem de vértices e arestas totalmente enumerados; nem compor automaticamente essa estrutura com o quociente CW da AH.7.365 para colagens entre patches. A saída é uma decomposição por handles (e admite subdivisão celular), não uma alegação de que todas as incidências já foram reduzidas a um único complexo CW regular.

## CI

A homologação depende do workflow AH.7.372 e de seus testes. O escopo da CI é a integridade combinatória dos blocos e dos exemplos; a justificativa topológica é a construção padrão de espessamento ribbon e não é provada pela execução do código.

**Estado:** decomposição disco–banda implementada; achatamento CW global e colagem geral entre patches permanecem abertos.


## Homologação computacional

- Execução inicial: [50048945295](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50048945295) — sucesso.
- Execução após o registro no diário: [50048979521](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50048979521) — sucesso.
- O verificador executou os três exemplos de referência; a suíte específica contém 8 testes aprovados.
- A CI confirma a integridade dos dados de blocos e incidências para os exemplos. Não amplia o escopo topológico descrito acima.

**Estado:** homologada computacionalmente para a decomposição por discos e bandas de mapas ribbon conexos orientáveis.
