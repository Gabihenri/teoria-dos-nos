# Etapa 583-CZ.3-AH.7 — protocolo de análise da associação palavra–holonomia

**Data:** 16/12/2026  
**Estado:** protocolo registrado; análise numérica bloqueada até a homologação do censo global AH.6.

## Pergunta

Uma vez obtida a tabela conjunta exata (N_{w,h}), investigar se as classes diédricas das palavras L/R de comprimento oito e as duas classes quadráticas de holonomia estão associadas no conjunto finito de C8 da matriz rotulada considerada.

O universo de palavras tem 30 classes D8; (h=0) designa a classe quadrática ({1,4}) e (h=1) a classe não quadrática ({2,3}). Zeros estruturais devem ser preservados.

## Pré-condições de entrada

Usar exclusivamente o artefato AH.6 homologado e sua matriz (30\times2) normalizada em ciclos. Antes de qualquer estatística:
1. confirmar o SHA-256 do JSON contra o registro CI;
2. confirmar que as 60 células normalizadas são inteiros não negativos;
3. reconciliar soma total, 30 marginais D8 e duas marginais de holonomia com AG;
4. verificar que as células brutas correspondentes são divisíveis por quatro;
5. confirmar os oráculos diretos e os contadores do censo.

Se AH.6 falhar ou não produzir artefato íntegro, AH.7 permanece apenas protocolo.

## Estatísticas descritivas

Defina (N=\sum_{w,h}N_{w,h}), (N_w=\sum_hN_{w,h}) e (N_h=\sum_wN_{w,h}).

- Distribuições marginais (p(w)=N_w/N), (p(h)=N_h/N).
- Condicionais (p(h\mid w)=N_{w,h}/N_w) para (N_w>0), e (p(w\mid h)=N_{w,h}/N_h) para (N_h>0).
- Entropias de Shannon em bits: (H(W)=-\sum_wp(w)\log_2p(w)), (H(H)=-\sum_hp(h)\log_2p(h)), (H(W,H)=-\sum_{w,h}p(w,h)\log_2p(w,h)).
- Informação mútua (I(W;H)=\sum_{w,h:p(w,h)>0}p(w,h)\log_2[p(w,h)/(p(w)p(h))]).
- Informação mútua normalizada, reportando explicitamente a convenção (I/\min(H(W),H(H))), somente se o denominador for positivo.
- Para a variável binária H, diferenças de proporções condicionais e razões de prevalência por classe de palavra, com denominadores e intervalos puramente descritivos quando apropriado.

Não adicionar pseudocontagens às células para o cálculo principal. Qualquer suavização será análise de sensibilidade separada.

## Concentração e influência de componentes

A tabela agregada não deve ser confundida com observações independentes. Calcular, se o artefato fornecer os dados por componente:
- contribuição de cada componente para cada célula e para o saldo de caráter;
- participação dos maiores componentes no total e por classe de holonomia;
- recalcular (I(W;H)), marginais e saldo após retirar sucessivamente os maiores componentes (leave-one-component-out e leave-top-k-out);
- comparar a associação agregada com a distribuição entre componentes, identificando se o sinal é disseminado ou dominado por poucos componentes.

Não usar testes de significância IID nem interpretar milhões de ciclos como milhões de observações independentes. A unidade estrutural de dependência é o componente/parte da matriz.

## Robustez e interpretação

1. Verificar invariância dos cálculos à permutação da ordem das 30 classes, com correspondência explícita de rótulos.
2. Recalcular a análise para as duas codificações equivalentes de classe quadrática, confirmando que apenas a troca de nomes altera sinais convencionais, não (I(W;H)).
3. Separar associação conjunta de dominância marginal: (I(W;H)>0) é evidência de dependência estatística no censo rotulado, não explicação causal.
4. A palavra L/R depende da apresentação e da rotulação da matriz. Nenhuma estatística desta etapa, isoladamente, demonstra invariância topológica, propriedade intrínseca do enlace ou dado de Khovanov.
5. Publicar tabela completa, código reprodutível, hashes, verificações e limitações; não reduzir a conclusão a um único escalar.

## Critério de conclusão

AH.7 só poderá ser executada depois de AH.6 homologada. A conclusão deve distinguir: (a) independência empírica exata no censo, (b) associação fraca/moderada/forte segundo medidas explicitadas, (c) associação concentrada em poucos componentes, ou (d) resultado inconclusivo por dependência/heterogeneidade. Não antecipar qual cenário ocorrerá.

**Autoria:** Leandro Sabino dos Santos.

