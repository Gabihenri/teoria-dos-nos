# Etapa 583-CZ.3-AH.7.370 — quociente celular com orientação de arestas explícita

**Data:** 17/12/2026  
**Branch:** `research/ah7-370-oriented-cellular-sewing`.

## Motivação e correção conceitual

A AH.7.369 certifica a anti-equivariância entre ciclos de fronteira ribbon, mas não constrói o quociente celular. Ao preparar essa construção, aparece uma sutileza que precisa ser tratada antes de qualquer homologação: os identificadores de arestas possuem orientações-base arbitrárias. Portanto, não se pode inverter mecanicamente todos os sinais das incidências da segunda patch.

Se as referências de fronteira selecionadas são ((e_A,s_A)) e ((e_B,s_B)), a colagem reversora identifica o início de (e_A) com o fim de (e_B) e o fim de (e_A) com o início de (e_B). Logo, a orientação-base de (e_B), expressa na orientação-base do representante (e_A), recebe o fator
[
oxed{epsilon(e_B	o e_A)=-s_A s_B.}
]
Uma incidência ((e_B,t)) em uma face da patch B é, portanto, transportada como ((e_A,tepsilon)). O fator depende dos sinais efetivos das duas referências de fronteira.

## Construção

A AH.7.370 implementa, para duas cellulações poligonais orientadas:
1. união dos vértices de fronteira por uma estrutura de classes de equivalência;
2. identificação de cada par de arestas de fronteira;
3. escolha da aresta de A como representante da classe de arestas;
4. transporte de todas as incidências de faces usando o fator de orientação correto;
5. preservação das componentes de fronteira não selecionadas;
6. verificação de caminhadas fechadas, incidências de face e compatibilidade de orientação;
7. recálculo de (V,E,F,b,chi) e (g), sob as hipóteses de superfície conexa orientável.

## Resultado de referência

Duas cópias de um disco quadrangular coladas pela fronteira produzem:
[
V=4,quad E=4,quad F=2,quad b=0,quadchi=2,quad g=0.
]
A implementação também testa mudanças arbitrárias na orientação-base de arestas, todos os deslocamentos cíclicos da costura, a sobrevivência de fronteiras não selecionadas e a conectividade das patches e do quociente.

## Limites

- É uma construção de quociente de cellulações poligonais, não uma reconstrução automática de qualquer superfície CW.
- Exige ciclos de fronteira com o mesmo número de lados; subdivisão comum ainda deve ser fornecida explicitamente.
- Não constrói diretamente o quociente de ((D,\alpha,\sigma)) de um mapa ribbon.
- Não reconhece diagramas de nós, movimentos de Reidemeister ou invariantes.
- O cálculo do gênero pressupõe que a superfície resultante seja conexa e orientável; a implementação verifica coerência local das incidências, mas não substitui uma prova geométrica geral da hipótese de superfície.

## Arquivos

- `scripts/verify_stage583cz3ah7_370_oriented_cellular_sewing.py`
- `scripts/tests/test_stage583cz3ah7_370_oriented_cellular_sewing.py`
- `.github/workflows/verify-ah7-370-oriented-cellular-sewing.yml`

**CI homologada:** execução GitHub Actions `50187720740` concluída com sucesso; verificador principal aprovado e 11 testes passaram em 0,12 s. A homologação limita-se ao escopo computacional declarado; revisão matemática e integração à `main` continuam pendentes.
