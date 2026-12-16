# Etapa 583-CZ.3-AH.7.40 — decomposição fatorial da vizinhança de troca

**Data:** 16/12/2026  
**Estado:** HOMOLOGADA — grade completa 6×15 em cada holonomia, duas respostas decompostas em 80 dígitos, identidades de soma de quadrados reconciliadas, quatro testes sintéticos aprovados e artefato conferido.

## Pergunta e método

A AH.7.37 fornece uma matriz balanceada de seis classes retiradas × quinze classes inseridas. Esta etapa testa se a influência de uma classe inserida depende de qual classe do sextuplo central foi removida.

Para cada holonomia e para as duas respostas (I6 assinado e |I6|), a matriz foi decomposta em:
\[
y_{ra}=\bar y+(\bar y_{r\cdot}-\bar y)+(\bar y_{\cdot a}-\bar y)+\varepsilon_{ra}.
\]
As parcelas são, respectivamente, média geral, efeito marginal da classe retirada, efeito marginal da classe inserida e interação residual do par de troca. As somas de quadrados foram acumuladas em precisão arbitrária de 80 dígitos e a identidade total = retirada + inserção + interação foi verificada.

## Resultado central: efeito de inserção domina, mas há interação de par substancial

Para a resposta |I6|, as frações da soma de quadrados são:

| Componente | {1,4} | {2,3} |
|---|---:|---:|
| Classe retirada | 3,09% | 3,19% |
| Classe inserida | 76,42% | 76,08% |
| Interação retirada × inserida | **20,49%** | **20,73%** |

Para I6 assinado, o efeito de inserção explica 79,10% em {1,4} e 78,90% em {2,3}; a interação retirada × inserida explica 20,59% e 20,77%; o efeito marginal da retirada fica em 0,32% nas duas. Assim, a hierarquia geral depende principalmente da classe inserida, mas cerca de um quinto da variação entre trocas é específica do par.

Isso confirma que médias por classe inserida, embora úteis, escondem uma interação relevante com a classe retirada. A decomposição é descritiva de uma grade completa, não uma ANOVA inferencial.

## Padrão específico de P25

P25 tem o maior efeito marginal de inserção nas duas holonomias. Contudo, seu efeito absoluto varia bastante conforme a classe retirada:

| Classe retirada | {1,4}: |I6| | {2,3}: |I6| |
|---|---:|---:|
| P04 | 0,027914789 | 0,028567719 |
| P05 | 0,008413308 | 0,008511805 |
| P11 | 0,008225599 | 0,008267838 |
| P18 | 0,008605371 | 0,008764061 |
| P20 | 0,027814755 | 0,028364172 |
| P24 | 0,027698957 | 0,028143211 |

O máximo é aproximadamente 3,39 vezes o mínimo em {1,4} e 3,46 vezes em {2,3}. As maiores interações positivas de |I6| são P04→P25, P20→P25 e P24→P25. As maiores interações negativas são P11→P25, P05→P25 e P18→P25.

O padrão é estável entre holonomias: inserir P25 é especialmente influente quando a remoção recai em P04, P20 ou P24; seu efeito cai quando a remoção recai em P05, P11 ou P18. Portanto, a influência de P25 não é um efeito aditivo constante.

## Padrão de P17 e efeitos de retirada

P17 também tem efeito marginal positivo, mas menor que P25. Seu |I6| varia por fator aproximado de 2,46 em {1,4} e 2,45 em {2,3}. Na resposta absoluta, as interações mais fortes de P17 seguem o mesmo agrupamento geral: combinações com retirada de P04/P20 são positivas e combinações com P05/P11 tendem a ser negativas. Na resposta assinada, alguns sinais se invertem, reforçando a necessidade de manter I6 e |I6| separados.

Os efeitos marginais de retirada em |I6| são positivos para P04, P20 e P24 e negativos para P05, P11 e P18 nas duas holonomias. A contribuição marginal da retirada é pequena em termos de soma de quadrados, mas o sinal da interação por par mostra que ela modula fortemente a influência de P25/P17.

## Conclusão científica

**Conclusão AH.7.40:** a paisagem local de |I6| é dominada pelo efeito marginal da classe inserida (cerca de 76%), mas contém uma componente de interação retirada × inserida de aproximadamente 20,5% em ambas as holonomias. A influência de P25 depende claramente de qual classe do sextuplo central é removida: é alta com P04/P20/P24 e menor com P05/P11/P18. P17 apresenta modulação semelhante, embora de menor amplitude.

A regularidade entre holonomias é notável, mas permanece um resultado da matriz rotulada 6×15. Não é ANOVA inferencial, não prova causalidade, não estabelece invariância por isotopia e não autoriza generalização para outras vizinhanças ou para a sétima ordem.

## Implementação, CI e integridade

- Script: `scripts/analyze_stage583cz3ah7_40_two_way_swap_decomposition.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_40_two_way_swap_decomposition.py` — quatro controles sintéticos aprovados.
- Workflow: `.github/workflows/verify-stage583cz3ah7-40.yml`.
- CI: [49931942632 — sucesso](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49931942632).
- Commit da execução final: `fd98a45683aadb8a24921b30ef20ab5dbbfafd94`.
- Artefato: 17061755003, `borromean-stage583cz3ah7-40-two-way-swap-decomposition`.
- SHA-256 ZIP: `f99b99296cbfdd965f43b2cf0830ce54827ff980ef49ba7ad1497137b02f8eb5`.
- SHA-256 JSON: `24393f3794d5a2d981004b296bbb2b62f7c7ed6b4fc5ecdc42df01daa046d726`.
- O SHA-256 do JSON confere com o arquivo `.sha256` interno do artefato baixado; o arquivo foi reaberto e conferido.


## Resultados e auditoria concluída

A decomposição foi executada sobre a grade completa de 90 trocas em cada holonomia. Para |I6|, as parcelas da soma de quadrados foram:

| Parcela | {1,4} | {2,3} |
|---|---:|---:|
| Classe retirada | 3,092% | 3,194% |
| Classe inserida | 76,419% | 76,079% |
| Interação do par | 20,489% | 20,727% |

Para I6 assinado, as parcelas foram 0,319%/0,323% (retirada), 79,095%/78,905% (inserção) e 20,586%/20,773% (interação), para {1,4}/{2,3}. As discrepâncias das identidades de soma de quadrados ficaram abaixo de 10^-83.

P25 varia de 0,00822560 a 0,02791479 bit em {1,4} e de 0,00826784 a 0,02856772 bit em {2,3}; as razões máximo/mínimo são 3,394 e 3,455. P17 varia de 0,00506920 a 0,01246168 e de 0,00490572 a 0,01202676 bit; razões 2,458 e 2,452. Em ambos os casos, retirar P04/P20/P24 gera efeitos maiores que retirar P05/P11/P18.

O campo de auditoria registra 54 células abaixo de 10^-70 bit em cada holonomia. Essas células são tratadas como numericamente nulas; a contagem não representa uma amostra estatística independente.

## Conclusão

A paisagem de troca é dominada pelo efeito médio da classe inserida, mas cerca de um quinto da variação de |I6| corresponde à interação específica do par. P25 e P17 apresentam uma modulação consistente entre holonomias conforme a classe retirada. O resultado explica por que as médias marginais não bastam e sugere, como próxima investigação, testar a estabilidade do agrupamento {P04,P20,P24}/{P05,P11,P18} em outras testemunhas, sem aumentar ainda a ordem algébrica.

A decomposição é descritiva e finita; não é ANOVA inferencial, não produz p-valores e não estabelece causalidade, invariância por isotopia ou universalidade.

## Implementação, CI e integridade

- Script: `scripts/analyze_stage583cz3ah7_40_two_way_swap_decomposition.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_40_two_way_swap_decomposition.py` — quatro controles sintéticos aprovados.
- Workflow: `.github/workflows/verify-stage583cz3ah7-40.yml`.
- CI: [49931942632 — sucesso](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49931942632).
- Commit da implementação: `fd98a45683aadb8a24921b30ef20ab5dbbfafd94`.
- Artefato: 17061755003, `borromean-stage583cz3ah7-40-two-way-swap-decomposition`.
- SHA-256 ZIP: `f99b99296cbfdd965f43b2cf0830ce54827ff980ef49ba7ad1497137b02f8eb5`.
- SHA-256 JSON: `24393f3794d5a2d981004b296bbb2b62f7c7ed6b4fc5ecdc42df01daa046d726`.
- JSON baixado, reaberto e validado; SHA-256 confere com o arquivo interno `.sha256`.
