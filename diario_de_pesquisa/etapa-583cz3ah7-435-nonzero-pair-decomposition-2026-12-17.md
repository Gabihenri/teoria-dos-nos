# Etapa 583-CZ.3-AH.7.435 — decomposição dos pares com resíduos não nulos

Data: 17/12/2026  
Frente: Teoria dos Nós  
Repositório: `Gabihenri/teoria-dos-nos`  
Branch: `main`

## Motivação

A AH.7.434 homologou o censo de 578 cenários e localizou 15 resíduos escalares não nulos em oito pares. Esta etapa torna esses oito pares explicitamente auditáveis, registrando, para cada um, todas as direções válidas, os resíduos não nulos, a classe geométrica e a separação entre custo primário e escore secundário.

## Método

- Reutilizar os registros exatos da AH.7.429, sem recalcular por aproximação.
- Canonicalizar cada par de arestas mantendo cada incremento/decremento associado à sua aresta original.
- Agrupar os cenários por par, mantendo cenários com resíduos nulos dentro dos pares selecionados.
- Calcular descritores geométricos com a árvore-base AH.421 via classificador da AH.7.434.
- Produzir contagens direcionais e contagens separadas de resíduos primários/secundários.
- Exigir consistência com os totais homologados da AH.7.434: 15 cenários não nulos e oito pares.

## Arquivos

- Verificador: `scripts/verify_stage583cz3ah7_435_nonzero_pair_decomposition.py`
- Testes: `scripts/tests/test_stage583cz3ah7_435_nonzero_pair_decomposition.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-435.yml`

## Resultados e homologação

CI **50082569600** concluída com sucesso; cálculo integral e dois testes aprovados.

Foram encontrados exatamente oito pares distintos responsáveis por 15 cenários com pelo menos um resíduo escalar não nulo. Os 578 cenários válidos e 34 excluídos mantêm consistência com AH.7.429/AH.7.434.

| Par de arestas | Classe relativa à árvore AH.421 | Cenários não nulos | Direções não nulas |
|---|---|---:|---|
| (0,1)–(0,2) | corda–árvore; ciclo 4; posição 0 | 2 | --, -+ |
| (0,1)–(1,3) | corda–árvore; ciclo 4; posição 2 | 2 | -+, ++ |
| (0,1)–(2,3) | corda–árvore; ciclo 4; posição 1 | 3 | --, -+, ++ |
| (0,2)–(0,4) | corda–árvore; ciclo 3; posição 0 | 1 | +- |
| (4,5)–(5,7) | corda–árvore; ciclo 4; posição 0 | 1 | +- |
| (0,2)–(1,3) | árvore–árvore; distância mínima 1 | 2 | -+, ++ |
| (0,2)–(2,3) | árvore–árvore; distância mínima 0 | 2 | -+, ++ |
| (1,3)–(2,3) | árvore–árvore; distância mínima 0 | 2 | +-, ++ |

Detalhes dos resíduos por par:
- (0,1)–(0,2): secundário −4 em -- e +4 em -+.
- (0,1)–(1,3): secundário −6 em -+ e +2 em ++.
- (0,1)–(2,3): custo primário +1 em -- e ++; secundário −4 nessas duas direções e −8 em -+.
- (0,2)–(0,4): custo primário −1 em +-; secundário zero.
- (0,2)–(1,3): secundário −2 em -+ e +2 em ++.
- (0,2)–(2,3): secundário −4 em -+ e +4 em ++.
- (1,3)–(2,3): secundário +2 em +- e ++.
- (4,5)–(5,7): secundário −1 em +-.

Totais por classe entre os pares selecionados:
- Corda–árvore: 9 cenários não nulos; dois cenários com resíduo no custo primário.
- Árvore–árvore: 6 cenários não nulos; nenhum resíduo no custo primário.
- Corda–corda: nenhum dos oito pares selecionados; AH.434 mostrou zero resíduos escalares nessa classe completa.

Interpretação:
1. Os oito pares têm ao menos uma aresta da árvore AH.421, em concordância com a localização estrutural AH.430.
2. Os cinco pares corda–árvore têm a aresta de árvore pertencente ao ciclo fundamental da corda, conforme AH.431.
3. A presença de pares árvore–árvore, inclusive um par sem endpoint comum e com distância mínima 1, mostra que a localização dos resíduos não se reduz a cordas.
4. A direção e o sinal variam entre pares com geometria parecida; por exemplo, os dois pares ciclo 4/posição 0 apresentam sinais opostos no escore secundário em -- e -+ versus a direção +- do outro par. A geometria resumida não determina sozinha os resíduos.
5. Trata-se de auditoria exata de oito pares numa única árvore-base e num grafo finito. Não se infere causalidade, probabilidade, invariância topológica ou lei universal.

**Homologação:** CI 50082569600 — sucesso; 2 testes aprovados.

## Estado

AH.7.435 homologada. Próxima etapa: estudar a estrutura de incidência entre os oito pares e as arestas envolvidas, identificar subgrafos de suporte e verificar se os 15 cenários se concentram em uma região combinatória específica da árvore AH.421. A análise deve comparar incidência, distância e tipo de aresta sem assumir causalidade.

## Escopo lógico

Esta etapa descreve oito pares dentro de um grafo ponderado finito e de uma árvore-base fixa. A direção é ordenada pela ordem canônica das arestas; a canonicalização preserva a associação entre aresta e sinal da perturbação. Nenhuma conclusão probabilística, causal, topológica ou universal é inferida.
