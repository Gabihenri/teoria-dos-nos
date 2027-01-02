# AH.7.854 — correspondência corrigida: 12 pontos geométricos e 22 transições

**Data:** 02/01/2027  
**Estado:** auditoria diagnóstica avançada; **AH.854 NÃO HOMOLOGADA**.  
**Escopo:** filme PL da candidata TN-V-008, pares inter-fios A–B, A–C e B–C.

## 1. Evidência de base e separação de contagens

O ledger global diagnóstico, workflow run `53268168084` (AH.854 Global Algebraic Event Ledger, run 9), concluiu com sucesso no commit `763d43b0`. Resultado:
- 214 registros locais de evento par-de-segmentos;
- 108 instantes algébricos globais distintos;
- 8 incidências de extremo em raízes interiores, organizadas em 4 classes de ponto geométrico;
- 4 registros adicionais de contato nos tempos de fronteira (t=0,1);
- total bruto de 12 registros de contato;
- 16 mudanças de estado do predicado de cruzamento próprio por par de segmentos.

As contagens não são intercambiáveis. O ledger não deve ser lido como “12 eventos topológicos” ou “16 cruzamentos criados/destruídos”. Ele mostra incidências locais e mudanças de um indicador segmentar, que exigem interpretação geométrica.

## 2. Correspondências interiores com identidade de ponto e segmentos

A igualdade dos dois polinômios de coordenadas foi verificada exatamente dentro de cada raiz global. Nos três primeiros casos, duas incidências adjacentes representam o mesmo ponto e a mudança de estado transfere o cruzamento entre dois pares de segmentos que compartilham um vértice.

| Raiz global | Par de fios | Pares de segmentos (índices zero-based) | Incidências | Interpretação local |
|---:|---|---|---|---|
| 26 | B–C | (3,1) e (3,2) | `D_on_AB` / `C_on_AB` | Vértice C[2] incidente ao segmento B[3]; estado passa de (true,false) para (false,true). |
| 32 | A–C | (2,4) e (2,5) | `D_on_AB` / `C_on_AB` | Vértice C[5] incidente ao segmento A[2]; estado passa de (false,true) para (true,false). |
| 57 | A–C | (0,3) e (0,4) | `D_on_AB` / `C_on_AB` | Vértice C[4] incidente ao segmento A[0]; estado passa de (false,true) para (true,false). |
| 86 | B–C | (0,2) e (0,3) | `D_on_AB` / `C_on_AB` | Vértice C[3] toca o segmento B[0]; ambos os indicadores permanecem false. É contato sem transferência do indicador. |

Para cada linha, as duas incidências têm as mesmas coordenadas algébricas. As expressões polinomiais de coordenadas emitidas pelo log são:
- raiz 26: (x=-42775t/2068-775/44), (y=35723t/1551+1439/33);
- raiz 32: (x=-18427t/1384-15093/692), (y=29179t/1384+2386/173);
- raiz 57: (x=-371869t/28520-14091/620), (y=5408977t/256680+2928/155);
- raiz 86: (x=-117943t/5888-4575/256), (y=3434209t/105984+15921/512).

Os intervalos isoladores racionais correspondentes estão no log do run 9. Esta tabela estabelece quatro pontos geométricos interiores com suas incidências segmentares; não resolve ainda a natureza topológica de cada evento em 3D.

## 3. Dezesseis transições: parte explicada e parte ainda inconsistente

O ledger encontrou oito raízes globais com duas mudanças locais cada, totalizando 16:
- raízes 26, 32 e 57: seis mudanças, organizadas em três transferências por vértice confirmadas por incidência finita;
- raízes 44, 54, 84, 90 e 99: dez mudanças em cinco pares de transferências, mas os testes coordenados exatos classificam os extremos colineares como **fora do segmento finito**. Portanto, essas dez mudanças não podem ser descritas como passagem por um vértice incidente ao segmento oposto com base nos dados atuais.

Nos cinco casos não explicados, os sinais dos produtos coordenados foram:
- raízes 44 e 54 (A–C): ((+1,-1));
- raízes 84, 90 e 99 (B–C): ((+1,+1)).

Esses sinais indicam que o ponto colinear está fora do segmento oposto. A troca do indicador estrito não está, portanto, acompanhada pelo contato finito esperado. Isso requer auditoria independente da parametrização, da correspondência entre polinômios e extremos, dos representantes racionais das células e da avaliação antes/depois. **Não reclassificar essas dez mudanças como transferência topológica.**

O censo AH.886 verificou um cruzamento geométrico por par de fios em cada célula aberta. Esse resultado global não explica automaticamente as cinco raízes em que os indicadores locais trocam sem contato finito identificado.

## 4. Quatro registros de fronteira (t=0,1)

O run 9 registrou:
- A–C, (t=0), pares (2,5) e (3,5): ambas as incidências referem-se ao mesmo ponto racional ((-7205/346,1538/173)), com rótulos `B_on_CD` e `A_on_CD`. É uma classe geométrica de fronteira com duas incidências de segmentos adjacentes.
- A–C, (t=1), par (0,2): `closed_segment_hit` sinalizou contato, mas a rotina de extração de incidências não produziu rótulo.
- B–C, (t=1), par (0,4): mesma discrepância — contato detectado pela rotina fechada, mas sem rótulo de extremo finito.

O run 11 comparou os sinais das orientações polinomiais com determinantes calculados diretamente das coordenadas racionais nos tempos de fronteira. Para ambos os registros em t=1, os sinais diretos foram (1,-1,-1,1), isto é, cruzamentos próprios; os sinais da rotina polinomial legada foram (1,1,-1,1) para A–C e (-1,-1,-1,1) para B–C. Logo, os dois registros não são contatos de extremo: são cruzamentos próprios no estado final que a rotina legada classificou incorretamente. Isso demonstra uma inconsistência entre a avaliação polinomial e a geometria interpolada no limite t=1. Os dois registros de t=0 continuam sendo duas incidências segmentares do mesmo ponto racional (-7205/346,1538/173). A contagem bruta 12 não pode ser chamada de 12 contatos geométricos confirmados.

## 5. Estado epistemológico

### Demonstrado em escopo delimitado
- A identidade geométrica de quatro pares de incidências interiores foi confirmada por igualdade algébrica exata das duas coordenadas.
- Nos eventos 26, 32 e 57, o cruzamento segmentar passa entre dois segmentos adjacentes por um vértice finito comum; no evento 86 há contato finito sem mudança do indicador desses dois pares.
- AH.886 demonstrou, separadamente, um cruzamento projetado por par de fios em cada uma das 217 células abertas do filme PL.

### Verificado computacionalmente
- 214 registros locais, 108 raízes globais, 12 registros de contato na contagem diagnóstica anterior e 16 mudanças do indicador segmentar.
- Quatro pontos interiores deduplicados; as incidências e os índices estão discriminados acima.
- Dez das 16 mudanças ocorrem em raízes sem contato finito identificado pelo predicado coordenado atual.

### Condicional
- Interpretação como isotopia exige coerência de alturas over/under, ausência de colisão espacial e extensão ambiente compatível.
- Uma transferência geométrica só é aceita quando a identidade do vértice, sua incidência finita no segmento oposto e a correspondência das células adjacentes forem todas verificadas.

### Em aberto
- Classificar os dois registros de fronteira sem rótulo.
- Explicar ou corrigir as dez mudanças em raízes 44, 54, 84, 90 e 99.
- Fechar a correspondência completa entre os 12 registros e as 16 mudanças, com uma bijeção/diagrama de incidências validado.
- Reexecutar o verificador original AH.854 e reconciliar as asserções sem as alterar.
- Demonstrar coerência over/under e extensão ambiente.

## 6. Integridade do histórico e próximos testes

O arquivo original `verificadores/tn_v_008_interstrand_crossing_audit.py` e suas asserções de aceitação não foram modificados nesta rodada. As alterações foram feitas apenas no verificador diagnóstico `tn_v_008_interstrand_global_event_ledger.py`:
- commit `8173cb0d`: classes de ponto geométrico e proveniência;
- commit `cb1eba77`: testes de extremo e contatos de fronteira;
- commit `9a0723b1`: correção do mapeamento extremo–determinante;
- commit `763d43b0`: vínculo explícito do par de fios no diagnóstico.

O run 9 passou. O run 10 acrescenta sinais e produtos coordenados para os quatro registros de fronteira. Depois dele:
1. auditar os dois registros sem rótulo;
2. adicionar teste independente de interseção por parâmetros (u,v) nas raízes 44, 54, 84, 90 e 99;
3. verificar se as transições são artefatos de orientação, um defeito de correspondência de segmentos ou fenômenos geométricos distintos;
4. comparar com o censo AH.886, sem ampliar seu escopo;
5. somente então propor eventual correção formal, preservando a versão original e registrando diff, justificativa e CI.

**AH.854 continua NÃO HOMOLOGADA.** A colagem geométrica original C15 e `Wh(C15)` continuam em aberto.


## 7. Alerta de consistência das orientações — run 11

A execução AH.854 Global Algebraic Event Ledger run 11 (`53268362878`) passou e comparou, nos quatro registros de fronteira, os sinais do polinômio legado com determinantes diretos calculados das coordenadas interpoladas. Em dois registros em (t=1), os sinais divergem, conforme descrito na seção 4. Esse resultado impede tratar as raízes, transições e contagens do ledger legado como certificado completo até que a fórmula polinomial seja auditada para todo (t).

Foi criado o verificador independente `verificadores/tn_v_008_orientation_polynomial_consistency.py` (commit `49e94022`) e incluído no workflow diagnóstico. Ele compara todos os polinômios legados com a expansão direta de (det(B(t)-A(t),C(t)-A(t))) para (A(t)=A_0+t(A_1-A_0)), etc. A compilação/executação desse teste está em curso no run 12 (`53268553699`). Não houve alteração da função original, nem das asserções AH.854/AH.886.

**Implicação provisória:** os números 12 e 16 são resultados da rotina legada, mas não estão ainda validados contra a interpolação PL real. A identidade de quatro pontos interiores obtida pelo ledger também depende da validade dos isoladores de raiz produzidos por essa rotina. A auditoria correta deve aguardar a comparação polinomial independente e, se necessário, produzir uma correção formal versionada antes de recalcular toda a correspondência.

## 8. Correção da fórmula de orientação e reavaliação do ledger

A comparação independente de 1.576 polinômios encontrou zero coincidências exatas com a expansão direta da interpolação PL: todos coincidiam apenas em (t=0), e nenhum em (t=1). A causa foi corrigida na função `polynomial_orientation` (commit `46e3ac44`): os vetores finais relativos agora são convertidos em incrementos subtraindo os vetores iniciais. A nota formal de correção está em `diario_de_pesquisa/correcao-formula-orientacao-interpolacao-PL-AH854-2027-01-02.md`.

Com a fórmula corrigida, a CI original AH.854 (run `53268655020`) falhou sem qualquer alteração das asserções: 394 pares de segmentos, 432 raízes, 1.039 verificações de células adjacentes, 24 incidências, zero segmentos degenerados e 22 mudanças de estado. Contagens nos extremos: AB 1→1, AC 0→1, BC 1→1. A falha na exigência de zero incidências e zero mudanças é preservada. Portanto, a correspondência anterior 12/16 era baseada em polinômios inadequados e fica **substituída como diagnóstico histórico**, não como conclusão geométrica.

O censo AH.886 está em reexecução com a fórmula corrigida. Sua homologação anterior fica sob auditoria de dependência e não pode ser usada como certificado definitivo até a nova execução e auditoria. A AH.854 continua NÃO HOMOLOGADA. Não se afirma que o resultado 24/22 seja a resposta final: é a saída da primeira CI após a correção, ainda sujeita à auditoria de eventos e de asserções.

## 9. Correspondência corrigida completa — 12 pontos geométricos e 22 transições

Com a fórmula corrigida, a saída do ledger run 13 identifica 11 pontos interiores. Cada ponto tem duas incidências segmentares e duas mudanças de estado opostas. A tabela registra o isolador racional da raiz global, o par de fios, os pares de segmentos zero-based e a identidade do vértice comum.

| Evento global | Isolador racional (t) | Fios | Segmentos adjacentes | Identidade geométrica | Coordenadas do ponto |
|---:|---|---|---|---|---|
| 26 | (1244137/11534051, 1333863/12365876) | B–C | B[3]×C[1], B[3]×C[2] | C[2] passa pelo segmento B[3] | (x=-42775t/2068-775/44); (y=35723t/1551+1439/33) |
| 32 | (1305639/10178650, 1721548/13421041) | A–C | A[2]×C[4], A[2]×C[5] | C[5] passa pelo segmento A[2] | (x=-18427t/1384-15093/692); (y=29179t/1384+2386/173) |
| 44 | (319531/1757674, 10433601/57393083) | A–C | A[1]×C[4], A[2]×C[4] | A[2] passa pelo segmento C[4] | (x=14067801t/512080-409013/13840); (y=81349/3460-2788473t/128020) |
| 54 | (2676187/11743536, 2492492/10937453) | A–C | A[0]×C[4], A[1]×C[4] | A[1] passa pelo segmento C[4] | (x=4328t/185-154/5); (y=128/5-23969t/1665) |
| 57 | (6170494/25622871, 6423119/26671892) | A–C | A[0]×C[3], A[0]×C[4] | C[4] passa pelo segmento A[0] | (x=-371869t/28520-14091/620); (y=5408977t/256680+2928/155) |
| 84 | (5918128/14811961, 5950313/14892514) | B–C | B[2]×C[2], B[3]×C[2] | B[3] passa pelo segmento C[2] | (x=333193t/14766-11200/321); (y=6496/107-185931t/4922) |
| 90 | (5239601/12373501, 6502660/15356259) | B–C | B[2]×C[2], B[2]×C[3] | C[3] passa pelo segmento B[2] | (x=-117943t/5888-4575/256); (y=3434209t/105984+15921/512) |
| 99 | (1624793/3547849, 19437054/42442165) | B–C | B[1]×C[3], B[2]×C[3] | B[2] passa pelo segmento C[3] | (x=3391t/132-1717/44); (y=8053/132-24953t/660) |
| 113 | (6002881/10902333, 6573477/11938640) | B–C | B[0]×C[3], B[1]×C[3] | B[1] passa pelo segmento C[3] | (x=14415t/506-1979/44); (y=8161/132-9217t/253) |
| 168 | (6677491/7805653, 12217018/14281083) | A–C | A[0]×C[2], A[0]×C[3] | C[3] passa pelo segmento A[0] | (x=-117943t/5888-4575/256); (y=3434209t/105984+15921/512) |
| 188 | (8621853/9443627, 16639769/18225754) | B–C | B[0]×C[3], B[0]×C[4] | C[4] passa pelo segmento B[0] | (x=-371869t/28520-14091/620); (y=5408977t/256680+2928/155) |

**Ponto de fronteira adicional:** em (t=0), A–C, pares A[2]×C[5] e A[3]×C[5] têm a mesma incidência no vértice A[3], com coordenadas ((-7205/346,1538/173)). São duas incidências de segmentos adjacentes, mas um único ponto geométrico de fronteira e nenhuma transição entre duas células interiores.

### Contabilidade reconciliada

- 11 pontos interiores distintos × 2 incidências = 22 incidências interiores.
- 11 pontos interiores × 2 mudanças opostas = 22 transições locais.
- 1 ponto de fronteira (t=0) × 2 incidências segmentares = 2 registros de fronteira.
- Total: **12 pontos geométricos distintos**, **24 registros de incidência segmentar** e **22 transições**.

Os 22 pares de transições são exatamente as duas incidências adjacentes listadas em cada uma das 11 linhas interiores. Não há uma transição adicional para o ponto de fronteira (t=0), pois ele é uma condição do estado inicial, não um evento interior do parâmetro.

### Leitura geométrica e limite topológico

Em cada evento interior, um vértice de uma das poligonais incide em um segmento da outra; os dois pares de segmentos adjacentes trocam os estados `true/false` e `false/true`. O censo corrigido verifica que o cruzamento geométrico por par de fios é preservado nas células abertas imediatamente adjacentes. Isso demonstra a transferência do cruzamento na **projeção PL** para esses eventos.

Não demonstra, por si só, que a altura over/under permaneça coerente no evento, nem que não exista colisão espacial tridimensional, nem que o filme se estenda a uma isotopia ambiente. A conclusão topológica permanece condicional a essas verificações.

## 10. Revalidação AH.886 — run 15 (02/01/2027)

A CI AH.886 run 15 (`53268918706`) passou no commit `469710622ef5bd318db080af9a23786c0a7283d4`. Resultado: 221 instantes algébricos globais, 443 células abertas verificadas, AB=AC=BC=1 em todas as células, 11 pontos de evento deduplicados (AC=5, BC=6), e preservação de um cruzamento nas células adjacentes de cada ponto. **AH.886 revalidada no escopo estrito de preservação da contagem de cruzamentos projetados.** Não certifica over/under nem isotopia ambiente.

A AH.854 permanece **NÃO HOMOLOGADA**: sua asserção original de zero contatos/zero transições continua falhando. O relatório completo dos 12 pontos e 22 transições foi atualizado com a fórmula corrigida. A conclusão topológica global do filme continua condicional.


**Nota de versão:** o nome do arquivo preserva a trilha histórica `12-contatos-16-transicoes`; o título e o conteúdo atuais usam a reconciliação corrigida após a correção da interpolação PL: 12 pontos geométricos distintos e 22 transições locais.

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
