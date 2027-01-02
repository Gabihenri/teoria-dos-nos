# 34. Correspondência geométrica do SVG TN-V-008 com o evento Reidemeister III

**Estado:** auditoria combinatória dos caminhos publicados; não é ainda uma conjugação geométrica global com o modelo afim do Capítulo 33.

## 34.1. Caminhos lidos do SVG

Foram lidos os seis elementos identificados por IDs:
`riii-before-A`, `riii-before-B`, `riii-before-C`,
`riii-after-A`, `riii-after-B`, `riii-after-C`.

As coordenadas abaixo são as poligonais efetivamente armazenadas nos atributos `d`, não pontos copiados de um modelo auxiliar.

## 34.2. Cruzamentos Before

| Par | Cruzamento | Ramo superior |
|---|---:|---|
| A–B | (230,250) | A |
| A–C | (450,250) | A |
| B–C | (22800/67,20760/67) | B |

Ordem dos eventos ao longo dos caminhos, considerando o parâmetro de cada poligonal:
- A: AB antes de AC.
- B: AB antes de BC.
- C: BC antes de AC.

## 34.3. Cruzamentos After

| Par | Cruzamento | Ramo superior |
|---|---:|---|
| A–B | (1250,370) | A |
| A–C | (1030,370) | A |
| B–C | (76360/67,20780/67) | B |

Ordem dos eventos:
- A: AC antes de AB.
- B: BC antes de AB.
- C: AC antes de BC.

As ordens são invertidas ao longo de cada fio, como exigido pelo movimento III. A regra de sobrepassagem é a mesma nos dois painéis: A está acima de B e C; B está acima de C.

## 34.4. Correção da coordenada B–C no painel After

A auditoria recalculou a interseção B–C a partir dos segmentos efetivos do SVG. O valor correto é
\[
(x,y)=\left(\frac{76360}{67},\frac{20780}{67}\right)
\approx(1139{,}7015,310{,}1493).
\]
O valor anterior 144680/127, 39355/127 não corresponde aos segmentos publicados e foi removido do verificador.

No cruzamento A–C do painel Before, a interseção coincide com um vértice da poligonal C. O algoritmo encontra a mesma localização a partir de dois segmentos adjacentes; ela deve ser deduplicada como um único ponto geométrico, não contada como dois cruzamentos.

## 34.5. O que está e não está estabelecido

Está estabelecido para o SVG:
1. cada par de fios tem exatamente um ponto de cruzamento geométrico distinto por painel;
2. os três eventos mudam de ordem ao longo de cada fio;
3. a relação de alturas é consistente: A>B>C;
4. o ponto triplo é apenas a projeção crítica intermediária do movimento.

Não está estabelecido:
1. que os seis caminhos poligonais sejam imagens exatas das três retas do modelo normal-form do Capítulo 33 por uma única transformação afim;
2. que exista uma parametrização temporal explícita interpolando diretamente as duas poligonais do SVG com fronteira fixa;
3. que o verificador planar, isoladamente, prove isotopia ambiente.

A prova espacial compactamente suportada do Capítulo 33 e esta auditoria do SVG são resultados compatíveis, mas logicamente distintos. Para identificá-los será necessário construir uma isotopia planar dos três fios relativa aos extremos e estendê-la ao espaço, ou fornecer uma isotopia ambiente direta.

## 34.6. Verificação reproduzível

O verificador `verificadores/reidemeister_diagram_geometry.py` lê os caminhos do SVG. A coordenada corrigida B–C After é registrada no teste. A CI deste commit deve ser observada antes de declarar homologação desta revisão.


## 34.7. AH.7.830 — auditoria dos extremos e da interpolação poligonal

A AH.7.830 audita os extremos e os cruzamentos dos seis caminhos publicados no TN-V-008, usando aritmética racional exata. Após transladar o painel After 800 unidades para a esquerda, a ordem dos extremos é preservada: B–A–C no lado esquerdo e C–A–B no lado direito. Entretanto, os seis pares de extremos não podem ser alinhados por uma única transformação afim: o sistema racional tem posto 6 na matriz dos coeficientes e posto 7 na matriz aumentada.

A condição de ordem é compatível com uma correspondência PL monótona da fronteira, mas a extensão dessa correspondência ao disco ainda não foi construída. A auditoria confirma também um cruzamento único por par em cada painel, com as coordenadas racionais registradas no diário. Não há ainda parametrização comum, interpolação poligonal com extremos fixos nem prova de ausência de cruzamentos extras em todos os parâmetros intermediários.

**Conclusão:** compatibilidade combinatória com o padrão de Reidemeister III; interpolação PL relativa aos extremos ainda não demonstrada. A realização normal-form do Capítulo 33 não é identificada automaticamente com os caminhos específicos do SVG.

Verificador: `verificadores/tn_v_008_endpoint_interpolation_audit.py`. CI dedicada `53189842166` aprovada; a aprovação cobre os certificados aritméticos, não uma interpolação ainda não construída.

Diário: [AH.7.830 — auditoria formal dos extremos e da interpolação poligonal](../diario_de_pesquisa/etapa-583cz3ah7-830-tn-v-008-auditoria-extremos-interpolacao-poligonal-2027-01-01.md).


## 34.8. AH.7.831 — correspondência PL da fronteira marcada

A AH.7.831 verifica que a ordem cíclica dos seis extremos é a mesma nos dois painéis do TN-V-008:
\[
R_B,\ R_A,\ R_C,\ L_B,\ L_A,\ L_C.
\]
Em dois discos abstratos convexos com esses pontos marcados, constrói-se uma aplicação PL explícita pelo leque de seis triângulos a partir do centro. Os vértices racionais de cada hexágono são enviados aos correspondentes, e a aplicação é afim em cada triângulo. Os seis determinantes são positivos, de modo que as peças colam numa homeomorfia PL orientada dos discos.

Essa construção estabelece a correspondência entre **discos abstratos marcados**. Ainda não identifica esses discos com vizinhanças planas específicas dos extremos reais do SVG, não interpola os fios poligonais e não prova isotopia ambiente relativa à fronteira.

Verificador: verificadores/tn_v_008_marked_boundary_pl_map.py.

Diário: [AH.7.831 — correspondência PL explícita da fronteira marcada](../diario_de_pesquisa/etapa-583cz3ah7-831-tn-v-008-correspondencia-pl-fronteira-marcada-2027-01-01.md).


## 34.9. AH.7.832 — cartas PL explícitas dos colares

A AH.7.832 constrói, a partir dos seis extremos efetivos do SVG, um disco poligonal simples para cada painel. Cada colar tem dezoito vértices, com os seis extremos marcados nos índices 0,4,7,11,12,13, na ordem \(R_B,R_A,R_C,L_B,L_A,L_C\). Os demais vértices fazem a fronteira contornar externamente os três fios.

Foram certificados por aritmética racional:
1. simplicidade dos dois polígonos;
2. existência de um ponto estritamente interior que vê todas as arestas;
3. determinantes estritamente negativos dos dezoito triângulos de cada leque;
4. contenção de todos os segmentos dos fios no colar, com interseção da fronteira apenas nos extremos designados.

Ambos os colares são enviados ao mesmo disco-modelo de dezoito vértices por aplicações afins em cada triângulo do leque. Os índices marcados são preservados, portanto os seis extremos Before e After correspondem aos mesmos seis pontos marcados do modelo.

A construção realiza cartas PL concretas dos colares, mas **não** prova que a composição das cartas transporte as poligonais Before às poligonais After, nem fornece uma isotopia relativa aos seis pontos. O controle de cruzamentos ao longo de uma isotopia e a extensão ambiente permanecem abertos.

Verificador: verificadores/tn_v_008_pl_collar_charts.py.

Diário: [AH.7.832 — cartas PL explícitas dos colares do TN-V-008](../diario_de_pesquisa/etapa-583cz3ah7-832-tn-v-008-cartas-pl-colares-2027-01-01.md).


## 34.10. AH.7.833 — transporte PL exato ao disco-modelo comum

A AH.7.833 transporta as seis poligonais efetivas dos painéis Before e After para o mesmo disco-modelo de dezoito vértices. Cada segmento de fio é subdividido em todos os pontos em que encontra um raio do leque do colar. Os parâmetros são calculados em \(\mathbb Q\); cada subsegmento fica em um triângulo onde a carta é afim, e sua imagem é calculada por coordenadas baricêntricas exatas.

Assim, não se aproxima a imagem de um segmento por uma corda entre imagens de vértices originais: a subdivisão inclui todas as mudanças de triângulo, e a imagem poligonal resultante é a imagem PL efetiva.

O verificador confirma os seis extremos comuns e um cruzamento geométrico por par em cada painel transportado. Os dois sistemas de fios passam, portanto, a estar expressos no mesmo disco-modelo, com fronteira marcada comum.

**Limite:** isso não constrói uma isotopia entre os dois sistemas. A preservação dos cruzamentos nos estados inicial e final não exclui cruzamentos extras durante uma deformação. Nenhuma interpolação linear de vértices é presumida.

Verificador: verificadores/tn_v_008_common_disk_transport.py.

Diário: [AH.7.833 — transporte PL exato das seis poligonais ao disco-modelo comum](../diario_de_pesquisa/etapa-583cz3ah7-833-tn-v-008-transporte-pl-disco-comum-2027-01-01.md).


## 34.11. AH.7.834 — candidata PL de extremos fixos e redução semialgébrica

A AH.7.834 constrói, para cada fio, uma subdivisão racional comum das poligonais Before e After transportadas pela AH.833. Os vértices de cada caminho recebem parâmetros \(k/m\); toma-se a união das duas partições e avaliam-se ambas as poligonais nos mesmos parâmetros.

A candidata de deformação é
\[
H_i(t)=(1-t)P_i^-+tP_i^+,\qquad 0\leq t\leq1,
\]
com extensão linear entre vértices consecutivos. Os seis extremos permanecem fixos no disco-modelo.

Para cada par de segmentos de fios distintos, os quatro determinantes de orientação relevantes são polinômios racionais de grau no máximo dois em \(t\). A análise de todos os seus zeros reduz a verificação da candidata a um conjunto finito de eventos algébricos.

**Conclusão desta etapa:** foi construída uma candidata explícita com extremos fixos e uma redução semialgébrica exata. Ainda não foi demonstrado que ela seja uma isotopia. A classificação dos eventos, o controle dos intervalos entre raízes e a preservação do padrão de cruzamentos permanecem pendentes. Uma falha da candidata linear não provaria inexistência de outra isotopia.

Verificador: verificadores/tn_v_008_semialgebraic_candidate.py.

Diário: [AH.7.834 — redução semialgébrica da interpolação PL com extremos fixos](../diario_de_pesquisa/etapa-583cz3ah7-834-tn-v-008-reducao-semialgebrica-2027-01-01.md).


## 34.12. AH.7.835 — isolamento exato das raízes de evento

A AH.7.835 aplica isolamento real de raízes sobre Q aos polinômios de orientação da candidata construída na AH.834. Cada raiz em 0<t<1 é representada por intervalo racional isolante e multiplicidade. Polinômios identicamente nulos são identificados separadamente.

Uma raiz de orientação é somente um evento candidato: pode não corresponder a interseção dos segmentos finitos, ou pode representar tangência, cruzamento ou evento simultâneo. Portanto, a contagem de raízes não é interpretada como contagem de cruzamentos extras.

O verificador usa SymPy para aritmética polinomial exata e isolamento de raízes: `verificadores/tn_v_008_event_root_isolation.py`.

**Estado:** o método e a CI foram adicionados. A classificação geométrica dos eventos e a homologação da execução específica ainda precisam ser verificadas. Não se conclui isotopia nesta etapa.

Diário: [AH.7.835 — isolamento exato das raízes dos eventos da candidata PL](../diario_de_pesquisa/etapa-583cz3ah7-835-tn-v-008-isolamento-raizes-eventos-2027-01-01.md).


## 34.13. AH.7.836 — classificação racional das células entre eventos

A AH.7.836 agrupa intervalos isolantes sobrepostos da AH.835 e escolhe amostras racionais nas componentes complementares de 0<t<1. Em cada amostra, calcula exatamente as interseções próprias dos segmentos finitos de cada par de fios, usando coordenadas racionais.

O teste procura um cruzamento próprio por par (AB, AC, BC) em cada célula. Uma falha identifica um intervalo onde a candidata não preserva o padrão esperado. Uma aprovação nas amostras, isoladamente, não classifica os instantes algébricos nem substitui a prova de constância em toda a célula.

Verificador: `verificadores/tn_v_008_event_cell_classification.py`.

**Limite:** instantes algébricos, tangências, simultaneidades e alinhamentos persistentes continuam exigindo classificação. A ordem de alturas e o levantamento espacial também não estão certificados. Não se declara isotopia.

Diário: [AH.7.836 — classificação exata dos intervalos entre eventos](../diario_de_pesquisa/etapa-583cz3ah7-836-tn-v-008-classificacao-celulas-eventos-2027-01-01.md).


**Resultado computacional AH.835:** CI 53192014121 aprovada; 1.576 polinômios de evento, grau máximo 2, e 214 raízes em 0<t<1 contadas com multiplicidade. A contagem não é uma contagem de cruzamentos proibidos; a classificação geométrica continua pendente.


## 34.14. AH.7.837 — classificação algébrica dos eventos de segmentos

A AH.7.837 avalia os quatro determinantes de orientação de cada par de segmentos no mesmo instante algébrico. Zeros compartilhados são detectados por máximo divisor comum; sinais não nulos são certificados por avaliação intervalar racional com refinamento.

Os registros distinguem interseção própria no instante do evento, contato colinear/tangencial e ausência de interseção entre os segmentos finitos. A categoria colinear/tangencial é conservadora e não separa ainda tangência de sobreposição colinear.

Verificador: `verificadores/tn_v_008_event_classification.py`.

**Limite:** o agrupamento global de eventos simultâneos, a compatibilidade do grafo completo de incidência e o levantamento que preserva A>B>C ainda precisam ser certificados. A CI desta etapa deve ser consultada antes de homologar os resultados.

Diário: [AH.7.837 — classificação algébrica dos eventos de segmentos](../diario_de_pesquisa/etapa-583cz3ah7-837-tn-v-008-classificacao-algebrica-eventos-2027-01-01.md).


## 34.15. AH.7.838 — agrupamento exato de instantes algébricos simultâneos

A AH.7.838 agrupa raízes de determinantes diferentes quando um fator polinomial comum possui uma raiz isolada contida nos dois intervalos isolantes correspondentes. Assim, a igualdade de instantes é certificada algebricamente; a mera proximidade dos intervalos não é usada como critério.

Verificador: `verificadores/tn_v_008_simultaneous_event_groups.py`.

**Limite:** os grupos identificam simultaneidade de zeros de determinantes, não necessariamente incidência geométrica efetiva nos segmentos finitos. A classificação geométrica conjunta, a ordem de alturas e a isotopia ambiente continuam em aberto. Homologação depende da CI AH.838.

Diário: [AH.7.838 — agrupamento exato de instantes algébricos simultâneos](../diario_de_pesquisa/etapa-583cz3ah7-838-tn-v-008-agrupamento-eventos-simultaneos-2027-01-01.md).


**Resultado computacional AH.836:** CI `53192411352` (run #3) aprovada. Foram testadas 217 amostras racionais nas células complementares; todas preservaram um cruzamento próprio por par (AB, AC, BC). A execução também reportou 1.576 polinômios, 214 intervalos isolados e 108 agrupamentos. Isso não classifica os instantes algébricos nem certifica isotopia.


**Retificação AH.837:** a CI `53192304982` classificou 214 raízes de determinantes, mas um determinante nulo apenas indica alinhamento de um ponto com a reta suporte do segmento; não garante que o ponto esteja no segmento finito. O verificador foi corrigido para rotular esses casos como candidatos que exigem teste de incidência finita. Não se afirma que os 214 registros sejam contatos geométricos.


## 34.16. AH.7.839 — incidência em segmentos finitos

A AH.7.839 refina os eventos de orientação: quando um extremo está alinhado com a reta suporte do segmento oposto, testa-se exatamente se ele está entre os dois extremos móveis desse segmento. Para cada coordenada, a condição é expressa pelo sinal não positivo do produto das diferenças em relação aos extremos. Os sinais no instante algébrico são certificados por máximo divisor comum e avaliação intervalar racional.

Verificador: `verificadores/tn_v_008_finite_segment_incidence.py`.

**Limite:** a incidência é registrada por raiz e par de segmentos. Ainda são necessárias deduplicação por ponto/instante, classificação dos contatos e compatibilidade global entre as três poligonais. Não é certificado de isotopia.

Diário: [AH.7.839 — incidência de segmentos finitos em instantes algébricos](../diario_de_pesquisa/etapa-583cz3ah7-839-tn-v-008-incidencia-segmentos-finitos-2027-01-01.md).


## 34.17. AH.7.840 — grafo global de incidências finitas

A AH.7.840 combina o isolamento e agrupamento algébrico de eventos com o teste de inclusão de extremos em segmentos finitos. Os registros são agrupados por igualdade exata do instante algébrico e classificados como endpoint-endpoint ou endpoint-interior.

Verificador: `verificadores/tn_v_008_global_incidence_graph.py`.

**Limite:** o grafo cobre incidências detectadas por extremos alinhados; não demonstra exaustividade dos eventos interior-interior nem ausência de eventos não registrados. Compatibilidade topológica global, ordem de alturas e isotopia ambiente permanecem em aberto. Homologação depende da CI AH.840.

Diário: [AH.7.840 — grafo global de incidências finitas](../diario_de_pesquisa/etapa-583cz3ah7-840-tn-v-008-grafo-global-incidencias-2027-01-01.md).


## 34.18. AH.7.841 — auditoria de interseção finita nos eventos

A AH.7.839 foi executada com sucesso (CI `53192749270`): 214 raízes algébricas, nenhuma incidência de extremo em segmento finito. A AH.840 também passou (CI `53192885161`) e produziu um grafo vazio, como consequência do resultado anterior. Esses resultados são restritos à classe de incidências testada.

A AH.841 amplia o teste: em cada raiz de cada determinante-fonte, decide os quatro sinais de orientação e testa a condição de interseção própria dos dois segmentos, além dos contatos de extremo em segmento fechado. O objetivo é distinguir raízes de suporte linear que não correspondem a interseções dos segmentos finitos.

Verificador: `verificadores/tn_v_008_finite_segment_event_audit.py`.

**Estado:** CI `53193050732` na fila. Até a conclusão, nenhum resultado numérico da AH.841 é homologado. Mesmo após a CI, a lista de raízes candidata ainda requer prova de exaustividade e tratamento de colinearidade persistente. Não se afirma isotopia ambiente.

Diário: [AH.7.841 — auditoria de interseção finita em todos os eventos algébricos](../diario_de_pesquisa/etapa-583cz3ah7-841-tn-v-008-auditoria-eventos-interseccao-finita-2027-01-01.md).


## 34.19. AH.7.842 — deduplicação e colinearidade persistente

A AH.842 agrupa registros de raízes que pertencem ao mesmo par de segmentos e ao mesmo instante algébrico, evitando contar repetidamente um único evento por causa de determinantes-fonte distintos. Os quatro polinômios de orientação são também examinados quanto à nulidade idêntica, que representa um caso não discreto e não pode ser descartado como se fosse uma lista vazia de raízes.

O verificador distingue interseção própria, contato de extremo e evento apenas da reta-suporte. Registra separadamente pares com um ou mais polinômios identicamente nulos e pares em que os quatro o são.

Verificador: `verificadores/tn_v_008_deduplicated_event_audit.py`.

**Estado:** CI AH.842 `53193236660` na fila. Os números finais ainda não estão homologados. A análise da sobreposição ao longo de intervalos colineares e a prova de exaustividade dos eventos permanecem abertas; nenhuma isotopia é afirmada.

Diário: [AH.7.842 — deduplicação de eventos e auditoria de colinearidade persistente](../diario_de_pesquisa/etapa-583cz3ah7-842-tn-v-008-deduplicacao-colinearidade-2027-01-01.md).


## 34.20. Resultado da AH.841 e continuidade AH.842–843

A CI AH.841 (`53193050732`) foi concluída com sucesso: 214 registros de raízes, 130 chaves de pares de segmentos, nenhuma interseção própria e nenhum contato de extremos; os 214 registros foram classificados como eventos sem interseção dos segmentos finitos. A conclusão é restrita às raízes candidatas geradas pelo inventário atual e não prova exaustividade.

A CI AH.842 (`53193236660`) ainda estava em execução na última consulta. A AH.843 implementa uma análise por projeção e células racionais para pares cujos quatro polinômios de orientação são identicamente nulos. Sua CI (`53193372882`) está na fila. Nenhum resultado AH.842/843 é antecipadamente homologado.


## 34.21. Fecho do inventário de colinearidade persistente — AH.842–843

A CI AH.842 (`53193236660`) examinou 394 pares de segmentos e 214 registros de raízes, agrupados em 214 grupos par-tempo. Foram classificados 0 eventos como interseção própria, 0 como contato de extremo e 214 como eventos apenas de reta-suporte. Nenhum par apresentou polinômio de orientação identicamente nulo. A AH.843 (`53193372882`) foi concluída com sucesso e encontrou zero pares persistentemente colineares, zero células projetadas e zero casos de projeção degenerada. Assim, a análise por projeção funciona como ramo de contingência vazio para os dados atuais.

**Limite:** os resultados são relativos à candidata PL e ao inventário de segmentos construído. Eles não certificam uma isotopia ambiente, não demonstram o levantamento contínuo da ordem de alturas e não substituem uma prova geométrica global.


## 34.22. AH.844 — síntese reproduzível dos certificados de eventos

A AH.844 executa novamente os verificadores AH.841, AH.836 e AH.843 e exige concordância de invariantes: 214 registros de raízes sem interseção dos segmentos finitos; 217 amostras racionais, todas com um cruzamento próprio por par; zero pares persistentemente colineares e zero análises de projeção. A etapa detecta divergências de execução entre os certificados existentes.

**Escopo:** esta síntese não constitui prova independente de exaustividade da lista de eventos, não substitui a análise dos instantes algébricos e não demonstra isotopia planar relativa à fronteira. O levantamento espacial que preserva A>B>C permanece uma obrigação separada. A AH.844 só será homologada após CI própria concluída com sucesso.

Verificador: `verificadores/tn_v_008_event_synthesis_audit.py`. Diário: [AH.7.844](../diario_de_pesquisa/etapa-583cz3ah7-844-tn-v-008-sintese-certificados-eventos-2027-01-01.md).


**Resultado AH.844:** CI `53193746538` concluída com sucesso. A síntese reproduziu 214 registros sem interseção finita, 217 células racionais aprovadas e zero pares persistentemente colineares. A aprovação confirma consistência computacional entre as rotinas executadas; não é prova independente da exaustividade dos eventos, nem certifica isotopia relativa à fronteira ou isotopia ambiente.


## 34.23. AH.845 — reconciliação dos livros global e local de eventos

A AH.838 conta 108 instantes algébricos globais distintos entre 214 registros de raízes. A AH.842 conta 214 grupos locais indexados por par de segmentos e instante. Esses números não são contraditórios: um mesmo instante global pode envolver mais de um par de segmentos, enquanto o ledger local conserva a identidade do par. A AH.845 reexecuta os dois verificadores e exige 214 registros em ambos, 108 instantes globais, 106 instantes com múltiplos registros-fonte (máximo dois), 214 grupos locais e zero pares persistentemente colineares.

**Limite:** a reconciliação não prova exaustividade do inventário, não acrescenta uma classificação geométrica independente e não demonstra isotopia relativa à fronteira nem isotopia ambiente. A CI AH.845 deve ser aprovada antes da homologação.

Verificador: `verificadores/tn_v_008_event_ledger_reconciliation.py`. Diário: [AH.7.845](../diario_de_pesquisa/etapa-583cz3ah7-845-tn-v-008-reconciliacao-livros-eventos-2027-01-01.md).


## 34.24. AH.846 — livro global de eventos simultâneos

A AH.846 agrupa registros de determinantes pela igualdade exata do instante algébrico, preservando a identificação do tipo de par de fios (AB, AC ou BC) e dos segmentos de origem. A etapa distingue a coincidência temporal de registros de uma incidência geométrica: determinante nulo indica alinhamento das retas-suporte, não necessariamente contato entre segmentos finitos. A rotina verifica 214 registros, 108 instantes globais, 106 clusters múltiplos e máximo de dois registros por cluster, em concordância com AH.838.

**Limite:** a consolidação não prova contato ou cruzamento múltiplo, exaustividade da lista de eventos ou isotopia. A classificação de incidência finita continua sendo uma verificação separada. CI AH.846 pendente.

Verificador: `verificadores/tn_v_008_global_simultaneous_event_ledger.py`. Diário: [AH.7.846](../diario_de_pesquisa/etapa-583cz3ah7-846-tn-v-008-livro-global-eventos-simultaneos-2027-01-01.md).


**Resultado AH.845:** CI `53193945115` concluída com sucesso. Foram confirmados 214 registros brutos, 108 instantes globais, 106 instantes com múltiplos registros-fonte (máximo dois), 214 grupos locais e zero pares persistentemente colineares. A reconciliação é de contagens e identidades algébricas; não demonstra exaustividade nem isotopia.


**Resultado AH.846:** CI `53194068459` concluída com sucesso. Foram confirmados 214 registros brutos, 108 instantes globais, 106 clusters múltiplos e máximo de dois registros por cluster. Os 108 clusters envolvem exatamente um tipo de par de fios cada; não há cluster com registros de mais de um tipo entre AB, AC e BC. Esta conclusão é sobre simultaneidade de zeros de determinantes e não implica, por si, ausência de incidências geométricas cruzadas entre fios.


## 34.25. AH.847 — reconciliação entre eventos globais e segmentos finitos

A AH.847 cruza os resultados da AH.846 e da AH.841. O ledger global contém 214 registros em 108 instantes algébricos; nenhum cluster reúne mais de um tipo de par de fios. A auditoria de segmentos finitos classifica os 214 registros como sem interseção finita, distribuídos por 130 chaves de pares de segmentos. A rotina exige concordância explícita desses resultados.

**Limite:** esta é uma síntese dos inventários atuais. Não prova exaustividade dos eventos, ausência de interseções em tempos não inventariados, isotopia planar relativa à fronteira ou isotopia ambiente. CI AH.847 pendente.

Verificador: `verificadores/tn_v_008_global_finite_event_reconciliation.py`. Diário: [AH.7.847](../diario_de_pesquisa/etapa-583cz3ah7-847-tn-v-008-reconciliacao-global-segmentos-finitos-2027-01-01.md).


## 34.26. AH.848 — alinhamento PL da fronteira com extremos marcados

A auditoria anterior mostrou que não há uma única transformação afim global que alinhe os seis extremos correspondentes. AH.848 constrói uma alternativa PL: após transladar o painel After, os seis extremos são enviados aos correspondentes por mapas monótonos nas laterais do retângulo, mantendo os quatro cantos. A triangulação em leque a partir do centro comum estende a correspondência da fronteira afim por triângulos. O verificador usa coordenadas racionais e exige áreas orientadas positivas em todas as faces.

O resultado estabelece apenas um homeomorfismo PL auxiliar da fronteira do retângulo. Não fornece uma interpolação dos segmentos internos, não certifica ausência de colisões durante a deformação e não prova isotopia planar relativa à fronteira ou isotopia ambiente. CI AH.848 pendente.

Verificador: `verificadores/tn_v_008_endpoint_relative_boundary_map.py`. Diário: [AH.7.848](../diario_de_pesquisa/etapa-583cz3ah7-848-tn-v-008-alinhamento-pl-fronteira-extremos-marcados-2027-01-01.md).


**Resultado AH.848:** CI `53194447272` concluída com sucesso. Os seis extremos marcados foram alinhados; as duas subdivisões de fronteira preservam a ordem cíclica, e os dez triângulos de cada leque têm áreas orientadas positivas. Está certificado um homeomorfismo PL auxiliar do retângulo que estende a correspondência da fronteira. A construção não fornece isotopia dos fios internos nem prova isotopia planar/ambiente.


## 34.27. AH.849 — auto-interseções de um mesmo fio na candidata linear

A auditoria entre fios distintos não basta para garantir que cada componente permaneça um arco simples. A AH.849 enumera pares de segmentos não adjacentes pertencentes ao mesmo fio na candidata de interpolação linear com subdivisão comum. Para cada par, constrói os quatro determinantes de orientação exatos e isola os eventos em (0<t<1). Nas células complementares, testa a interseção dos segmentos finitos em amostras racionais.

A CI `53194618353` foi aprovada: 169 pares de segmentos móveis não adjacentes, 34 intervalos distintos de eventos e 67 amostras racionais, sem auto-interseção própria nas amostras. Isso não classifica os instantes algébricos críticos. Logo, não se conclui simplicidade dos fios para todo (t), nem isotopia. O passo seguinte é decidir exatamente a incidência nos eventos algébricos e integrar a conclusão com o certificado entre fios distintos.

Verificador: `verificadores/tn_v_008_self_intersection_event_inventory.py`. Diário: [AH.7.849](../diario_de_pesquisa/etapa-583cz3ah7-849-tn-v-008-inventario-auto-interseccoes-fios-2027-01-01.md).


## 34.28. AH.850 — sinais exatos nos eventos de auto-interseção

A AH.850 avalia os quatro determinantes de orientação no mesmo instante algébrico de cada registro par-evento, usando máximo divisor comum para zeros compartilhados e refinamento racional dos intervalos isolantes para sinais não nulos. A CI `53194804431` foi aprovada: 59 registros classificados, nenhum padrão de sinais certificando cruzamento próprio e nenhum padrão que permanecesse inconclusivo quanto a cruzamento próprio.

A rotina não implementa ainda a decisão de inclusão dos parâmetros de interseção quando há orientações nulas (contador de testes de contato igual a zero). Assim, os 59 eventos foram excluídos da categoria de cruzamento próprio, mas não se demonstrou que todos sejam ausência de contato nos segmentos finitos. A simplicidade integral dos fios e a isotopia permanecem sem prova.

Verificador: `verificadores/tn_v_008_self_intersection_event_classification.py`. Diário: [AH.7.850](../diario_de_pesquisa/etapa-583cz3ah7-850-tn-v-008-classificacao-algebrica-auto-interseccoes-2027-01-01.md).


## 34.29. AH.851 — teste exato de incidência nos instantes algébricos

A AH.851 decide, nos instantes algébricos isolados pela lista atual de polinômios de orientação, se um extremo de um segmento pertence ao segmento oposto. Quando a orientação é zero, o critério usa exatamente o produto escalar \\( (P-U)\\cdot(P-V)\\leq 0 \\). Também verifica degeneração dos segmentos.

A CI `53194987674` foi aprovada: 59 registros par-evento; zero cruzamentos próprios, zero contatos extremo-segmento, zero candidatos a sobreposição (dois ou mais extremos incidentes) e zero segmentos degenerados. Assim, os eventos algébricos atualmente inventariados não apresentam incidência entre segmentos não adjacentes do mesmo fio.

**Ressalva:** o resultado não prova que a lista atual de eventos seja exaustiva para todas as possíveis configurações, nem substitui a verificação de todas as células temporais e de toda a candidata. A isotopia planar relativa à fronteira e a extensão ambiente permanecem sem demonstração.

Verificador: `verificadores/tn_v_008_self_intersection_event_incidence.py`. Diário: [AH.7.851](../diario_de_pesquisa/etapa-583cz3ah7-851-tn-v-008-incidencia-extremos-eventos-algebricos-2027-01-01.md).


## 34.30. AH.852 — células temporais abertas e síntese de simplicidade

Para cada um dos 169 pares de segmentos não adjacentes do mesmo fio, a AH.852 isolou as raízes dos quatro determinantes de orientação e particionou o intervalo temporal em células abertas. Em cada célula, os quatro sinais são não nulos e constantes; o critério estrito de cruzamento próprio foi decidido por avaliação racional exata. A CI `53195167228` foi aprovada: 59 raízes isoladas, 283 células abertas, zero cruzamentos próprios, zero pares com orientação persistentemente nula e zero interseções nos diagramas extremos (t=0,1). A rotina de extremos inclui casos colineares.

Com a AH.851 — que encontrou zero incidências extremo-segmento nos 59 registros de eventos algébricos — a análise atual não detecta auto-interseção entre segmentos não adjacentes de um mesmo fio durante a candidata linear. Este é um resultado importante de simplicidade da candidata, mas permanece condicionado à lista de eventos derivada dos polinômios considerados. Não demonstra a isotopia planar relativa à fronteira, nem a extensão ambiente, nem substitui uma auditoria independente da completude geométrica do modelo.

Verificador: `verificadores/tn_v_008_self_intersection_open_cells.py`. Diário: [AH.7.852](../diario_de_pesquisa/etapa-583cz3ah7-852-tn-v-008-certificado-celulas-abertas-2027-01-01.md).


## 34.31. AH.853 — reconciliação de raízes e cobertura temporal reforçada

A AH.853 corrige uma fragilidade da construção anterior das células abertas: intervalos isolantes sobrepostos podem representar raízes distintas, e não devem ser unidos antes de decidir igualdade algébrica. Para cada par de segmentos não adjacentes do mesmo fio, a nova rotina compara raízes por máximo divisor comum, reconhece raízes compartilhadas e refina intervalos de raízes distintas até obter separação estrita. Só então amostra cada célula complementar.

A CI `53195393518` foi aprovada: 169 pares de segmentos; 59 registros de raízes reconciliados em 59 raízes algébricas distintas; intervalos isolantes estritamente separados; 228 células abertas; zero amostras com orientação nula; zero cruzamentos próprios; zero polinômios persistentemente nulos; zero interseções nos diagramas extremos. Em conjunto com AH.851, isso sustenta ausência de auto-interseção entre segmentos não adjacentes de cada fio na candidata linear, para o inventário completo dos quatro determinantes de orientação considerados.

O resultado é uma auditoria de simplicidade individual dos fios. Não demonstra que a configuração dos três fios preserve exatamente os cruzamentos mútuos em todos os instantes, nem prova isotopia ambiente. Esses problemas permanecem como próximos alvos da pesquisa.

Verificador: `verificadores/tn_v_008_root_separation_coverage.py`. Diário: [AH.7.853](../diario_de_pesquisa/etapa-583cz3ah7-853-tn-v-008-separacao-raizes-cobertura-celulas-2027-01-01.md).


## 34.32. AH.854 — diagnóstico preliminar dos cruzamentos entre fios

A primeira auditoria algébrica entre fios distintos examinou 394 pares de segmentos, 214 raízes algébricas e 692 verificações em células adjacentes. A execução corrigida identificou 14 incidências extremo-segmento e 16 mudanças do indicador de cruzamento por par de segmentos, sem segmentos degenerados. Como um cruzamento pode passar por um vértice da subdivisão PL e trocar de segmento representante, essas mudanças locais não podem ser interpretadas isoladamente como criação ou desaparecimento de cruzamento.

A contagem estrita por pares de segmentos nos extremos foi A–B: 1→1, A–C: 0→1 e B–C: 1→1. A discrepância A–C pode envolver incidência em vértice, mas isso precisa ser verificado por uma contagem geométrica de pontos únicos, com deduplicação de segmentos adjacentes. A AH.854, portanto, **não está homologada** e não demonstra preservação dos cruzamentos projetados.

A correspondência entre determinantes e extremos usada na rotina de incidência foi corrigida; a AH.851 foi reexecutada com sucesso na CI `53195883348`, mantendo seus 59 eventos sem contatos extremo-segmento. Essa correção não elimina a pendência inter-fios da AH.854.

Próxima tarefa: agrupar eventos algébricos simultâneos e reconstruir, para cada par de fios, os pontos de interseção geométricos únicos em (t=0,1) e nos instantes críticos. Só então será possível distinguir passagem por vértice de alteração real da configuração.


## 34.33. AH.855 — cruzamentos geométricos nos extremos

A CI `53196100980` homologou o censo geométrico exato nos dois diagramas extremos. Para cada par A–B, A–C e B–C, foi encontrado exatamente um ponto de interseção geométrico único. No diagrama inicial, o cruzamento A–C coincide com um vértice PL e é representado por dois pares de segmentos adjacentes; contar apenas interseções próprias de interiores de segmentos o omite. Assim, a diferença A–C = 0→1 registrada na auditoria AH.854 era um artefato da unidade de contagem nos extremos, não evidência de mudança no número geométrico de cruzamentos.

A AH.855 não classifica todos os instantes intermediários. A AH.854 permanece não homologada até que as incidências simultâneas sejam agrupadas por ponto geométrico algébrico e se demonstre que os cruzamentos são apenas transferidos entre segmentos representantes. Alturas (over/under), colisões espaciais e extensão ambiente também continuam por verificar.


## 34.34. AH.856 — agrupamento global dos eventos inter-fios

A CI `53196252523` homologou o agrupamento algébrico dos eventos de orientação dos 394 pares de segmentos entre fios distintos. Foram obtidos 108 instantes algébricos globais distintos. Em cinco instantes houve contatos finitos de extremos em segmentos opostos. Os dez registros de incidência foram agrupados, por igualdade exata de coordenadas algébricas, em cinco pontos geométricos: três no par A–C e dois no par B–C. Cada ponto possui duas incidências segmentares, correspondentes à passagem do cruzamento pelo vértice PL compartilhado por segmentos adjacentes.

A identificação dos cinco pontos explica por que mudanças do indicador por par de segmentos não equivalem automaticamente a criação ou destruição de cruzamentos. Contudo, a AH.856 não certifica ainda a contagem de cruzamentos em todas as células abertas, nem a informação de altura (over/under), colisões espaciais ou extensão ambiente. A AH.854 permanece aberta como auditoria global de preservação.


## 34.35. AH.857 — censo geométrico nas células abertas

A AH.857 utiliza a lista global de 108 instantes algébricos da candidata PL, que determina 109 componentes abertas complementares em (0,1). Em cada componente foi escolhida uma amostra racional estritamente interior. As interseções fechadas dos segmentos foram calculadas exatamente e deduplicadas por coordenadas racionais. Em todas as 109 amostras, cada par A–B, A–C e B–C apresentou exatamente um ponto geométrico de cruzamento, representado por uma incidência segmentar.

O resultado é um censo exato das amostras e é consistente com a preservação do padrão de cruzamentos. Não se deve promovê-lo a uma prova de constância em toda a célula sem uma demonstração semialgébrica explícita das condições de inclusão. Também não classifica integralmente os instantes algébricos, a ordem over/under ao longo do movimento ou a extensão ambiente. A isotopia permanece em aberto.

Verificador: `verificadores/tn_v_008_global_open_cell_crossing_census.py`. CI `53196507539` aprovada.


## 34.36. AH.858 — levantamento espacial e isotopia ambiente da candidata PL

A AH.858 atribui alturas constantes distintas aos fios da candidata linear com extremos fixos: \(z_A=2\), \(z_B=1\), \(z_C=0\). Assim, A permanece acima de B, e B acima de C, para todo parâmetro. Interseções das projeções entre fios distintos não são colisões espaciais, pois as coordenadas verticais são distintas.

A imersão de cada fio é controlada em duas partes. Para segmentos não adjacentes, a CI reexecuta AH.853 (separação algébrica de raízes e cobertura das células) e AH.851 (classificação exata nos instantes algébricos): 169 pares não adjacentes, 59 raízes distintas, 228 células, zero cruzamentos próprios, zero contatos extremo-segmento, zero candidatos de sobreposição e zero degenerações. Para os 32 pares adjacentes, foram examinados 28 instantes de colinearidade; não ocorreu retorno, sobreposição ou segmento de comprimento zero.

A CI `53196742957` foi aprovada. Com os seis extremos fixos e a família PL contínua, esses certificados estabelecem uma família de embeddings do tangle espacial. Pelo teorema de extensão de isotopia para subvariedades compactas, a isotopia de embeddings estende-se a uma isotopia ambiente relativa aos seis extremos.

**Conclusão delimitada:** foi obtida uma isotopia ambiente para a candidata PL específica levantada com alturas constantes \(2,1,0\). Isso fecha a lacuna de altura e de colisão espacial dessa candidata TN-V-008. Não se deve generalizar a conclusão a outras realizações do diagrama sem construir a correspondência pertinente. O argumento do Capítulo 33 e a realização gráfica do Capítulo 34 continuam identificados apenas na medida em que suas hipóteses e mapas são explicitamente conectados.

Verificador: `verificadores/tn_v_008_spatial_lift_embedding.py`. CI `53196742957` aprovada.


**Resultado CI AH.7.860:** execução `53197323811` concluída com sucesso. Nos painéis Before e After, os três cruzamentos rotulados AB, AC e BC têm sistemas locais de rotação cíclica compatíveis com os do modelo normal-form do Capítulo 33, por comparação exata das quatro semirretas incidentes. A comparação preserva a orientação do plano (admite apenas rotação cíclica, não reversão). Isso confirma a equivalência combinatória local das vizinhanças de cruzamento, em complemento à ordem dos cruzamentos e aos dados over/under certificados em AH.859.

**Limite:** a verificação local não constrói um homeomorfismo PL global do disco que identifique simultaneamente os seis caminhos, nem uma isotopia relativa à fronteira. Portanto, a correspondência geométrica global entre o SVG e a forma normal continua pendente.


## 34.30. AH.861 — obstrução à equivalência planar rotulada

A AH.861 constrói o grafo planar subdividido de cada painel, com os seis extremos marcados e os três cruzamentos rotulados AB, AC e BC. Em ambos os painéis há nove vértices e nove arestas. Os sistemas locais de rotação nos três cruzamentos coincidem e a ordem cíclica dos extremos na fronteira é a mesma. Porém, a ordem dos cruzamentos ao longo de cada fio é invertida: em A, por exemplo, Before contém L_A–X_AB–X_AC–R_A, enquanto After contém L_A–X_AC–X_AB–R_A; o mesmo ocorre em B e C.

A CI AH.861 (`53197578479`) verificou exatamente essa diferença de incidência. Consequentemente, **não existe homeomorfismo planar que leve o grafo Before ao After preservando simultaneamente cada fio e a identidade de cada cruzamento rotulado**. Um homeomorfismo desse tipo preservaria a ordem dos vértices ao longo de cada arco, em contradição com a ordem calculada.

Esta obstrução não contradiz o movimento de Reidemeister III: ele não é uma isotopia planar dos grafos projetados com cruzamentos rotulados. A equivalência relevante é tridimensional e admite a passagem pelo evento de projeção em que os três fios têm um ponto triplo. A AH.858 certifica a família de embeddings 3D da candidata PL específica; AH.859–860 certificam correspondências combinatórias locais com a forma normal. A AH.861 delimita corretamente o que não pode ser obtido por uma equivalência planar rotulada.

Verificador: `verificadores/tn_v_008_global_rotation_system.py`. Diário: [AH.861](../diario_de_pesquisa/etapa-583cz3ah7-861-tn-v-008-sistema-rotacao-global-equivalencia-pl-2027-01-01.md).


## 34.31. AH.862 — evento triplo como singularidade da projeção

A AH.862 não tenta construir um homeomorfismo planar rotulado entre Before e After. Ela verifica a estrutura tridimensional da forma normal do Capítulo 33. Os cruzamentos projetados têm abscissas (0,t,t/2), que coincidem em (t=0). Os pontos espaciais correspondentes, contudo, têm alturas distintas (1,0,-1). A transformação ambiente explícita do Capítulo 33 tem inversa e jacobiano não nulo, fixando A e B e movendo C de (C_0) para (C_t).

CI AH.862 (`53197831267`): **success**. A verificação simbólica confirma que o evento triplo é da projeção, sem colisão espacial, no modelo normal-form. Isso explica geometricamente por que a equivalência planar rotulada falha sem invalidar o movimento tridimensional.

**Limite:** a verificação não constrói uma identificação ponto a ponto entre o modelo normal-form e as poligonais SVG TN-V-008. Essa ponte geométrica específica continua aberta.


## 34.32. AH.863 — correspondência paramétrica individual dos seis arcos

A AH.863 reforça a comparação da AH.859: além da ordem dos cruzamentos, calcula os parâmetros exatos de cada incidência ao longo de cada poligonal no disco-modelo comum. Para cada fio, constrói uma aplicação PL crescente que leva os extremos marcados a (x=-1/2) e (x=1/2), e os cruzamentos rotulados aos valores da forma normal do Capítulo 33.

CI AH.863 (`53198033894`): **success**. As seis aplicações têm inclinações positivas em todos os trechos. Isso certifica a compatibilidade de parametrização de cada arco isoladamente e nos dois painéis.

**Limite:** não existe, por esta etapa, um mapa planar único que realize simultaneamente as três correspondências. A AH.861 impede precisamente a equivalência planar rotulada desse tipo. A correspondência paramétrica individual não é uma conjugação ambiente global.


## 34.33. AH.864 — compatibilidade tridimensional do esqueleto dos cruzamentos

A AH.864 verifica se as reparametrizações individuais da AH.863 são compatíveis nos pontos de cruzamento compartilhados por dois fios. Para cada par AB, AC e BC, nos painéis Before e After, os dois ramos são enviados à mesma coordenada projetada da forma normal, mas permanecem em alturas distintas. Os seis eventos preservam a ordem estrita A>B>C.

CI AH.864 (`53198252575`): **success**. Coordenadas projetadas Before: AB ((0,0)), AC ((1/4,0)), BC ((1/8,1/8)). After: AB ((0,0)), AC ((-1/4,0)), BC ((-1/8,-1/8)). As alturas correspondentes são, respectivamente, 2/1, 2/0 e 1/0 em ambos os painéis.

**Limite:** a compatibilidade é certificada somente no esqueleto finito de cruzamentos. Não demonstra que as reparametrizações se estendam a um mapa comum dos três arcos, não constrói um homeomorfismo do disco e não fornece uma conjugação ambiente relativa aos seis extremos. A isotopia da AH.858 continua sendo uma conclusão para a candidata PL específica, sem identificação global automática com a forma normal.


## 34.34. AH.865 — extensão PL individual aos arcos completos

A AH.865 estende as reparametrizações da AH.863 a todos os vértices das poligonais transportadas ao disco-modelo. Em cada painel, os nós exatos de extremos e cruzamentos definem uma função crescente por partes; ela é avaliada em todos os parâmetros inteiros dos vértices-fonte. A imagem é o arco retilíneo correspondente da forma normal do Capítulo 33.

CI AH.865 (`53198455288`): **success**. Foram verificados 76 vértices no conjunto dos seis arcos/painéis. Cada aplicação preserva os extremos (-1/2) e (1/2), mantém os dois eventos de cruzamento rotulados e é estritamente crescente em todos os nós. Logo, em cada caso individual, obtém-se uma homeomorfia PL do arco compacto para o arco normal-form.

**Limite:** as seis aplicações são definidas individualmente e por painel. Não são restrições de um único homeomorfismo do disco; não contradizem a obstrução da AH.861. Também não constroem uma conjugação ambiente ou uma isotopia nova entre as duas realizações espaciais. A AH.858 continua a certificar a isotopia da candidata PL específica, e a ponte global entre ela e a forma normal permanece em aberto.


## 34.35. AH.866 — ressalva sobre os extremos da forma normal

A AH.866 verifica que a transformação ambiente da forma normal não fixa os extremos de C quando o fio é truncado em (x=\pm1/2): ambos se deslocam por ((0,t,0)), enquanto os extremos de A e B permanecem fixos. CI `53198725567`: **success**. Portanto, não se deve usar a AH.862 como prova de isotopia relativa aos seis extremos. **Atualização posterior:** AH.867 corrigiu a forma normal para fixar os seis extremos; AH.882–883 estabeleceram a ponte ambiente entre os painéis SVG e essa forma normal corrigida, por isotopias de arcos em faixas de altura disjuntas.


## 34.36. AH.867 — correção de fronteira da forma normal

A AH.867 constrói um cisalhamento ambiente dependente de x que corrige a falha da AH.866. O fator (1-4x^2) anula o deslocamento nos extremos (x=\pm1/2), e o fator (z(z-1)/2) o anula nos níveis de A e B. Assim, os seis extremos marcados ficam fixos para todo t. O jacobiano é 1 e a inversa é explícita.

CI AH.867 (`53199263544`): **success**. Para (t=-1/4), (x_{AC}=1/2-\sqrt2/2) e (x_{BC}=1-\sqrt5/2); para (t=1/4), (x_{AC}=-1/2+\sqrt2/2) e (x_{BC}=-1+\sqrt5/2). Em ambos os painéis, os três cruzamentos projetados são distintos e interiores quando apropriado.

**Limite:** a correção altera a parametrização geométrica da forma normal. Não foi demonstrado que esta família corrigida seja a mesma candidata PL construída na AH.858 ou a realização SVG TN-V-008. A ponte geométrica permanece em aberto.


## 34.37. AH.868 — ordem e unicidade dos cruzamentos em todo o movimento

A AH.868 conclui o censo dos cruzamentos da forma normal corrigida para todo (t\in[-1/4,1/4]). As funções (x/(1-4x^2)) e (2x/(1-4x^2)) são estritamente crescentes em ((-1/2,1/2)) e cobrem toda a reta. Isso prova a existência e unicidade de um cruzamento AC e um BC em cada instante; AB permanece com seu único cruzamento em (x=0).

Para (t<0), a ordem é AC–BC–AB; para (t>0), AB–BC–AC. Em (t=0), os três eventos formam um único ponto triplo na projeção. A CI `53199919302` passou com aritmética simbólica exata, verificando também transversalidade dos cruzamentos e separação espacial pelos níveis distintos dos três fios.

**Limite:** isso fecha a análise paramétrica da nova forma normal, não a ponte entre essa forma normal e o SVG/candidata PL TN-V-008.


## 34.38. AH.869 — sinais orientados e hierarquia over/under

A AH.869 calcula, em cada cruzamento do SVG transportado ao disco comum, o sinal do determinante dos vetores tangentes dos dois fios, com orientação da esquerda para a direita e pares rotulados AB, AC e BC. Nos eventos em vértices PL, são considerados os germes de entrada e saída; a auditoria exige sinal não nulo e consistente.

A comparação com a forma normal corrigida da AH.867 resulta, nos dois painéis, em:

| Par | Sinal orientado SVG | Sinal da forma normal | Sobreposição |
|---|---:|---:|---|
| A–B | +1 | +1 | A sobre B |
| A–C | −1 | −1 | A sobre C |
| B–C | −1 | −1 | B sobre C |

CI AH.869 (`53200252729`): **success**. Os sinais coincidem nos painéis Before/After; a hierarquia de alturas A>B>C também coincide.

**Conclusão:** junto com AH.859 e AH.868, os dados combinatórios orientados dos diagramas extremos estão alinhados: ordem dos cruzamentos em cada fio, sinais e informação over/under. Isso é mais forte que comparar apenas a ordem dos eventos. Ainda assim, não produz uma conjugação ambiente ponto a ponto, uma isotopia relativa aos seis extremos entre as duas realizações, ou uma identificação geométrica direta entre o SVG e a família corrigida.


## 34.39. AH.870 — certificado consolidado da assinatura orientada

A AH.870 integra a auditoria de ordem de eventos, sinais e alturas em um único teste reproduzível. O SVG Before coincide com a forma normal corrigida em (t=+1/4), e o SVG After com (t=-1/4). As ordens rotuladas ao longo dos fios são invertidas entre os painéis. Os sinais orientados dos pares AB, AC e BC são (+1,-1,-1) nos dois painéis, e a hierarquia de alturas é A>B>C.

CI AH.870 (`53200482435`): **success**. A aprovação certifica a assinatura combinatória orientada dos dois diagramas extremos. Não constrói uma homeomorfia planar que preserve as identidades dos cruzamentos nem uma conjugação ambiente ponto a ponto entre o SVG e a forma normal. A AH.861 continua impedindo a equivalência planar rotulada global, enquanto AH.858 fornece a isotopia ambiente da candidata PL específica.


## 34.40. AH.871 — correspondência PL componente a componente

A AH.871 avança da assinatura combinatória para mapas PL explícitos em cada arco. Para cada painel e fio, a sequência dos quatro marcos (extremo inicial, cruzamento 1, cruzamento 2, extremo final) é preservada. Os parâmetros dos cruzamentos na poligonal do SVG são extraídos por interseção exata de segmentos; a aplicação entre os parâmetros de origem e os quatro vértices da poligonal-alvo é linear por partes.

CI AH.871 (`53200695244`): **success**. Todas as inclinações dos mapas de intervalo são estritamente positivas. Portanto, cada um dos seis arcos (três fios em cada painel) é PL-equivalente, com orientação e marcos rotulados preservados, ao arco correspondente na forma normal corrigida. As alturas-alvo são distintas, A>B>C.

**Limite:** equivalências individuais não fornecem automaticamente uma única aplicação ambiente tridimensional compatível. A extensão conjunta a um homeomorfismo da 3-bola permanece não demonstrada. A obstrução planar rotulada AH.861 continua respeitada.


## 34.41. AH.872 — auditoria de coordenadas dos seis extremos

A AH.872 compara exatamente as coordenadas dos extremos marcados do SVG transportado e da forma normal corrigida. Os rótulos A_L, A_R, B_L, B_R, C_L e C_R são preservados, mas as coordenadas numéricas diferem nas duas cartas. Por exemplo, A vai de ((-50,87)) a ((17,-98)) na carta do SVG, enquanto a carta normalizada usa ((-1/2,0)) e ((1/2,0)). O mesmo ocorre com B e C.

CI AH.872 (`53200945349`): **success**. Portanto, não se pode assumir que a aplicação de fronteira seja a identidade nas coordenadas atuais. É necessário compor com uma aplicação PL que leve os seis pontos marcados aos seus correspondentes. Isso não é uma obstrução a uma equivalência; é uma condição de construção que precisa ser incluída explicitamente. A AH.831 oferece um mapa de discos abstratos, ainda sem compatibilidade demonstrada com todos os fios e com uma extensão ambiente 3D.


## 34.42. AH.873 — mapa PL da fronteira a partir dos seis extremos reais

A AH.873 constrói o mapa de fronteira usando os seis pontos do próprio SVG, não vértices abstratos escolhidos previamente. A ordem cíclica marcada é (R_B,R_A,R_C,L_B,L_A,L_C), e o alvo é o hexágono normalizado da forma normal corrigida.

A fronteira Before contém três pontos marcados consecutivos colineares. Isso não impede o mapa: a triangulação em leque a partir do centroide possui seis triângulos não degenerados. A auditoria exata verifica giros não positivos, área estritamente negativa de cada triângulo e razões positivas entre determinantes fonte/alvo. No After, os seis triângulos também são estritamente orientados. CI AH.873 (`53201235076`): **success**.

O resultado é um homeomorfismo PL dos discos marcados, com correspondência explícita dos seis extremos reais. Ainda não demonstra que os três fios completos sejam levados aos fios-alvo, nem que o mapa se estenda a um homeomorfismo ambiente 3D compatível com AH.871.


## 34.43. AH.874 — compatibilidade da fronteira com os mapas individuais dos fios

A AH.874 verificou que o mapa de disco comum se restringe aos seis extremos exatamente como os mapas individuais de arcos da AH.871. Para ambos os painéis, A conecta (L_A) a (R_A), B conecta (L_B) a (R_B), e C conecta (L_C) a (R_C). O leque construído na carta comum possui seis triângulos orientados e não degenerados; todas as razões de determinantes afins são positivas.

A primeira execução falhou porque misturava coordenadas do SVG bruto (AH.873) e coordenadas do disco comum (AH.871). A correção não mascara o problema: a distinção entre cartas foi registrada e a construção AH.874 foi feita diretamente na carta comum. CI AH.874 (`53201644220`): **success**.

**Limites:** a transição da carta bruta para a carta comum ainda não foi composta com AH.873. A concordância dos seis extremos não prova que o mapa de disco leva os traços interiores completos aos fios-alvo, nem que exista uma extensão ambiente tridimensional comum.


## 34.44. AH.875 — transição PL da fronteira entre as duas cartas

A AH.875 fecha a compatibilidade de cartas na fronteira. O hexágono de origem é formado pelos seis extremos reais do SVG; o hexágono-alvo é formado pelos extremos dos caminhos transportados ao disco comum. A ordem cíclica marcada é mantida em Before e After.

A auditoria exata confirma convexidade fraca no mesmo sentido e seis triângulos de leque não degenerados em cada carta. Todas as razões de determinantes afins correspondentes são positivas. CI AH.875 (`53201799320`): **success**. Portanto, a correspondência dos seis vértices se estende a um homeomorfismo PL de discos, preservando orientação e rótulos.

**Limite:** a transição certificada é de discos/fronteiras. Ainda falta verificar que o mapa escolhido transporta os traços interiores completos dos três fios de modo compatível com AH.871 e AH.874, e não há extensão ambiente 3D demonstrada.


## 34.45. AH.876 — auditoria dos traços interiores completos

A AH.876 compara os traços completos dos três fios após aplicar o mapa em leque de seis extremos com os caminhos transportados ao disco comum em AH.871. A igualdade é testada nas duas inclusões, com aritmética racional exata.

No Before, a imagem do mapa e o traço de referência não coincidem em nenhum dos fios: A apresenta 3 e 15 segmentos falhos nas duas direções; B, 5 e 9; C, 7 e 10. No After, os três traços saem do hexágono dos seis extremos, nos pontos A ((920,370)), B ((920,190)) e C ((920,430)). Assim, o mapa em leque nem sequer está definido em todos os pontos necessários.

CI AH.876 (`53202330164`): **success** para o certificado negativo. A fronteira marcada de AH.875 está compatível nos seis extremos, mas não fornece o mapa dos traços interiores completos. O resultado invalida o uso desse leque de seis pontos como ponte entre as duas realizações.

**Escopo:** não é uma obstrução topológica geral nem prova de inexistência de extensão ambiente. O próximo modelo deverá usar uma região que contenha os caminhos completos e uma triangulação comum adaptada aos seus vértices e segmentos.


## 34.46. AH.877 — envoltórias convexas dos fios completos

A auditoria exata dos vértices do SVG produz envoltória convexa de 5 vértices no Before e de 4 vértices no After, após normalizar a translação horizontal do segundo painel. Em ambos, os seis extremos rotulados estão na fronteira e todos os vértices dos caminhos pertencem à envoltória. Pela convexidade, todos os segmentos dos três caminhos também estão contidos no domínio.

CI AH.877 (`53202654133`): **success**. Essa construção resolve a falha de domínio identificada na AH.876: agora os caminhos completos estão cobertos. Não resolve, por si só, a correspondência PL entre as duas envoltórias; o próximo passo precisa construir uma triangulação comum ou um mapa que preserve os seis extremos e os traços interiores.


## 34.47. AH.878 — estrutura combinatória exata dos traços

A extração racional dos traços completos fornece, tanto no Before quanto no After, um grafo conexo com 15 vértices e 15 arestas. Seis vértices são extremos de grau 1, seis são vértices intermediários de grau 2 e três são cruzamentos de grau 4. A identidade de Euler dá (F=2).

Cruzamentos Before: AB ((230,250)), AC ((450,250)), BC ((22800/67,20760/67)). Cruzamentos After: AB ((450,370)), AC ((230,370)), BC ((22760/67,20780/67)). CI AH.878 (`53202953739`): **success**.

O perfil abstrato coincide, mas a correspondência marcada ainda precisa ser demonstrada: devem ser preservados os rótulos A/B/C, a ordem dos vértices ao longo de cada fio e a associação de cada cruzamento ao par de fios. O resultado não certifica isotopia 3D.


## 34.48. Reconciliação de estado — AH.848–879 (01/01/2027)

Esta seção substitui qualquer leitura de que o estado do TN-V-008 esteja completo ou homologado como uma equivalência geométrica global. Ela consolida os certificados e suas limitações até AH.882.

### Auditorias de simplicidade e cruzamentos

AH.848–853 foram homologadas no escopo de alinhamento dos extremos e de ausência de auto-interseções de cada fio na candidata PL: a AH.853 reconciliou por MDC as 59 raízes algébricas distintas e cobriu 228 células abertas para pares não adjacentes do mesmo fio. A correção é relevante porque a AH.852 não havia decidido a igualdade de raízes antes de fundir intervalos.

**AH.854 permanece não homologada.** A CI `53195876104` falhou na auditoria inter-fios por pares de segmentos. AH.855 corrigiu o censo nos extremos, contando pontos geométricos únicos: um cruzamento por par AB, AC e BC em ambos os painéis; o AC do Before tem duas incidências segmentares adjacentes, mas é um único ponto. AH.856 reuniu os eventos intermediários por instante algébrico e ponto geométrico: 108 instantes globais e cinco pontos de contato únicos (três AC, dois BC), cada um com duas incidências segmentares. Essa reconciliação explica a duplicidade de representantes, mas não converte AH.854 em certificado positivo, nem prova a constância dos cruzamentos e dos dados over/under em todo o parâmetro. AH.857 encontrou um cruzamento de cada par em 109 amostras racionais de células abertas; amostragem não é prova de constância em cada célula.

### Candidata espacial e correspondência com a forma normal

AH.858 certifica a candidata PL obtida ao transportar os dois painéis SVG ao disco comum e interpolar os vértices correspondentes; AH.881 explicita sua separação espacial uniforme e a extensão ambiente relativa aos seis extremos. AH.859–870 comparam ordem dos eventos, sinais, alturas e sistemas locais de rotação com a forma normal. AH.871–882 refinam a ponte: AH.882 constrói um homeomorfismo PL comum entre o disco retangular da forma normal e o disco comum, e usa isotopias de arcos independentes em faixas de altura disjuntas para identificar cada painel SVG com o representante PL extremo correspondente. Não se afirma uma única aplicação planar que transporte simultaneamente os três fios.

AH.873–875 construíram mapas PL de discos marcados e transições de cartas usando os seis extremos. A AH.876 demonstrou que o leque de seis extremos não transporta os traços completos: no After há partes dos fios fora do domínio hexagonal. **Esse resultado refuta apenas a ponte específica de seis extremos; não prova a inexistência de outro homeomorfismo de discos ou triangulação comum.** AH.877 construiu envoltórias convexas que cobrem os traços completos. AH.878 extraiu os grafos planares: 15 vértices, 15 arestas, sequência de graus (1^6,2^6,4^3) em cada painel.

### AH.7.879 — isomorfismo combinatório marcado estrito

CI `53212325699` (**success**) testou a preservação simultânea dos seis extremos rotulados, dos fios A/B/C, dos cruzamentos AB/AC/BC e da orientação L→R em cada fio. As palavras dos vértices marcados são:

| Fio | Before | After |
|---|---|---|
| A | (L_A<AB<AC<R_A) | (L_A<AC<AB<R_A) |
| B | (L_B<AB<BC<R_B) | (L_B<BC<AB<R_B) |
| C | (L_C<BC<AC<R_C) | (L_C<AC<BC<R_C) |

A ordem dos dois cruzamentos inverte-se em todos os três fios; por isso, as nove arestas marcadas mudam. Não existe isomorfismo de grafos que preserve todos esses dados simultaneamente. A conclusão é uma obstrução à equivalência planar marcada estrita, compatível com a natureza tridimensional do movimento de Reidemeister III.

### Limite epistemológico atual

Até AH.882, há uma isotopia ambiente da candidata PL derivada do SVG, relativa aos seis extremos (AH.858/AH.881), e uma identificação ambiente, relativa à fronteira do cilindro, de cada painel extremo com o representante PL correspondente da forma normal (AH.882). Não há um único homeomorfismo planar comum aos três fios nem uma conjugação ponto a ponto das parametrizações. A obstrução AH.861 permanece válida. Os capítulos 33 e 34 continuam documentos técnicos parciais, não liberados para submissão e dependentes de revisão matemática externa.


### AH.7.880 — obstrução não marcada com seis extremos fixos

As CI `53214440129` e `53215334528` (success) executaram `verificadores/tn_v_008_unmarked_endpoint_fixed_graph_isomorphism.py`. O verificador reconstrói exatamente os grafos completos Before/After, com 15 vértices e 15 arestas, fixa os seis extremos nomeados e esquece os rótulos dos fios A/B/C e dos cruzamentos AB/AC/BC. A versão inicial testava 4320 bijeções preservando também os vértices de grau 2, mas estes são subdivisões não intrínsecas. A verificação topológica corrigida os suprime: o núcleo tem 9 vértices e 9 arestas (seis extremos fixos e três vértices de grau 4), restando 3! = 6 permutações. Nenhuma preserva a adjacência; também não há isomorfismo compatível com sistemas de rotação preservadores ou reversores de orientação.

Esse resultado fortalece a obstrução da AH.879: a ausência de isomorfismo não depende apenas dos rótulos de fios e cruzamentos. Ainda assim, trata-se de uma obstrução entre os grafos de projeção fixos com seis extremos identificados. Não é uma obstrução à isotopia ambiente 3D, pois uma isotopia pode atravessar eventos de Reidemeister e alterar a projeção. AH.858/AH.881 certificam uma isotopia ambiente da candidata PL interpolada a partir dos dois painéis SVG após transporte ao disco comum, relativa aos seis extremos marcados. Não se afirma fixação da fronteira inteira do disco de projeção nem conjugação ponto a ponto com a forma normal do Capítulo 33. AH.854 permanece não homologada; AH.855–856 têm escopo limitado; AH.876 refuta somente o leque específico.


## AH.7.881 — separação espacial uniforme e extensão relativa

A CI `53215873163` reexecuta AH.858 e seus pré-requisitos algébricos. O certificado confirma seis extremos fixos, 38 trajetórias de vértices PL correspondentes e contenção de toda a família no quadrado `[-100,100]^2`. No levantamento espacial, os níveis constantes são `z_A=2`, `z_B=1`, `z_C=0`, de modo que a distância entre fios distintos é uniformemente pelo menos 1. A AH.858 já verifica segmentos adjacentes; AH.851/AH.853 classificam os eventos e as células para segmentos não adjacentes do mesmo fio. Logo, cada instante é uma união de três intervalos PL embutidos, e a família é uma isotopia do tangle relativa aos seis extremos. Pelo teorema PL de extensão de isotopias, ela se estende a uma isotopia ambiente de `R^3` que fixa os seis extremos.

**Limite:** a conclusão é relativa aos seis extremos, não à fronteira inteira do disco de projeção. Não se construiu uma conjugação ponto a ponto com a forma normal analítica do Capítulo 33, nem se classificou completamente o filme de projeção intermediário. Verificador: `verificadores/tn_v_008_uniform_spatial_separation.py`; diário: [AH.7.881](../diario_de_pesquisa/etapa-583cz3ah7-881-tn-v-008-separacao-espacial-uniforme-2027-01-01.md).


## AH.7.882 — ponte PL para os diagramas extremos da forma normal

A CI `53217136637` (success) constrói um mapa PL comum entre o disco retangular da forma normal, com 18 vértices de fronteira (incluindo subdivisões colineares), e o disco comum de AH.833, também com 18 vértices. Os 18 triângulos de leque são não degenerados e todas as razões de determinantes são positivas; os seis extremos marcados são correspondidos exatamente.

Para Before (`t=+1/4`) e After (`t=-1/4`), os arcos-alvo PL têm os três cruzamentos algébricos exatos, um por par AB, AC e BC, e a ordem de cruzamentos coincide com a dos traços SVG. Após o transporte pelo mapa de disco, cada arco-alvo e o arco SVG correspondente são arcos PL próprios no mesmo disco, com os mesmos extremos. A simplicidade dos arcos SVG é sustentada pela reexecução AH.858/AH.851/AH.853; os arcos-alvo são gráficos PL com coordenada x crescente.

Pelo teorema PL de isotopia de arcos no disco, cada par de arcos correspondentes pode ser relacionado por uma isotopia do disco fixa na fronteira. Como os três fios estão em níveis espaciais distintos, essas isotopias podem ser estendidas em faixas de altura disjuntas e compostas. Isso fornece uma isotopia ambiente do tangle relativa à fronteira do cilindro e aos seis extremos marcados. A construção depende da altura e, portanto, não fornece um único homeomorfismo planar simultâneo; a obstrução AH.861 não é contradita.

**Limite:** o resultado identifica cada painel com o representante PL extremo da forma normal, não por conjugação ponto a ponto, mas por isotopia ambiente. A forma normal analítica corrigida de AH.867 permanece separada geometricamente; a ponte é de equivalência dos arcos. Verificador: `verificadores/tn_v_008_normal_form_endpoint_bridge.py`; diário: [AH.7.882](../diario_de_pesquisa/etapa-583cz3ah7-882-ponte-pl-alturas-separadas-forma-normal-2027-01-01.md).


## AH.7.883 — composição pela forma normal corrigida

A CI `53217136631` (success) reexecuta AH.882 e AH.867 e verifica a composição das equivalências. Após transladar os níveis para `z_A=2`, `z_B=1`, `z_C=0`, a forma normal corrigida usa

`F_t(x,y,z)=(x,y+t(1-4x²)(z-1)(z-2)/2,z)`.

O jacobiano é 1, a inversa é explícita e os seis extremos são fixos para todo t. Em `t=±1/4`, os marcos de cruzamento algébricos da curva C corrigida coincidem com os marcos do representante PL AH.871; a curva C é um gráfico simples, com extremos fixos. A e B coincidem com os arcos retilíneos. Pelo teorema de isotopia de arcos no disco, o representante PL e o arco analítico corrigido de C são isotópicos relativamente à fronteira. As isotopias por fio estendem-se em faixas de altura disjuntas.

A fatoração é: SVG Before → representante PL em `t=+1/4` → forma corrigida em `t=+1/4` → forma corrigida em `t=−1/4` → representante PL em `t=−1/4` → SVG After. Portanto, os dois painéis SVG são relacionados por isotopia ambiente relativa aos seis extremos, através da forma normal corrigida do Capítulo 33. A ponte de arcos usa o teorema PL e não fornece uma fórmula explícita única para a isotopia composta. Não há conjugação ponto a ponto nem um mapa planar comum aos três fios; a obstrução AH.861 permanece.

Verificador: `verificadores/tn_v_008_composite_normal_form_isotopy.py`; diário: [AH.7.883](../diario_de_pesquisa/etapa-583cz3ah7-883-composicao-isotopia-forma-normal-2027-01-01.md).


## AH.7.884 — isotopia explícita por gráficos para o arco C

A AH.884 constrói uma isotopia explícita entre o arco PL de C em cada painel e a curva analítica corrigida. Se `g` é a interpolação linear por partes dos quatro nós (extremos e cruzamentos AC/BC) e `f(x)=-x+t(1-4x²)`, define-se `f_s=(1-s)g+s f`. Os dois gráficos coincidem nos quatro nós. A CI `53218298563` verifica monotonicidade estrita de `f`, `f-x` e dos dados nodais de `g`; logo, para todo s, os únicos cruzamentos de C_s com A e B são AC e BC, fixos. O valor em x=0 mantém sinal não nulo, evitando contato com o cruzamento AB. A e B permanecem fixos.

**Precisão:** os arcos intermediários são gráficos contínuos, em geral não PL, porque combinam uma função linear por partes com uma quadrática. Portanto, a AH.884 não deve ser chamada de isotopia PL. Ela explicita somente a passagem representante PL→curva analítica corrigida. A passagem SVG→PL continua a usar o teorema PL de isotopia de arcos de AH.882.

Verificador: `verificadores/tn_v_008_explicit_graph_arc_isotopy.py`; diário: [AH.7.884](../diario_de_pesquisa/etapa-583cz3ah7-884-isotopia-explicita-grafos-corrigidos-2027-01-01.md).


## AH.7.886 — preservação da contagem projetada em todo o filme

A CI `53229141457` (success) verifica 108 instantes algébricos globais e 217 células abertas do parâmetro. Em todas as células, cada par A–B, A–C e B–C tem exatamente um cruzamento geométrico próprio. Os cinco contatos de vértice (três A–C e dois B–C) são passagens da mesma interseção pela subdivisão PL: as células imediatamente anterior e posterior mantêm um cruzamento para o par correspondente. Isso resolve a discrepância dos indicadores segmentares da AH.854 no escopo da contagem geométrica projetada, mas não certifica por si só a coerência over/under ou uma isotopia ambiente. **AH.854 permanece não homologada.** Verificador: `verificadores/tn_v_008_interstrand_crossing_census.py`; [diário AH.7.886](../diario_de_pesquisa/etapa-583cz3ah7-886-tn-v-008-censo-exato-cruzamentos-interfios-2027-01-02.md).
