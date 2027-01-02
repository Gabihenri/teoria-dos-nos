# Correção registrada — polinômio de orientação da interpolação PL (AH.854/AH.886)

**Data:** 02/01/2027  
**Estado:** correção matemática identificada; revalidação de todas as dependências pendente.  
**Arquivo-fonte afetado:** `verificadores/tn_v_008_semialgebraic_candidate.py`, função `polynomial_orientation`.

## 1. Contrato matemático da interpolação

Os estados `before` e `after` são posições geométricas. Para cada ponto, o filme usa
[
A(t)=A_0+t(A_1-A_0),quad
B(t)=B_0+t(B_1-B_0),quad
C(t)=C_0+t(C_1-C_0).
]
Defina
[
u_0=B_0-A_0,quad u_1=(B_1-A_1)-u_0,
]
[
v_0=C_0-A_0,quad v_1=(C_1-A_1)-v_0.
]
Então
[
det(B(t)-A(t),C(t)-A(t))
=det(u_0,v_0)
+t[det(u_1,v_0)+det(u_0,v_1)]
+t^2det(u_1,v_1).
]

## 2. Defeito localizado

A função anterior calculava (u_0=B_0-A_0), mas definia o segundo vetor como (u_1=B_1-A_1), e analogamente para (v_1). Em seguida, usava esses vetores finais como coeficientes de (t), em vez de subtrair os vetores iniciais. Assim, a expressão coincidia em (t=0), mas em geral não representava a orientação das posições interpoladas para (t>0), nem em (t=1).

A chamada nos verificadores passa efetivamente posições `before` e `after`, não velocidades. Portanto, a correção necessária é substituir os vetores finais pelos incrementos (u_1=(B_1-A_1)-(B_0-A_0)) e (v_1=(C_1-A_1)-(C_0-A_0)).

## 3. Evidência independente

O verificador `verificadores/tn_v_008_orientation_polynomial_consistency.py`, workflow AH.854 Global Algebraic Event Ledger run 12 (`53268553699`), executou com sucesso e comparou 1.576 orientações:
- polinômios exatamente iguais: 0/1.576;
- igualdade em (t=0): 1.576/1.576;
- igualdade em (t=1): 0/1.576.

Os dois registros de fronteira que o ledger anterior classificava como contato não finito foram avaliados diretamente nas coordenadas. Para ambos, os sinais geométricos diretos em (t=1) são ((+1,-1,-1,+1)), correspondendo a cruzamento próprio; os sinais obtidos dos polinômios antigos divergem. Isso confirma a necessidade de corrigir a função antes de confiar nos eventos e isoladores.

## 4. Escopo da correção e integridade

Esta nota é registrada **antes** da alteração da função-fonte. A correção proposta altera somente a fórmula que constrói os coeficientes do determinante, mantendo:
- os mesmos estados geométricos antes/depois;
- os mesmos pares de fios e pares de segmentos;
- os mesmos critérios de incidência finita;
- todas as asserções originais de aceitação, sem relaxamento ou remoção.

Após a alteração, devem ser reexecutados os verificadores semialgébricos e os censos AH.854/AH.886. Se alguma asserção falhar, ela não deve ser ajustada para forçar aprovação; a falha deve ser analisada e registrada como consequência da correção matemática.

## 5. Impacto provisório nas conclusões anteriores

Até a reexecução:
- as 108 raízes globais e 217 células reportadas por AH.886 não estão validadas para a interpolação efetiva;
- os 12 registros de contato e 16 mudanças do ledger AH.854 são contagens da fórmula anterior, não resultados certificados do filme geométrico;
- as quatro classes de pontos interiores obtidas com raízes da fórmula anterior ficam em revisão;
- AH.886 deve ser tratada como **homologação anterior sob auditoria de dependência**, restrita à execução com a fórmula antiga;
- AH.854 permanece **NÃO HOMOLOGADA**.

Não se altera nem se apaga o histórico das CIs anteriores. Seus resultados permanecem registrados com a ressalva de dependência agora identificada. A colagem original C15 e `Wh(C15)` continuam em aberto.

## 6. Reexecução após correção da função-fonte

A função `polynomial_orientation` foi corrigida no commit `46e3ac44`, usando os incrementos dos vetores relativos, conforme a fórmula da seção 1. Nenhuma asserção de aceitação foi removida ou alterada.

A CI original AH.854 foi reexecutada no run `53268655020` e **falhou nas asserções originais**, com os dados agora calculados pela fórmula corrigida:
- 394 pares de segmentos móveis;
- 432 raízes algébricas distintas;
- 1.039 verificações de células adjacentes;
- 24 incidências de extremo em segmento oposto;
- zero segmentos degenerados;
- 22 mudanças de estado por par de segmentos;
- contagens de cruzamento nos extremos: AB (1\to1), AC (0\to1), BC (1\to1).

A falha ocorre na asserção original `endpoint_contacts==0 and degeneracies==0 and transitions==0`. Ela foi preservada. Esses números mostram que o filme interpolado, sob a fórmula corrigida, ainda contém eventos que exigem classificação; não autorizam homologação. O censo AH.886 está sendo reexecutado com a mesma função corrigida e sua antiga homologação fica suspensa até a nova CI e auditoria do log.

O verificador independente de consistência foi incluído no workflow diagnóstico, que agora também observa alterações no arquivo-fonte de polinômios. A reexecução após a correção está em curso no run `53268714704`; deve confirmar 1.576/1.576 polinômios iguais à expansão direta antes de usar os novos isoladores.

## 7. Correspondência corrigida e atualização do censo AH.886

A reexecução do ledger global com a fórmula corrigida (AH.854 diagnostic run 13, `53268714704`) produziu:
- 432 registros locais de evento par-de-segmentos;
- 221 instantes algébricos globais;
- 22 incidências interiores de extremo em segmento oposto;
- 2 incidências adicionais no limite inicial (t=0);
- 22 mudanças do indicador por par de segmentos.

As 22 incidências interiores agrupam-se em **11 pontos geométricos distintos**, cada qual com duas incidências segmentares adjacentes e duas mudanças de estado opostas. O censo AH.886 corrigido (run `53268655023`) confirmou as mesmas 11 classes, distribuídas AC=5 e BC=6; a asserção antiga que exigia 4 falhou. O censo também passou pela verificação de que cada par de fios tem um cruzamento geométrico em cada célula aberta e de que os eventos preservam esse cruzamento nas células adjacentes; a falha foi somente no valor de referência obsoleto 4.

Os dois registros adicionais em (t=0) correspondem a **um único ponto geométrico de fronteira**, no par A–C, compartilhado pelos segmentos A[2]/A[3] e C[5], com coordenadas ((-7205/346,1538/173)). Assim, a correspondência corrigida atual é:
- **12 pontos geométricos distintos de contato**: 11 interiores + 1 no limite (t=0);
- **22 incidências interiores** (duas por ponto interior);
- **22 transições locais** (duas por ponto interior);
- **2 incidências de fronteira** que formam o único ponto em (t=0), sem transição entre células interiores.

Isto substitui as contagens antigas 12 registros/16 transições, que eram produzidas pela fórmula incorreta. A tabela completa de raízes, pares de segmentos, rótulos de incidência e coordenadas está no relatório `auditoria-correspondencia-12-contatos-16-transicoes-AH854-2027-01-02.md` (versão atualizada).

A asserção AH.886 `sum(contact_pairs.values())==4` e a distribuição AC=2, BC=2 são valores de referência derivados do cálculo anterior. **Correção autorizada por este registro:** atualizar os valores esperados para total 11, AC=5, BC=6, mantendo intactas as condições sobre contagem em células abertas, incidência finita e preservação nos intervalos adjacentes. A AH.854 original continua falhando na condição de zero contatos/zero transições; essa condição não será relaxada nesta etapa.

## 10. Revalidação AH.886 — run 15 (02/01/2027)

A CI AH.886 run 15 (`53268918706`) passou no commit `469710622ef5bd318db080af9a23786c0a7283d4`. Resultado: 221 instantes algébricos globais, 443 células abertas verificadas, AB=AC=BC=1 em todas as células, 11 pontos de evento deduplicados (AC=5, BC=6), e preservação de um cruzamento nas células adjacentes de cada ponto. **AH.886 revalidada no escopo estrito de preservação da contagem de cruzamentos projetados.** Não certifica over/under nem isotopia ambiente.

A AH.854 permanece **NÃO HOMOLOGADA**: sua asserção original de zero contatos/zero transições continua falhando. O relatório completo dos 12 pontos e 22 transições foi atualizado com a fórmula corrigida. A conclusão topológica global do filme continua condicional.

## 11. Revalidação espacial e ordem over/under — 02/01/2027

A correção da interpolação foi seguida pela reexecução de dois certificados espaciais independentes:

- **AH.7.881**, run 2 `53268655011`, sucesso no commit `46e3ac44ea2344affa9d7189700a4aa7de1a9765`: AH.853 (cobertura de eventos de auto-interseção), AH.851 (incidência exata em extremos), AH.858 (levantamento espacial PL) e AH.881 (hipóteses de isotopia relativa) passaram. Foram verificados 6 extremos marcados fixos, 38 trajetórias de vértices PL, caixa uniforme ([-100,100]^2), níveis (z_A=2,z_B=1,z_C=0), separações verticais mínimas AB=1, BC=1, AC=2. A conclusão do verificador é uma isotopia ambiente da tangle PL levantada em (mathbb R^3), relativa aos seis extremos marcados.
- **AH.7.888**, run 4 `53269302894`, sucesso no commit `4162bdbc68c05ca99058f1ad23dcaf689f15f1d5`: 222 células abertas e 666 observações de cruzamento; ordem vertical estável A sobre B, A sobre C e B sobre C em todas as células.

Esses certificados dão suporte à conclusão espacial do filme PL TN-V-008 corrigido, mas têm escopos próprios: AH.881 usa os verificadores de embedding/auto-interseção e extensão relativa; AH.888 cobre os cruzamentos genéricos nos interiores das células. Nenhum deles satisfaz a asserção original de AH.854 que exige zero contatos e zero transições. Assim, **a isotopia ambiente da tangle levantada está demonstrada no escopo dos certificados AH.851/AH.853/AH.858/AH.881**, enquanto a homologação AH.854 como ledger sem eventos continua em aberto. A identificação do filme com uma forma normal independente do capítulo 33 ponto a ponto também não é afirmada.

## Auditoria da construção de células — pendente de nova homologação AH.886

Uma revisão posterior identificou que a implementação anterior de AH.886 construía a lista de amostras acrescentando os extremos inferior e superior de cada isolador de raiz e tomando o ponto médio de **todos** os subintervalos. Isso inclui pontos médios dentro dos isoladores, que não são células livres de eventos. Além disso, o mapeamento dos índices usados para escolher as células adjacentes a cada raiz não correspondia à sequência real de amostras. Portanto, a CI AH.886 run 15 (`53268918706`) não basta para certificar a preservação nas células adjacentes, apesar de ter passado as asserções então implementadas.

Correção no commit `890f04cb`: AH.886 agora usa `base.event_cells(roots)`, que exclui integralmente os intervalos isoladores, e amostra somente os intervalos abertos entre eles. Com 221 raízes globais, são 222 células abertas certificadas. A indexação de células adjacentes a cada raiz passa a ser consistente com essa lista. A nova CI AH.886 run 16 (`53269530183`) está pendente; até sua conclusão, a certificação anterior de preservação adjacente fica **sob revisão**.

A AH.888 run 4 (`53269302894`) também usa `event_cells` e passou em 222 células, 666 observações e ordem A>B>C. Esse resultado é independente da construção defeituosa de AH.886, mas a verificação final de AH.886 ainda precisa passar para confirmar a preservação do cruzamento nas duas células adjacentes a cada um dos 11 pontos.

A identidade algébrica dos 11 pontos e as 22 transições do ledger global permanecem resultados do ledger corrigido (run 13), mas a afirmação de preservação do cruzamento em células adjacentes aguarda AH.886 run 16. AH.854 continua NÃO HOMOLOGADA.

## 12. Nova CI AH.854 e estado da AH.886 após correção da auditoria de células

A CI AH.854 run 9 (`53269544748`) foi executada no commit `6a5eab25`. O verificador concluiu o diagnóstico e imprimiu:
- 394 pares móveis de segmentos;
- 432 raízes algébricas distintas;
- 1.039 verificações adjacentes do ledger;
- zero cruzamentos próprios nos instantes de evento;
- 24 incidências extremo-segmento;
- zero segmentos degenerados;
- 22 mudanças locais de estado;
- contagens nos extremos: AB 1→1, AC 0→1, BC 1→1.

A CI terminou em **failure exclusivamente na asserção de aceitação original** `endpoint_contacts==0 and degeneracies==0 and transitions==0`. A saída diagnóstica registra `AH.7.854 exact inter-strand crossing audit: PASS`, mas a condição final de homologação falha pelos 24 contatos e 22 mudanças. Nenhuma asserção foi removida ou relaxada. AH.854 permanece NÃO HOMOLOGADA.

A AH.886 run 16 (`53269530183`) está em execução após a correção da amostragem. Até seu resultado, a preservação de cruzamentos nas células adjacentes permanece sob revisão; os 11 pontos geométricos e 22 transições do ledger global permanecem identificados, mas não devem ser confundidos com a homologação da AH.886.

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


## 13. Reconciliação das interseções nos extremos — AH.7.892 (02/01/2027)

A CI AH.854 Global Algebraic Event Ledger run 15 (`53270220585`), commit `f5e73bfb866103944ed8e84291eb12aeb394fad6`, passou integralmente no escopo diagnóstico. O ledger confirmou 432 registros de pares de segmentos, 221 tempos algébricos globais, 22 incidências interiores que se agrupam em 11 pontos geométricos e 22 mudanças locais de estado; nos extremos do parâmetro, foram registradas duas incidências de fronteira. Totais do predicado original: 24 incidências e 22 mudanças.

O novo verificador AH.7.892, executado no mesmo run, esclareceu uma ambiguidade que não deve ser interpretada como obstrução de paridade:
- contagem de cruzamentos próprios estritamente interiores aos segmentos, no estado inicial: AB=1, AC=0, BC=1;
- no estado final: AB=1, AC=1, BC=1;
- contagem geométrica endpoint-inclusive das poligonais, tanto no estado inicial como no final: AB=1, AC=1, BC=1.

Logo, o cruzamento A–C já existe geometricamente no estado inicial, mas ocorre em vértice de subdivisão e não é contado pelo predicado estrito aplicado a um único par de segmentos. A diferença 0→1 na contagem estrita não é uma mudança da contagem geométrica das poligonais. A tentativa anterior de deduzir uma obstrução por paridade a partir da contagem estrita fica **explicitamente descartada**.

Esta reconciliação não apaga os contatos interiores do filme: as 11 classes algébricas e 22 transições locais continuam registradas, e o ledger também conserva as duas incidências no parâmetro de fronteira. A AH.886 permanece homologada apenas para a preservação da contagem de cruzamentos projetados nas células abertas e adjacentes; não certifica ausência de contatos. A AH.854 continua **NÃO HOMOLOGADA** porque sua condição original de zero contatos e zero transições não foi satisfeita.

Próxima questão técnica: separar, com um predicado independente de subdivisão, os contatos geométricos genuínos entre as três poligonais dos eventos de incidência criados apenas pela troca de pares de segmentos adjacentes. Nenhuma asserção de aceitação deve ser relaxada para obter essa classificação.


## 14. Interpretação geométrica dos 11 eventos interiores — AH.7.893 (02/01/2027)

A reconciliação AH.7.892 impede chamar as 22 mudanças locais de criação/destruição de cruzamentos geométricos. Em cada evento interior, o ledger associa duas incidências de segmentos adjacentes ao mesmo ponto geométrico; a contagem endpoint-inclusive do par de poligonais permanece constante nas células abertas adjacentes (AH.886) e a ordem over/under permanece A>B>C nos interiores das células (AH.888).

A interpretação correta, no estado atual, é **transferência da incidência segmentar de um cruzamento persistente**: o ponto de interseção geométrica é representado, antes e depois do evento, por pares distintos de segmentos adjacentes. Assim:
- 11 classes de ponto geométrico interior (AC=5, BC=6);
- 22 incidências segmentares locais, duas por evento;
- 22 mudanças do predicado estrito por par de segmentos;
- nenhuma mudança na contagem endpoint-inclusive certificada nas células abertas;
- a ordem vertical genérica é estável nas células abertas, mas os instantes algébricos ainda exigem o certificado local espacial correspondente.

Essa interpretação é suportada pela combinação do ledger exato (AH.854 diagnóstico), reconciliação endpoint-inclusive AH.7.892, censo de células AH.886 e auditoria over/under AH.888. Ela **não** converte os eventos em “não contatos”: em cada instante algébrico há coincidência geométrica entre pontos de fios distintos. Portanto, para a asserção original de AH.854 que proíbe qualquer contato, os 11 eventos interiores continuam sendo contatos geométricos reais, não meros artefatos da subdivisão. O que é artefato da subdivisão é a contagem duplicada das duas incidências como dois pontos ou a interpretação das 22 mudanças locais como 22 nascimentos/mortes independentes.

A conclusão adequada é: 11 contatos geométricos interiores persistentes/mediados por vértices, mais duas incidências de fronteira no ledger; a exigência de zero contatos continua não satisfeita. Não se afirma minimalidade do número 11 para outras homotopias ou filmes PL.
