# Etapa 583-CZ.3-AH.7.36 — proveniência da interação extrema de sexta ordem

**Data:** 16/12/2026  
**Estado:** HOMOLOGADA — 64 estados por testemunha recomputados a partir das marginais inteiras, soma e acumulação em 80 dígitos decimais, cinco testes sintéticos aprovados e artefato conferido por SHA-256.

## Pergunta

A interação máxima da AH.7.35, associada à exclusão P04–P05–P11–P18–P20–P24 e à célula P13/`11111111`, é produzida por um único estado extremo ou pelo cancelamento entre os 64 estados da diferença finita? O mecanismo se repete nas duas holonomias? As testemunhas dos sextuplos seguintes são semelhantes?

## Método auditado

Para o sextuplo Q e a célula (c,w), foram recomputados os 64 valores:
\[
f(E)=\log_2 R(E),\qquad E\subseteq Q,
\]
a partir das marginais recalculadas para cada subconjunto. A soma:
\[
I_6(Q;c,w)=\sum_{E\subseteq Q}(-1)^{6-|E|}f(E)
\]
foi acumulada integralmente em precisão arbitrária de 80 dígitos decimais. Nenhum valor f(E) arredondado do artefato AH.7.35 foi reutilizado. As seis faces de ordem cinco também foram calculadas para a mesma célula como diagnóstico de sensibilidade, sem confundi-las com I6.

A auditoria abrangeu o sextuplo dominante nas duas holonomias, os cinco maiores resíduos seguintes de cada holonomia e o sextuplo que maximiza cruzamentos. O artefato contém a enumeração explícita dos 64 termos para cada testemunha selecionada. Não se extrapola para o universo completo de sextuplos além do censo já homologado na AH.7.35.

## Resultado principal: cancelamento intenso entre ordens

O sextuplo dominante e a testemunha P13/`11111111` foram reproduzidos nas duas holonomias. A decomposição por cardinalidade k=|E| é:

| Ordem k | {1,4}: contribuição assinada (bits) | {2,3}: contribuição assinada (bits) |
|---:|---:|---:|
| 0 | -0,999293351348 | -0,985089051313 |
| 1 | +5,904772579354 | +5,816933869393 |
| 2 | -14,434075215228 | -14,205160787970 |
| 3 | +18,560898140621 | +18,236525880894 |
| 4 | -13,002747575816 | -12,734444352896 |
| 5 | +4,359590144442 | +4,230468594037 |
| 6 | -0,097716117124 | -0,061820931084 |
| **Soma I6** | **+0,291428604899** | **+0,297413221061** |

A soma positiva dos termos individuais é 28,825260864417 bits em {1,4} e 28,283928344324 bits em {2,3}. A soma negativa é -28,533832259517 e -27,986515123263 bits, respectivamente. A soma dos valores absolutos chega a 57,359093123934 e 56,270443467588 bits.

A razão entre o resíduo líquido e a soma absoluta é 0,00508077 em {1,4} e 0,00528543 em {2,3}. Portanto, cerca de 99,49% e 99,47% da magnitude absoluta se cancela. O I6 positivo não é causado pelo estado de exclusão total: o termo de ordem seis é negativo e relativamente pequeno (-0,097716 e -0,061821 bit). O resultado líquido emerge do balanço alternado entre todas as cardinalidades, com contribuições positivas fortes nas ordens 1, 3 e 5 e negativas fortes nas ordens 2 e 4.

Esse padrão é muito semelhante nas duas holonomias: mesma sequência de sinais em todas as sete cardinalidades, magnitudes próximas e cancelamento líquido de aproximadamente meio por cento da soma absoluta. Esta é a principal relação estrutural revelada pela decomposição.

## Sensibilidade nas seis faces de quinta ordem

Para a mesma testemunha P13/`11111111`, retirar individualmente cada membro de Q gera seis diferenças finitas de quinta ordem:

| Classe retirada | Face de cinco exclusões — {1,4} | Face de cinco exclusões — {2,3} |
|---|---:|---:|
| P04 | +0,041832929236 | +0,043016987170 |
| P05 | +0,015118897552 | +0,015325407378 |
| P11 | +0,014836444638 | +0,014956246129 |
| P18 | +0,015406225857 | +0,015705017969 |
| P20 | +0,042028406768 | +0,043137319507 |
| P24 | +0,042185753509 | +0,043209603713 |

As seis faces são positivas nas duas holonomias. As faces obtidas retirando P04, P20 ou P24 apresentam valores em torno de 0,042–0,043 bit; as faces retirando P05, P11 ou P18 ficam em torno de 0,015–0,016 bit. A assimetria entre os dois grupos é recorrente nas duas holonomias. Cada face ainda retém uma contribuição de quinta ordem positiva, embora com intensidades diferentes.

## Comparação com outros sextuplos extremos

- {1,4}: depois do máximo, P04–P05–P13–P18–P20–P24 (0,205293 bit, testemunha P25/`00110011`); P04–P11–P13–P18–P20–P24 (0,205044 bit, P05/`00110011`); P04–P05–P11–P13–P20–P24 (0,204788 bit, P25/`00110011`).
- {2,3}: o maior concorrente é P01–P10–P13–P17–P20–P24 (0,114836 bit, P09/`00001001`); depois P04–P05–P13–P18–P20–P24 (0,088073 bit, P11/`00101101`); P04–P11–P13–P18–P20–P24 (0,087765 bit, P05/`00101101`); P04–P05–P11–P13–P20–P24 (0,087447 bit, P18/`00101101`).

Três sextuplos vizinhos ao dominante — com substituição de P05, P11 ou P18 por P13 — aparecem entre os principais resíduos em ambas as holonomias, mas com testemunhas e magnitudes diferentes. Em {1,4}, suas testemunhas usam `00110011`; em {2,3}, `00101101`. A concentração em torno do conjunto dominante é parcialmente comum, mas não idêntica.

O sextuplo que maximiza os cruzamentos, P05–P11–P13–P17–P18–P25, tem resíduos muito pequenos nas testemunhas selecionadas: aproximadamente -0,000488918 bit em {1,4} e -0,000452740 bit em {2,3}. A distinção entre máximo algébrico e máximo de cruzamentos é ainda mais clara após a decomposição da proveniência.

## Conclusão científica

**Conclusão AH.7.36:** a interação extrema de sexta ordem é um resíduo líquido de cancelamento muito intenso entre os 64 valores da função marginal. A decomposição por cardinalidade tem a mesma sequência de sinais nas duas holonomias e perfis de magnitude próximos; o resultado líquido corresponde a cerca de 0,5% da soma absoluta dos termos. O termo de exclusão total, isoladamente, é negativo e não explica o sinal positivo de I6.

As seis faces de quinta ordem da testemunha principal permanecem positivas, com maior contribuição nas faces que retiram P04, P20 ou P24. Os principais sextuplos concorrentes exibem vizinhança combinatória comum, mas mudam de testemunha e de intensidade entre holonomias. O conjunto que maximiza cruzamentos continua sem maximizar a interação algébrica.

A decomposição é uma identidade da função finita recalculada sobre a partição rotulada. Não prova causalidade, invariância topológica, universalidade ou relevância estatística. A alta precisão reduz incerteza de arredondamento, mas não transforma a estatística descritiva em invariante topológico.

## Implementação, CI e integridade

- Script: `scripts/analyze_stage583cz3ah7_36_extreme_sixth_order_provenance.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_36_extreme_sixth_order_provenance.py` — cinco controles sintéticos aprovados, incluindo teste de acumulação efetiva em 80 dígitos.
- Workflow: `.github/workflows/verify-stage583cz3ah7-36.yml`.
- CI final: [49929581234 — sucesso](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49929581234).
- Commit da execução final: `fbea0b2c9d21c9a0cf1f5ebfb1d990d47728449e`.
- Artefato: 17060077940, `borromean-stage583cz3ah7-36-extreme-sixth-order-provenance`.
- SHA-256 ZIP: `6447b7423fc518d8846b37c07e2a5a0b41b56ad9a8592b9183a8e1a246dff44d`.
- SHA-256 JSON: `feb04a9748ea34769390e41bf0613d15870f96b09c799b831e02ea41f440f04e`.
- O SHA-256 do JSON confere com o arquivo `.sha256` interno do artefato baixado.
- O arquivo foi baixado e reaberto após a conclusão da CI; as 64 parcelas, os somatórios por cardinalidade e as seis faces foram conferidos.
