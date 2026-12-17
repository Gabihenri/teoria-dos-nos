# Etapa 583-CZ.3-AH.7.334 — levantamento da dicotomia para a família completa AH.7.322

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos` — branch `main`  
**Base:** classificações AH.7.332 e AH.7.333; certificado integral AH.7.322.

## 1. Pergunta

O modelo reduzido de três elementos por três geradores admite sete rótulos quando há sete escolhas essenciais. A questão é se esse regime pode ser levantado para a família concreta de dez geradores da testemunha AH.7.322, sem perder as condições exatas das fibras e da fatia externa.

## 2. Critérios do levantamento

O enumerador percorre todas as escolhas de quatro geradores internos (I), todos os geradores de tamanho três que podem atuar como toggle (i\in I), e todos os subconjuntos externos (J\subseteq I^c). Um candidato só é aceito se:

1. (I\setminus\{i\}) e (I) tiverem a mesma união inferior;
2. a fibra completa dessa união for exatamente esses dois subconjuntos;
3. o resíduo (Z\setminus\bigcup J) coincidir exatamente com (B_i), preservando os três elementos residuais;
4. (J) for a única fatia externa que, junto com (I), produz a união superior (Z).

Para cada candidato, são calculados os oito rótulos
\[
R(K)=Z\setminus\bigcup_{r\in K\cup J}B_r,
\qquad K\subseteq I\setminus\{i\}.
\]
As escolhas com rótulo não vazio são as essenciais no cubo reduzido.

## 3. Resultado exato

A enumeração encontra exatamente um candidato admissível na família AH.7.322:

- interno (I=900);
- toggle de índice zero-based (i=2), isto é, (B_3=\{8,9,10\});
- fatia externa (J=40);
- união inferior (Y=942);
- união superior (Z=1022);
- fibra inferior exata ((896,900));
- única fatia externa ((40)).

Os oito rótulos têm dois vazios e seis não vazios. Entre os seis não vazios, há cinco rótulos distintos.

Portanto, **a configuração de sete escolhas essenciais não ocorre no levantamento que preserva as fibras e a fatia externa da família AH.7.322**.

## 4. Interpretação

AH.7.333 mostrou que sete escolhas essenciais no modelo reduzido forçam sete incidências unitárias e sete rótulos distintos. AH.7.334 mostra que a família concreta AH.7.322 não realiza esse regime sob os critérios completos acima; seu único levantamento admissível tem seis escolhas essenciais e cinco rótulos distintos.

Isto fecha a lacuna apenas para a testemunha específica de dez geradores. Não demonstra que outras famílias admissíveis de dez geradores não possam realizar o caso de sete essenciais.

## 5. Verificação

O verificador percorre:
- as 210 escolhas de quatro índices internos;
- todos os toggles de tamanho três contidos em cada escolha;
- todos os subconjuntos dos seis índices externos;
- as fibras completas, calculadas sobre os 1024 subconjuntos;
- a unicidade da fatia externa e os oito rótulos.

Três testes confirmam a unicidade do candidato, a contagem de essenciais e os dados das fibras.

**Estado:** resultado computacional exato para a família AH.7.322; homologação CI pendente.

## 6. CI e homologação

A execução GitHub Actions [50036179725](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50036179725) concluiu com sucesso. O enumerador da família completa e os três testes automatizados passaram.

**AH.7.334 homologada pela CI**, restrita à família concreta de dez geradores AH.7.322 e aos critérios de levantamento explicitados nesta etapa.
