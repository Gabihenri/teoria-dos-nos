# Etapa 583-CZ.3-AH.7.446 — transições individuais entre classes geométricas

Data: 17/12/2026  
Frente: Teoria dos Nós  
Repositório: `Gabihenri/teoria-dos-nos`  
Branch: `main`

## Pergunta

A coincidência das distribuições agregadas observada na AH.445 significa que os mesmos pares individuais permanecem nas mesmas classes geométricas quando se troca a árvore primária de referência?

## Hipótese operacional

As marginais agregadas podem coincidir mesmo que alguns pares mudem de classe. A etapa constrói uma matriz de transição par a par entre a classificação relativa à árvore selecionada AH.421 e a classificação relativa à outra minimizadora primária certificada em AH.420.

## Método

1. Reutilizar os 578 registros residuais fixos de AH.429.
2. Classificar cada um dos 153 pares pela árvore selecionada AH.421 e pela árvore primária alternativa AH.420.
3. Construir matriz de transição entre árvore–árvore, corda–árvore e corda–corda, contando cada par uma única vez.
4. Identificar explicitamente pares cuja classe muda e aqueles cuja classe permanece.
5. Para cada par, conservar o número de cenários e a partição de resíduos nos quatro estados (nenhum, apenas primário, apenas secundário, ambos).
6. Verificar conservação de 153 pares, 578 cenários e 15 cenários residuais não nulos.

## Limites

A análise é um cruzamento determinístico entre duas classificações no mesmo grafo finito. Não recalcula resíduos nem valores lexicográficos. Mudança ou estabilidade de classe não equivale a invariância topológica, causalidade, probabilidade ou universalidade.

## Arquivos

- Verificador: `scripts/verify_stage583cz3ah7_446_pair_class_transitions.py`
- Testes: `scripts/tests/test_stage583cz3ah7_446_pair_class_transitions.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-446.yml`

## Estado inicial

Implementação publicada; aguardando execução integral e testes unitários pela CI dedicada. Nenhuma conclusão sobre a quantidade de pares que mudam de classe será afirmada antes da saída validada.


## Primeiro ciclo de validação e correção

A primeira CI (`50089924928`) executou o verificador, mas encontrou uma falha na asserção da matriz de transição: a implementação estava incrementando a matriz uma vez por cenário (578 observações), embora a matriz devesse contar cada par apenas uma vez (153 unidades). A falha foi de agregação/contabilidade, não do cálculo das classes ou dos resíduos.

Correção publicada no commit `4e5e052081e7269205491d75b5e94364a8066bf2`: a transição agora é contabilizada no laço de pares únicos, após a agregação dos cenários de cada par. A nova execução integral e os testes unitários são necessários antes de qualquer conclusão científica.


## Resultado homologado — CI 50090271550

A execução integral e os quatro testes unitários foram aprovados. Run: https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50090271550. Job: 154434270858. Commit validado: 4e5e052081e7269205491d75b5e94364a8066bf2.

Conservação confirmada: 153 pares, 578 cenários e 15 cenários residuais não nulos. A matriz de transição par a par (linhas = árvore selecionada AH.421; colunas = árvore alternativa) foi:

| Classe inicial → final | Pares |
|---|---:|
| Árvore–árvore → árvore–árvore | 15 |
| Árvore–árvore → corda–árvore | 6 |
| Corda–árvore → árvore–árvore | 6 |
| Corda–árvore → corda–árvore | 61 |
| Corda–árvore → corda–corda | 10 |
| Corda–corda → corda–árvore | 10 |
| Corda–corda → corda–corda | 45 |

Assim, 32 pares mudaram de classe e 121 permaneceram na mesma classe. Não houve transições diretas árvore–árvore ↔ corda–corda. As marginais agregadas continuam iguais às AH.445, mas a matriz mostra que essa igualdade esconde reclassificações individuais: 12 pares passaram entre árvore–árvore e corda–árvore; 20 passaram entre corda–árvore e corda–corda.

Os resíduos continuam sendo os mesmos registros fixos de AH.429; a classificação mudou, não os valores residuais. Esta conclusão é estritamente descritiva para as duas árvores primárias examinadas no grafo finito em estudo. Não demonstra invariância topológica, causalidade, probabilidade nem universalidade.

### Homologação

- Verificador: sucesso.
- Testes unitários: 4/4 aprovados.
- Conservação: 153 pares, 578 cenários, 15 cenários residuais.
- AH.7.446 homologada.


## Auditoria estrutural complementar da diferença simétrica das árvores

A diferença simétrica entre as árvores AH.421 e alternativa é formada pelas arestas (0,1) e (2,3). A partir dos 153 registros de pares da própria saída homologada, foi feita uma tabulação complementar de incidência dessas duas arestas:

- 33 pares contêm pelo menos uma das duas arestas trocadas;
- 32 desses 33 pares mudam de classe;
- o único par incidente que não muda de classe é ((0,1),(2,3)), classificado como corda–árvore nas duas árvores;
- os outros 120 pares não contêm nenhuma das arestas trocadas e nenhum deles muda de classe.

Portanto, neste censo específico, todas as 32 reclassificações estão associadas à incidência de ao menos uma aresta da diferença simétrica. Trata-se de uma associação combinatória exata no conjunto finito examinado, não de uma afirmação causal ou de um teorema geral. O par formado pelas duas arestas trocadas é um caso de controle particularmente informativo: ambas as arestas mudam de papel relativo à árvore, mas a classe conjunta do par permanece corda–árvore.

Esta auditoria deriva da saída integral da CI homologadora; deverá ser convertida em verificador independente e testes dedicados na etapa seguinte antes de ser tratada como certificado reprodutível autônomo.
