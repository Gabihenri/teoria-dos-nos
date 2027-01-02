# AH.7.894 — busca limitada de perturbações racionais do filme PL

**Data:** 02/01/2027  
**Estado:** implementação integrada; primeira execução CI em andamento.  
**Escopo:** somente Teoria dos Nós / TN-V-008. AH.854 permanece não homologada; Wh(C15) permanece em aberto.

## 1. Família efetivamente implementada

O gerador usa a família
[
P_i(t)=P_i(0)+t(P_i(1)-P_i(0))+t(1-t)Q_i,
]
com (Q_iinmathbb Q^2) constante por vértice e (Q_i=(0,0)) nos seis extremos marcados. Logo, (P_i(0)), (P_i(1)) e os seis extremos permanecem exatamente iguais aos dados de AH.7.833/AH.7.834. Esta primeira rodada restringe (Q_i(t)) a vetores constantes racionais; não cobre polinômios gerais (Q_i(t)).

Arquivo: `verificadores/tn_v_008_rational_perturbation_search.py`.

## 2. Certificação exata pretendida

Para cada candidato, o verificador constrói polinômios de orientação com coeficientes racionais e usa contagem exata de raízes de Sturm/SymPy em ((0,1)), sem amostragem temporal. A busca rejeita conservadoramente o candidato se qualquer determinante de orientação relevante tiver raiz no intervalo, inclusive raízes que talvez fossem geometricamente inofensivas.

São examinados:
- pares de segmentos de fios distintos (todos os pares de fios e segmentos);
- pares não adjacentes de segmentos do mesmo fio;
- determinantes de virada de triplas consecutivas, para detectar colinearidade/degeneração local.

Se todos os determinantes permanecerem não nulos, seus sinais são constantes em ((0,1)); com a checagem dos estados iniciais, isso certifica a estabilidade das relações de incidência projetada para a subdivisão testada. A separação vertical constante continua (z_A=2,z_B=1,z_C=0), preservando a ordem over/under onde os cruzamentos projetados persistem.

**Ressalva:** esta primeira versão ainda é uma busca conservadora por não anulação de determinantes; um resultado positivo precisará ser acompanhado por uma contagem endpoint-inclusive independente de exatamente um cruzamento por par e auditoria espacial completa. O script não declara sucesso topológico apenas com ausência de raízes.

## 3. Parâmetros racionais da busca limitada

Seis candidatos determinísticos:
1. controle nulo (referência);
2. padrão alternado, escala 1;
3. padrão alternado, escala 2;
4. padrão linear, escala 1;
5. padrão quadrático, escala 1;
6. padrão quadrático, escala 2.

As coordenadas (Q_i) são geradas por fórmulas racionais explícitas no script, e os extremos recebem vetor nulo. A CI imprime, por candidato, modo, escala, número de polinômios, quantos ficaram livres de raízes e a primeira obstrução (fio/par, segmentos e determinante).

## 4. Execução e classificação epistemológica

Workflow: `.github/workflows/tn-v-008-rational-perturbation-search.yml`. Primeira execução: AH.7.894 run 1, ID `53271054955`, commit `d2b6a6fd5ec2f27fbb54ea0c7c6afee73de6c7bf`. No momento do registro, a instalação de SymPy estava em andamento; nenhum resultado de candidato foi inferido antecipadamente.

- **Demonstrado:** preservação algébrica dos estados inicial/final e dos extremos pela forma (t(1-t)Q_i); coeficientes racionais do gerador.
- **A verificar computacionalmente:** contagens exatas de raízes e os resultados individuais dos seis candidatos.
- **Em aberto:** existência de candidato que satisfaça simultaneamente ausência de contatos, um cruzamento endpoint-inclusive por par, ordem over/under, ausência de auto-interseções e isotopia ambiente relativa aos extremos.
- **Não inferido:** fracasso dos seis candidatos, se ocorrer, não prova inexistência de qualquer filme alternativo nem minimalidade dos 11 contatos.

AH.854 continua **NÃO HOMOLOGADA**. Wh(C15) continua **EM ABERTO**.


## 5. Primeira execução, correção estrutural e reexecução

A run 1 (`53271054955`, commit `d2b6a6fd`) passou em instalação e compilação Python, mas falhou antes de testar candidatos: o gerador assumia o mesmo número de vértices nas três subdivisões. A saída revelou cardinalidades específicas por fio, portanto essa hipótese foi removida.

A função `candidate_vectors` foi corrigida para receber uma cardinalidade independente por fio. A nova versão passou novamente por `py_compile`. As runs 2 (`53271160997`) e 3 (`53271171196`) estão executando a etapa algébrica de busca; ainda não há resultados por candidato. Nenhum candidato foi classificado como aprovado ou reprovado até a conclusão dessas execuções.


## 6. Resultados da busca limitada — runs 2 e 3

As runs 2 (`53271160997`, commit `a2f066f3`) e 3 (`53271171196`, commit `5f63ddf5`) concluíram com sucesso de execução. Ambas reportaram a mesma busca determinística:
- cardinalidades das subdivisões: A=17, B=10, C=11 vértices;
- 2.284 polinômios de orientação examinados por candidato;
- seis candidatos testados;
- zero candidatos aprovados pelo critério conservador de não anulação.

Resultados individuais:
| Candidato | Polinômios sem raízes | Primeira falha |
|---|---:|---|
| nulo, escala 0 | 1480 | inter AB, segmentos 1/0, determinante 1: 1 raiz |
| alternado, escala 1 | 1475 | inter AB, segmentos 1/0, determinante 1: 1 raiz |
| alternado, escala 2 | 1468 | inter AB, segmentos 1/0, determinante 1: 1 raiz |
| linear, escala 1 | 1482 | inter AB, segmentos 1/0, determinante 1: 1 raiz |
| quadrático, escala 1 | 1488 | inter AB, segmentos 1/0, determinante 1: 1 raiz |
| quadrático, escala 2 | 1490 | inter AB, segmentos 1/0, determinante 1: 1 raiz |

**Interpretação limitada:** a busca não encontrou candidato que satisfaça o teste suficiente implementado. Como o primeiro determinante falha no mesmo par de segmentos em todos os candidatos, é necessário inspecionar a raiz e a incidência correspondente antes de concluir que a falha representa contato proibido, em vez de cruzamento projetado persistente ou condição de fronteira. Portanto, zero aprovados não equivale a seis filmes geometricamente inválidos. A CI passou como execução do algoritmo, não como aprovação matemática de candidato.

Nenhuma conclusão de inexistência ou minimalidade é permitida. O critério será refinado para distinguir determinantes que definem um cruzamento projetado persistente dos determinantes cuja anulação produz contato degenerado.


## 7. Auditoria do diagnóstico de raízes e nova correção

As runs 4 e 5 (IDs `53271408427` e `53271419205`) concluíram com sucesso de execução, mas repetiram as seis reprovações e ainda imprimiram apenas a contagem de raízes, sem os intervalos isoladores. A revisão do código mostrou que a função `root_diagnostic` havia sido adicionada, mas seu resultado não estava conectado à mensagem `first_failure`. Portanto, não há ainda isolamento publicado da raiz comum.

Corrigi a mensagem de falha para incluir os intervalos racionais isoladores e a multiplicidade retornados pelo SymPy. A run 6 foi disparada após essa correção (commit `72bd7cd6`); aguarda-se a saída para identificar a raiz e classificar a incidência. Esta correção é de diagnóstico, não altera os candidatos nem o critério matemático. O resultado negativo anterior continua restrito ao teste conservador.

A execução Pages 5363 (`53271408442`, commit `dbf3f26b`) terminou com sucesso; ela contém o registro da busca e da primeira análise, mas antecede a correção de diagnóstico mais recente. Pages 5364, no commit `72bd7cd6`, está pendente.


## 8. Intervalos isoladores efetivamente obtidos — run 6

A run 6 (`53271558612`, commit `fc28840e`) concluiu com sucesso e agora emitiu intervalos racionais isoladores, todos com multiplicidade 1, para a primeira falha de cada candidato:

| Candidato | Intervalo racional isolador |
|---|---|
| nulo | [22471/26406, 7418/8717] |
| alternado, escala 1 | [18701/21901, 4085/4784] |
| alternado, escala 2 | [604/705, 156741/182951] |
| linear, escala 1 | [82902/97313, 82367/96685] |
| quadrático, escala 1 | [4137/4825, 19765/23052] |
| quadrático, escala 2 | [8447/9785, 13870/16067] |

Todos correspondem ao determinante 1 do par AB, segmentos 1/0, com uma raiz simples em (0,1). Esses intervalos isolam o zero de uma orientação (um extremo de um segmento sobre a reta suporte do outro), mas **não provam por si sós que os dois segmentos se intersectam no interior simultaneamente**. Para classificar contato, ainda é necessário certificar os sinais dos outros três determinantes na mesma raiz e as condições de parâmetro dos dois segmentos. Assim, a causa geométrica continua em aberto; não classificar como contato real apenas com base nesse determinante.

A run 7 (`53271567784`) repete a execução após a correção de saída; permanece em andamento. A run 6 é a primeira confirmação efetiva de intervalos isoladores no log. O critério conservador continua com zero aprovados em seis candidatos, sem conclusão de inexistência.


## 9. Classificação exata da primeira incidência — AH.7.894 (CI 53272149134)

A run 7 original (`53271567784`) foi confirmada: conclusão `success`, mas executou a versão anterior ao classificador de incidência. A run de classificação posterior `53272149134` também concluiu com sucesso, executando a versão que exige simultaneamente colinearidade do extremo e parâmetro de projeção estritamente interior ao segmento oposto.

Para os seis candidatos, a primeira raiz do determinante do par AB, segmentos 1/0, tem:
- sinais dos quatro determinantes ((-1,0,-1,-1));
- único extremo certificado sobre o segmento oposto: D;
- parâmetro de D no interior do segmento AB (projeção positiva e diferença até o extremo B positiva; denominador positivo);
- classificação: `endpoint-on-opposite-segment`;
- multiplicidade da raiz: 1.

Portanto, a primeira falha comum dos seis candidatos é **um contato degenerado inter-fios do tipo vértice–interior de segmento**, não apenas alinhamento das retas suporte. O mesmo padrão foi obtido nos seis controles (nulo, alternado 1/2, linear 1, quadrático 1/2). Cada candidato é rejeitado já por essa incidência; não foi necessário examinar outras falhas para rejeitar a condição de ausência total de contatos.

Isso permite uma conclusão limitada e segura: os seis candidatos específicos não satisfazem a ausência de contatos degenerados inter-fios. Não prova inexistência de outros (Q_i), não classifica todos os contatos possíveis em cada filme e não prova minimalidade de 11 contatos. A condição completa de um cruzamento endpoint-inclusive por par, preservação over/under em todo o intervalo, ausência global de auto-interseções e isotopia ambiente para qualquer novo candidato ainda exige certificado próprio.

A run `53272149134` é aprovação de execução do verificador, não homologação de candidato. AH.854 permanece **NÃO HOMOLOGADA**; `Wh(C15)` permanece **EM ABERTO**.


## 10. Ampliação do espaço de controles racionais (12 candidatos)

Após a classificação das seis primeiras perturbações, ampliei o gerador para mais seis controles: três perfis `independent` com escalas 1, 2 e 4, usando coeficientes modulares distintos por fio e vértice, e três perfis `sparse` nas mesmas escalas, com impulsos em vértices interiores diferentes por fio. Os extremos continuam fixos por construção. A família ainda tem (Q_i) constante em (t); não abrange polinômios gerais (Q_i(t)).

A ampliação foi commitada em `dddada07c7bb37af0a32529612f493761c868b5a`. **Os resultados dos seis novos controles ainda não foram executados/confirmados nesta nota.** A CI disparada pelo commit deverá reportar os 12 casos e o classificador exato; até essa execução, os novos seis permanecem sem classificação.


### Resultado da ampliação — CI 53272914561

A execução concluiu com sucesso e testou 12 candidatos (os seis controles iniciais mais três perfis `independent` e três `sparse`):
- `independent`: escalas 1, 2 e 4;
- `sparse`: escalas 1, 2 e 4.

**Resultado:** 12 testados; 0 aprovados. Nos seis novos candidatos, a primeira falha continua sendo a incidência no par AB, segmentos 1/0, com sinais ((-1,0,-1,-1)), extremo D certificado no interior de AB e multiplicidade um da raiz. Assim, o classificador identifica o mesmo tipo de contato vértice–interior nos seis novos casos.

O resultado estende a rejeição a esses 12 controles determinísticos. Não constitui busca exaustiva sobre todos os vetores racionais, não abrange (Q_i(t)) de grau positivo e não demonstra inexistência de filmes admissíveis. A execução bem-sucedida valida o procedimento implementado dentro do escopo, mas não prova que o classificador detecte todos os tipos de incidência possíveis em toda a família.


## 11. Extensão para (Q_i(t)) de graus 1, 2 e 3 — implementação

O gerador foi estendido para perturbações
[
P_i(t)=P_i(0)+t(P_i(1)-P_i(0))+t(1-t)Q_i(t),
]
onde cada coordenada de (Q_i(t)) é um polinômio racional. Foram implementados 12 controles: graus 1, 2 e 3; perfis independentes por fio/vértice e esparsos; escalas 1 e 3 em cada combinação. Os coeficientes dos extremos são todos zero, mantendo (P_i(0)) e (P_i(1)) exatamente.

A rotina de auditoria conserva contagens de raízes de Sturm exatas em ((0,1)) para determinantes de orientação e usa o classificador de raiz algébrica (gcd/refinamento de isoladores, sinais dos quatro determinantes e parâmetros de incidência) na primeira falha inter-fios. Os polinômios agora podem ter grau superior; a certificação continua exata, não amostral.

Commit da implementação: `d5087108c525d876d01aea38d8596ee2069a7349`. CI de busca disparada: `53273901673`. **Resultados dos 12 controles ainda pendentes**; não se atribui aprovação/reprovação antes do log integral. O verificador tem timeout de 30 minutos, e o custo algébrico pode ser maior que na busca constante.

## 12. Estado das Pages 53273717306 e 53273728241

Ambas concluíram com falha na etapa “Verificar páginas essenciais”. O último comando registrado é `test -s site/certificados/index.html`, sugerindo que o HTML de entrada dos certificados não foi gerado no caminho esperado. A causa ainda precisa ser isolada; as duas execuções não publicaram artefato e, portanto, não há artefato para inspeção. A verificação do site servido permanece a cargo do autor no navegador.


## 13. Resultado da CI de polinômios — run 53273901673

A execução terminou com sucesso. Foram testados os 12 controles (Q_i(t)) de graus 1, 2 e 3, com perfis `independent` e `sparse`, escalas 1 e 3.

| Grau | Perfil | Escala | Resultado | Primeira falha |
|---:|---|---:|---|---|
| 1 | independent | 1 | Rejeitado | AB, segmentos 1/0, determinante 1 |
| 1 | independent | 3 | Rejeitado | AB, segmentos 1/0, determinante 1 |
| 1 | sparse | 1 | Rejeitado | AB, segmentos 1/0, determinante 1 |
| 1 | sparse | 3 | Rejeitado | AB, segmentos 1/0, determinante 1 |
| 2 | independent | 1 | Rejeitado | AB, segmentos 1/0, determinante 1 |
| 2 | independent | 3 | Rejeitado | AB, segmentos 1/0, determinante 1 |
| 2 | sparse | 1 | Rejeitado | AB, segmentos 1/0, determinante 1 |
| 2 | sparse | 3 | Rejeitado | AB, segmentos 1/0, determinante 1 |
| 3 | independent | 1 | Rejeitado | AB, segmentos 1/0, determinante 1 |
| 3 | independent | 3 | Rejeitado | AB, segmentos 1/0, determinante 1 |
| 3 | sparse | 1 | Rejeitado | AB, segmentos 1/0, determinante 1 |
| 3 | sparse | 3 | Rejeitado | AB, segmentos 1/0, determinante 1 |

**Resumo:** 12 testados, 0 aprovados. Para os 12, o primeiro evento tem raiz simples, sinais exatos ((-1,0,-1,-1)) e extremo D certificado no interior do segmento AB. Classificação: `endpoint-on-opposite-segment` (contato inter-fios vértice–interior). Os isoladores racionais específicos e as contagens de polinômios livres de raízes constam no log da run `53273901673`; os números de polinômios sem raízes variam por candidato (1480–1494 de 2284).

A conclusão é restrita aos 12 controles determinísticos. Não é uma busca exaustiva sobre coeficientes racionais, nem uma classificação global de todos os eventos em cada candidato. A CI confirma a execução do verificador exato para essa família, não uma prova geral sobre filmes PL. Não há candidato aprovado; inexistência/minimalidade não demonstradas; AH.854 não homologada; `Wh(C15)` em aberto.


## 14. Segunda malha de escalas — 24 controles (commit 3f780d5e)

Ampliei a grade determinística dos polinômios racionais para escalas 1, 3, 7 e 11, mantendo graus 1, 2 e 3 e os dois perfis (independent/sparse): 24 controles nesta rodada. O gerador mantém (Q_i(t)) racional e (t(1-t)) assegura os extremos fixos. A auditoria exata usa Sturm e o classificador de incidência já integrado.

A CI de busca `53276215684` foi disparada e estava na fila na última consulta. **Nenhum resultado desta segunda malha foi inferido antecipadamente.**


## 15. Resultado da segunda malha de escalas — CI 53276215684

A CI terminou com sucesso. Foram testados 24 controles: graus 1, 2 e 3; perfis independent e sparse; escalas 1, 3, 7 e 11. Resultado: **24 rejeitados, zero aprovados**.

Em todos os 24, a primeira falha classificada ocorre no par AB, segmentos 1/0, determinante 1. A raiz é simples e os sinais exatos são ((-1,0,-1,-1)); o classificador certifica D no interior de AB. A classificação é `endpoint-on-opposite-segment`, isto é, contato inter-fios vértice–interior de segmento.

A contagem de polinômios de orientação sem raízes em ((0,1)) variou entre 1417 e 1494, de 2284 examinados por candidato. Isso é diagnóstico complementar; não substitui o certificado de incidência e não prova ausência de outros eventos. A primeira falha basta para rejeitar cada candidato quanto à condição de ausência de contatos degenerados.

A busca é uma grade finita e determinística de coeficientes racionais. Não é exaustiva sobre a família de todos os (Q_i(t)), não prova inexistência de filme admissível nem minimalidade. AH.854 permanece não homologada; `Wh(C15)` em aberto.


## 16. Análise estrutural da incidência D–AB

Fixe um instante algébrico (alphain(0,1)) em que
[
F_D(t)=\operatorname{orient}(A(t),B(t),D(t))=0.
]
Ponha (v=B(alpha)-A(alpha)), (w=D(alpha)-A(alpha)), (L=v\cdot v) e (N=w\cdot v). A não degenerescência de AB exige (L>0). Como (F_D(alpha)=0), D está na reta suporte de AB; a incidência no **interior** é equivalente, exatamente, a
[
0<N<L,
]
ou, em sinais certificados, (N>0) e (L-N>0). O parâmetro baricêntrico é (u=N/L). Logo a condição necessária e suficiente para evitar o contato D–interior de AB em toda raiz de (F_D) em ((0,1)) é:
[
orall\alpha\in(0,1),\ F_D(\alpha)=0
\Longrightarrow
N(\alpha)\leq0\quad\text{ou}\quad L(\alpha)-N(\alpha)\leq0.
]
As igualdades nos limites são contatos com extremidade e continuam degenerações a excluir; portanto, para a condição completa de ausência de contatos, os casos de igualdade também devem ser tratados como falha, salvo se a incidência for a adjacência marcada permitida pelo modelo. Em termos práticos, o classificador deve verificar (L>0) e provar (N<0) ou (N-L>0) em cada raiz isolada, não apenas testar a orientação.

Os outros três determinantes (F_C=\operatorname{orient}(A,B,C)), (G_A=\operatorname{orient}(C,D,A)), (G_B=\operatorname{orient}(C,D,B)) dão o estado lateral. Na raiz observada, os sinais são ((-1,0,-1,-1)): C e ambos A/B estão no mesmo lado das retas pertinentes; não há cruzamento próprio naquele instante. Para um cruzamento próprio de interiores, fora dos eventos, exige-se (F_C F_D<0) e (G_A G_B<0). Assim, não basta mudar o sinal de (F_D): é preciso controlar simultaneamente os quatro sinais e manter (N/L\notin[0,1]) em toda raiz de (F_D), além de verificar os demais pares e a auto-interseção.

**Conclusão estrutural demonstrada:** o evento recorrente é exatamente detectado por (F_D=0), (L>0), (N>0), (L-N>0). Esta é uma condição algébrica exata e necessária/suficiente para a incidência específica D no interior de AB. **Ainda não demonstrado:** que todos os controles admissíveis da família tenham uma raiz com essas desigualdades. As 24 execuções anteriores mostram isso apenas para os 24 controles enumerados. Nenhum controle dirigido foi certificado nesta etapa; não se declara obstrução geral.


## 17. Controle dirigido tangencial D–AB

Foi implementado um controle dirigido, distinto das grades anteriores. Mantêm-se A e B inalterados e desloca-se apenas D por
[
D_\lambda(t)=D_0(t)+\lambda t(1-t)(B_A(t)-A_A(t)),
]
onde (A_A,B_A) são os extremos do segmento 1 de A na interpolação afim. Como o deslocamento é paralelo a (B_A(t)-A_A(t)), a identidade
[
\operatorname{orient}(A_A(t),B_A(t),D_\lambda(t))
=\operatorname{orient}(A_A(t),B_A(t),D_0(t))
]
é exata: as raízes de (F_D) são preservadas, enquanto o parâmetro longitudinal muda por (lambda t(1-t)). A intenção é escolher (lambda) para forçar (u\notin(0,1)) em cada raiz e então auditar todas as outras condições.

Foram adicionadas escalas dirigidas (lambda=1,10,100,1000) ao verificador. A execução `53278829091` ainda está em andamento; nenhum desses controles foi certificado. Mesmo que a incidência D–AB seja removida, o candidato só passa se todos os demais determinantes inter-fios, auto-interseções e degenerações também forem excluídos exatamente.


## 18. Classificação completa dos controles dirigidos — CI 53280579561 (run 19)

A run 19 concluiu com sucesso e executou a versão atualizada do classificador. Resultados literais do log:

| λ | pass | polynomials | root_free | benign alignments | events | failures | Primeira falha |
|---:|:---:|---:|---:|---:|---:|---:|---|
| 1 | false | 2252 | 1486 | 702 | 815 | 113 | A–C, segmentos 0/0, determinante 3; `vertex-interior-segment-contact`, contatos certificados C, D e A |
| 10 | false | 2252 | 1465 | 744 | 857 | 113 | A–B, segmentos 0/0, determinante 1; `supporting-line-alignment-without-certified-segment-incidence` |
| 100 | false | 2252 | 1388 | 770 | 1043 | 273 | A–B, segmentos 0/0, determinante 1; `supporting-line-alignment-without-certified-segment-incidence` |
| 1000 | false | 2252 | 1386 | 768 | 1051 | 283 | A–B, segmentos 0/0, determinante 1; `supporting-line-alignment-without-certified-segment-incidence` |

Para λ=10, 100 e 1000, o primeiro determinante tem duas raízes simples em (0,1). Em λ=10, os sinais são (-1,0,1,-1); em λ=100, a primeira raiz tem (-1,0,1,-1) e a segunda (-1,0,1,1); em λ=1000, a primeira tem (-1,0,1,-1) e a segunda (-1,0,1,1). O classificador não certifica parâmetros de incidência interiores para esses alinhamentos. Portanto, são alinhamentos de retas-suporte, não contatos de segmentos comprovados. Isso não basta para aprovação: a auditoria integral encontra outras falhas classificadas no conjunto de eventos.

Para λ=1, a primeira falha é um contato real de vértice–interior, no par A–C, segmentos 0/0, determinante 3, sinais (1,1,-1,0), com contatos certificados C, D e A. Logo λ=1,10,100,1000 são todos rejeitados pelo verificador, mas os motivos geométricos não são intercambiáveis.

A run 19 também reexecutou os 12 controles legados: todos rejeitados; e 24 controles polinomiais (graus 1–3, independent/sparse, escalas 1,3,7,11): todos rejeitados. Nos 24, a primeira falha continua sendo o contato D no interior de AB (par AB, segmentos 1/0, determinante 1; sinais (-1,0,-1,-1); raiz simples). Nenhum candidato aprovado. Busca finita/determinística, sem conclusão de inexistência ou minimalidade.

## 19. Auditoria visual do PDF build 315 — TN-V-006 a TN-V-009 e capítulos 30, 33 e 34

PDF: artefato da run LaTeX 315, 217 páginas. Páginas físicas indicadas abaixo (paginação impressa entre parênteses quando visível).

| Objeto | Página física | Classificação | Resultado da inspeção |
|---|---:|---|---|
| TN-V-006 | — | NÃO INSERIDO | Não aparece como figura no PDF build 315; sem página para classificar. |
| TN-V-007 | — | NÃO INSERIDO | Não aparece como figura no PDF build 315; sem página para classificar. |
| TN-V-008 | — | NÃO INSERIDO | O capítulo 33 declara expressamente que a realização SVG TN-V-008 não está inserida como figura pronta para publicação. Sem página para classificar. |
| TN-V-009 | — | NÃO INSERIDO | Não aparece como figura no PDF build 315; sem página para classificar. |
| Cap. 30 — composição de abertura e texto/equação | 143 (125) | APROVADO | Hierarquia de título e seção clara; parágrafo de escopo legível; caminho de arquivo quebra em linhas sem ultrapassar margem; equação centralizada. Não há figura/tabela no recorte inspecionado. |
| Cap. 33 — composição de abertura e modelo/equações | 157 (139)–160 (142) | APROVADO | Títulos, texto e expressões matemáticas legíveis; sem sobreposição ou clipping observado nas páginas inspecionadas. O conteúdo é textual/matemático, não contém figura TN-V-008 inserida. |
| Cap. 34 — composição de abertura e equações | 161 (143) | APROVADO | Título e subseção legíveis; expressão racional do cruzamento BC está contida e alinhada; sem clipping observado. A inspeção não valida a correção matemática da expressão. |

**Conclusão editorial:** não há elementos TN-V-006–009 no PDF build 315 para aprovação visual; isso é uma lacuna de conteúdo/produção, não uma falha de renderização. Não os classificar como CORRIGIR sem artefato incorporado; antes de submissão, inserir ou substituir por figuras finais com revisão matemática, alt text e direitos documentados. As aprovações dos capítulos 30, 33 e 34 são apenas de composição textual/matemática das páginas inspecionadas, não aprovação de diagramas ausentes.


## Atualização de execução — 02/01/2027

A execução AH.7.894 run 22 (53292510489), commit 4db8a238, terminou com estado **cancelled**, sem relatório final e sem certificação do controle normal dirigido. Portanto, não há resultado aprovado/rejeitado para esse candidato. A identidade local ΔF_D(t)=λt(1−t)||B_A(t)−A_A(t)||² continua sendo apenas a variação algébrica do determinante de incidência associado ao controle proposto; não certifica ausência de raízes do polinômio completo, nem os demais pares, auto-interseções, degenerações ou a preservação do censo de cruzamentos. A próxima execução deve ser nova e reproduzível, com relatório completo por candidato e sem inferir sucesso da run cancelada.
