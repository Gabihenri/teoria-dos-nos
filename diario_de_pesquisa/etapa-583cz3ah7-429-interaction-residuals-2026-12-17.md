# Etapa 583-CZ.3-AH.7.429 — resíduos de interação centrados no perfil-base

Data: 17/12/2026  
Frente: Teoria dos Nós  
Repositório: `Gabihenri/teoria-dos-nos`  
Branch: `main`

## Pergunta

A não separabilidade observada na AH.7.428 também aparece como desvio quantitativo da aditividade dos observáveis escalares? Em particular, qual é o resíduo de interação das duas perturbações para o custo primário da MST e para o mínimo secundário?

## Definição operacional

Para cada cenário simultâneo admissível, sejam (P) o valor no par, (A) e (B) os valores das duas perturbações isoladas correspondentes e (0) o valor-base. Define-se o resíduo centrado:

[
I=P-A-B+0.
]

São calculados separadamente:
- (I_C), para o custo primário da MST;
- (I_S), para o escore secundário mínimo.

O resíduo zero significa aditividade nesse observável e nesse cenário, relativamente ao perfil-base. Resíduo positivo ou negativo indica desvio discreto da aditividade nessa escala. Não é derivada, probabilidade nem efeito causal.

## Implementação

- Verificador: `scripts/verify_stage583cz3ah7_429_interaction_residuals.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_429_interaction_residuals.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-429.yml`.
- A rotina reutiliza os perfis completos já calculados pela AH.7.428 e compara os resíduos dos dois observáveis escalares.
- CI: [50077508645](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50077508645) — em execução no momento desta abertura.

## Escopo e limites

A análise usa os 578 cenários admissíveis do grafo ponderado finito de 8 vértices e 18 arestas, com perturbações discretas unitárias em pares de arestas. Os resultados não se generalizam automaticamente para outras redes, outros pesos, perturbações contínuas ou invariantes topológicos. Os observáveis escalares não capturam, por si só, a identidade das árvores minimizadoras; por isso, esta etapa complementa, mas não substitui, a comparação de perfis completos da AH.7.428.

Nenhum resultado numérico ou homologação é declarado antes da conclusão da CI e da inspeção de seus logs.

## Extração preliminar dos perfis AH.7.428

A partir dos 578 registros completos já emitidos pela CI AH.7.428, foi feita uma extração independente dos resíduos pela fórmula acima. A CI própria da AH.7.429 ainda está em execução; estes números são, portanto, resultados preliminares derivados dos registros-fonte, aguardando a reprodução pelo novo verificador e os testes.

| Observável | Resíduo zero | Resíduo positivo | Resíduo negativo | Faixa |
|---|---:|---:|---:|---:|
| Custo MST | 575 | 2 | 1 | −1 a +1 |
| Mínimo secundário | 564 | 6 | 8 | −8 a +4 |

Distribuições completas:
- Custo MST: (I_C=0) em 575 cenários; (I_C=+1) em 2; (I_C=-1) em 1.
- Mínimo secundário: (I_S=0) em 564; (+2) em 4; (+4) em 2; (-1) em 1; (-2) em 1; (-4) em 4; (-6) em 1; (-8) em 1.
- Ambos os resíduos são simultaneamente zero em 563 cenários.
- Pelo menos um dos dois resíduos é não nulo em **15/578** cenários (2,60%).
- Os cenários com algum resíduo não nulo concentram-se em **8 pares** distintos de arestas.
- Na classificação por relação com a árvore AH.421, os 15 casos são: 9 com uma aresta da árvore e uma externa; 6 com duas arestas da árvore; nenhum com duas arestas externas.

Leitura preliminar: a não separabilidade do perfil lexicográfico completo AH.7.428 é muito mais frequente do que a não aditividade destes dois observáveis escalares. Em 563 cenários, ambos os valores escalares são aditivos apesar de o perfil completo continuar não separável. Isso evidencia que custo e escore secundário, isoladamente, não identificam toda a estrutura das árvores minimizadoras e suas multiplicidades.

A conclusão acima permanece limitada aos observáveis escalares definidos e ao conjunto finito de cenários. A homologação formal da AH.7.429 depende da CI própria.

## Homologação e resultados reproduzidos pela CI

CI principal: [50077508645](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50077508645) — concluída com sucesso. O cálculo exaustivo terminou e os quatro testes automatizados passaram (`Ran 4 tests ... OK`). A extração abaixo foi refeita diretamente dos 578 registros emitidos pelo próprio job aprovado.

- Candidatos: 612; admissíveis: **578**; excluídos: **34**.
- Resíduo do custo MST: (I_C=-1) em 1 cenário, (0) em 575 e (+1) em 2.
- Resíduo do mínimo secundário: (-8) em 1, (-6) em 1, (-4) em 4, (-2) em 1, (-1) em 1, (0) em 564, (+2) em 4 e (+4) em 2.
- Distribuição conjunta ((I_C,I_S)): ((0,0)): **563**; ((0,-4)): 2; ((0,+4)): 2; ((0,-6)): 1; ((0,+2)): 4; ((0,-8)): 1; ((+1,-4)): 2; ((-1,0)): 1; ((0,-2)): 1; ((0,-1)): 1.
- Pelo menos um resíduo não nulo: **15/578 (2,60%)**, em **8 pares** distintos.
- Os três cenários com (I_C\ne0) são: arestas (0,1)–(2,3) com deltas (−1,−1) e (+1,+1), ambos (I_C=+1,I_S=-4); e arestas (0,2)–(0,4), deltas (+1,−1), com (I_C=-1,I_S=0).

Pares distintos com pelo menos um resíduo escalar não nulo:
1. (0,1)–(0,2)
2. (0,1)–(1,3)
3. (0,1)–(2,3)
4. (0,2)–(0,4)
5. (0,2)–(1,3)
6. (0,2)–(2,3)
7. (1,3)–(2,3)
8. (4,5)–(5,7)

A leitura preliminar anterior fica agora confirmada pela CI: em **563** cenários, os dois observáveis escalares são aditivos, embora o perfil lexicográfico completo continue não separável segundo AH.7.428. A diferença decorre de informação estrutural do perfil completo que não é capturada pelos dois números escalares.

## Conclusão limitada

A AH.7.429 está homologada computacionalmente para o grafo finito e para as 578 perturbações admissíveis enumeradas. A conclusão é sobre resíduos discretos dos dois observáveis especificados; não é um teorema de aditividade geral, nem afirma que os perfis de árvores minimizadoras sejam aditivos quando os dois resíduos escalares são zero.
