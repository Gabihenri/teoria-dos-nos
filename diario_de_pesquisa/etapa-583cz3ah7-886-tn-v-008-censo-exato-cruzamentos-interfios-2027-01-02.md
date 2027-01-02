# AH.7.886 — censo exato dos cruzamentos inter-fios em todas as células do filme PL

**Data:** 02/01/2027  
**Estado:** HOMOLOGADA no escopo de preservação da contagem de cruzamentos projetados; CI `53229141457` (success).  
**Dependências:** AH.7.855 (censo geométrico dos extremos), AH.7.856 (agrupamento global dos eventos), AH.7.858 (levantamento espacial, alturas constantes distintas).

## 1. Problema

A AH.854 havia detectado mudanças nos indicadores por par de segmentos, mas esses indicadores não são invariantes quando um cruzamento passa por um vértice da subdivisão PL. A AH.855 mostrou que os diagramas extremos têm um ponto geométrico único por par de fios; a AH.856 agrupou os eventos algébricos intermediários em cinco pontos geométricos únicos. Faltava verificar a contagem de cruzamentos em todas as células abertas do parâmetro e relacionar cada evento de vértice às células adjacentes.

## 2. Método exato

O verificador `verificadores/tn_v_008_interstrand_crossing_census.py` reutiliza a parametrização racional comum e a reconciliação exata de raízes da AH.854/AH.856. Para cada par A–B, A–C e B–C, reúne os polinômios de orientação de todos os pares de segmentos e constrói a partição global do intervalo do parâmetro.

Em cada célula aberta, escolhe um ponto racional e conta interseções próprias por coordenadas racionais exatas, deduplicando incidências segmentares pelo ponto geométrico. Em cada instante algébrico, usa sinais algébricos exatos e igualdade algébrica de coordenadas para agrupar os contatos de vértice; então compara os resultados nas células imediatamente anterior e posterior.

## 3. Resultado da CI 53229141457

- 108 instantes algébricos globais distintos.
- 217 células abertas verificadas.
- Em todas as células: exatamente um cruzamento geométrico para cada par A–B, A–C e B–C.
- Cinco eventos geométricos mediados por vértices: três do par A–C e dois do par B–C; nenhum do par A–B.
- Em cada um dos cinco eventos, as células adjacentes mantêm um cruzamento para o par correspondente.
- O verificador terminou com **PASS**.

Os cinco eventos são passagens de um cruzamento pelo vértice da subdivisão: não são criação nem desaparecimento de cruzamento. O diagnóstico segmentar bruto da AH.854, portanto, não pode ser interpretado como mudança topológica sem deduplicação geométrica.

## 4. Limites e classificação

**Demonstrado neste escopo:** preservação da contagem de cruzamentos projetados para cada par de fios em todas as 217 células abertas, com classificação dos cinco eventos de vértice e comparação das células adjacentes.

**Não demonstrado por esta etapa isoladamente:** coerência completa da ordem over/under durante o filme, ausência de colisões espaciais em cada instante crítico ou uma isotopia ambiente explícita. O levantamento de alturas distintas da AH.858 é uma dependência relevante, mas esta etapa não o reexecuta como parte do mesmo certificado composto.

**AH.854 permanece NÃO HOMOLOGADA.** AH.886 é um certificado positivo e mais preciso para a contagem geométrica projetada; não deve ser apresentado como homologação automática da auditoria inter-fios completa. A identificação original da colagem C15 e a classe em `Wh(C15)` continuam em aberto.

## Revalidação após correção do polinômio de orientação — 02/01/2027

A homologação inicial descrita acima dependia da fórmula de orientação anterior, que não representava a interpolação PL antes/depois. Após o registro de correção `diario_de_pesquisa/correcao-formula-orientacao-interpolacao-PL-AH854-2027-01-02.md`, a função-fonte foi corrigida no commit `46e3ac44` e a referência de contagem foi atualizada com justificativa formal no commit `bd508f47`.

A CI AH.886 run 15 (`53268918706`) terminou **success** no commit `469710622ef5bd318db080af9a23786c0a7283d4`. O log confirma:
- 221 instantes algébricos globais distintos;
- 443 células abertas verificadas exatamente;
- em todas as células, um cruzamento geométrico para cada par AB, AC e BC;
- 11 pontos de evento mediados por vértices, distribuídos AB=0, AC=5, BC=6;
- em cada ponto, o cruzamento do par correspondente é preservado nas duas células abertas adjacentes.

**AH.886 revalidada e homologada novamente no escopo estrito do censo de cruzamentos projetados para o filme PL corrigido.** Esta conclusão não certifica ordem over/under em todos os instantes, ausência de colisão espacial tridimensional nem isotopia ambiente explícita. A AH.854 permanece NÃO HOMOLOGADA: a sua asserção original de zero contatos/zero transições continua falhando com 24 incidências e 22 transferências locais, que exigem uma formulação de aceitação própria e uma auditoria topológica.

## Auditoria da construção de células — pendente de nova homologação AH.886

Uma revisão posterior identificou que a implementação anterior de AH.886 construía a lista de amostras acrescentando os extremos inferior e superior de cada isolador de raiz e tomando o ponto médio de **todos** os subintervalos. Isso inclui pontos médios dentro dos isoladores, que não são células livres de eventos. Além disso, o mapeamento dos índices usados para escolher as células adjacentes a cada raiz não correspondia à sequência real de amostras. Portanto, a CI AH.886 run 15 (`53268918706`) não basta para certificar a preservação nas células adjacentes, apesar de ter passado as asserções então implementadas.

Correção no commit `890f04cb`: AH.886 agora usa `base.event_cells(roots)`, que exclui integralmente os intervalos isoladores, e amostra somente os intervalos abertos entre eles. Com 221 raízes globais, são 222 células abertas certificadas. A indexação de células adjacentes a cada raiz passa a ser consistente com essa lista. A nova CI AH.886 run 16 (`53269530183`) está pendente; até sua conclusão, a certificação anterior de preservação adjacente fica **sob revisão**.

A AH.888 run 4 (`53269302894`) também usa `event_cells` e passou em 222 células, 666 observações e ordem A>B>C. Esse resultado é independente da construção defeituosa de AH.886, mas a verificação final de AH.886 ainda precisa passar para confirmar a preservação do cruzamento nas duas células adjacentes a cada um dos 11 pontos.

A identidade algébrica dos 11 pontos e as 22 transições do ledger global permanecem resultados do ledger corrigido (run 13), mas a afirmação de preservação do cruzamento em células adjacentes aguarda AH.886 run 16. AH.854 continua NÃO HOMOLOGADA.

### CI AH.886 run 16 e correção de execução

O run 16 (`53269530183`) falhou por erro de implementação no próprio patch de auditoria: foi chamada a função `base.event_cells`, mas o módulo AH.886 não define o alias `base`. A fórmula matemática e as asserções não foram executadas até o fim. O erro foi corrigido no commit `0f021595` implementando localmente a construção dos intervalos entre isoladores, com exclusão completa de cada isolador. O run 17 (`53269676555`) está em execução. Até o resultado do run 17, AH.886 permanece sem revalidação final após a correção de amostragem.

## Resultado final da reauditoria AH.886 — run 17 (02/01/2027)

CI AH.886 run 17 (`53269676555`), commit `0f021595091e337b064faac81813e7890fcd0575`: **success**. Com a construção corrigida que exclui integralmente os intervalos isoladores, foram verificados:
- 221 instantes algébricos globais distintos;
- 222 células abertas livres de eventos, amostradas exatamente;
- contagem de cruzamentos constante em todas as células: AB=1, AC=1, BC=1;
- 11 pontos de evento mediados por vértices;
- distribuição dos pontos: AB=0, AC=5, BC=6;
- asserções de preservação do cruzamento nas células adjacentes aos eventos passaram.

A auditoria AH.886 está, portanto, revalidada para o filme PL corrigido e para o predicado de cruzamento geométrico próprio usado pelo verificador. O resultado não elimina os 24 contatos extremo-segmento nem as 22 mudanças de estado de pares de segmentos no ledger global. A CI AH.854 run 10 (`53269676577`) voltou a falhar na condição original de aceitação, com esses mesmos valores. **AH.854 continua NÃO HOMOLOGADA**; AH.886 é homologada apenas no escopo de preservação da contagem de cruzamentos nas células abertas e adjacentes.
