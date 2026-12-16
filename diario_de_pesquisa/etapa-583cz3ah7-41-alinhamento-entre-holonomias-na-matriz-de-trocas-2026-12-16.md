# Etapa 583-CZ.3-AH.7.41 — alinhamento entre holonomias na matriz de trocas

**Data:** 16/12/2026  
**Estado:** HOMOLOGADA — reconstrução das 180 células, alinhamento dos 90 resíduos de interação, reconciliação com AH.7.37, quatro testes sintéticos aprovados e artefato conferido.

## Pergunta e método

A AH.7.40 encontrou decomposições fatoriais semelhantes nas holonomias {1,4} e {2,3}. Esta etapa reconstruiu os 90 valores I6 assinados e absolutos de cada holonomia a partir das médias marginais e resíduos da decomposição 6×15, reconciliando cada célula com AH.7.37 dentro de 10^-70. Foram comparados suporte não nulo, sinais, correlações e ajuste proporcional sem intercepto, em 80 dígitos decimais.

## Resultado principal: os resíduos de interação são quase alinhados, mas o suporte de I6 difere

| Indicador | I6 / |I6| | Resíduo de interação fatorial |
|---|---:|---:|
| Células não nulas em {1,4} | 90/90 | 90/90 |
| Células não nulas em {2,3} | 36/90 | 90/90 |
| Células não nulas nas duas | 36/90 | 90/90 |
| Células não nulas apenas em {1,4} | **54/90** | 0/90 |
| Concordância de sinais nas células comparáveis | 36/36 | 90/90 |
| Pearson entre holonomias | 0,999536 (I6) | 0,999565 |
| Spearman entre holonomias | 1,000000 (I6) | 0,994275 |

Os 54 casos em que I6 é numericamente nulo em {2,3}, mas não em {1,4}, formam um bloco retangular exato: todas as seis classes retiradas combinadas com as mesmas nove classes inseridas:

**P03, P06, P08, P12, P15, P19, P21, P22 e P26.**

As seis classes inseridas restantes — P01, P09, P10, P17, P23 e P25 — produzem I6 não nulo nas duas holonomias. Portanto, o suporte comum de I6 corresponde a um bloco 6×6, enquanto o bloco 6×9 adicional existe somente em {1,4}.

A distinção é importante: embora I6 se anule em {2,3} nesse bloco, os resíduos de interação da decomposição fatorial continuam não nulos em todas as 90 células e apresentam sinais concordantes nas duas holonomias. Assim, o cancelamento que produz I6≈0 em {2,3} ocorre na soma entre média geral, efeitos marginais e interação; não significa ausência de interação residual de par.

## Perfil das nove classes do bloco nulo em {2,3}

| Classe | Multiplicidade | C8 por componente |
|---|---:|---:|
| P03 | 3.010 | 2 |
| P06 | 1.505 | 4 |
| P08 | 2.485 | 12 |
| P12 | 1.505 | 1 |
| P15 | 2.870 | 6 |
| P19 | 2.870 | 3 |
| P21 | 2.485 | 8 |
| P22 | 1.365 | 9 |
| P26 | 2.485 | 4 |

As nove classes pertencem aos estratos de multiplicidade elevada e C8 por componente muito pequeno identificados na AH.7.39. Em contraste, as seis classes com suporte não nulo em ambas as holonomias são P01, P09, P10, P17, P23 e P25, todas de multiplicidade 35 ou 45 e C8 por componente muito maior.

A coincidência entre o bloco de suporte e os estratos de multiplicidade/massa é forte, mas permanece descritiva. Ela não prova que multiplicidade ou massa causem o cancelamento.

## Relação de escala nas 36 células não nulas comuns

No suporte comum de 36 células, o ajuste proporcional sem intercepto de {1,4} para {2,3} produz:

- Fator de escala: 1,0110410301.
- Erro relativo residual: 3,0763%.
- Razões célula a célula: de 0,9507 a 1,2820.
- Concordância de sinais: 36/36.

A relação é próxima de proporcionalidade, mas não exata. Para os 90 resíduos de interação assinados, o fator de escala é 1,0158962288 e o erro relativo residual 2,9492%; para os módulos, 1,0144671364 e 3,0947%. A matriz de interação tem, portanto, alinhamento ainda mais abrangente que o campo I6 final.

Os efeitos marginais de retirada são quase perfeitamente correlacionados entre holonomias (Pearson 0,99995 para |I6| e 0,99999 para I6 assinado). Os efeitos marginais de inserção também têm Pearson próximo de 1, embora a correlação de postos seja menor (0,761 para |I6| e 0,815 para I6 assinado), indicando alguma reordenação entre classes.

## Conclusão científica

**Conclusão AH.7.41:** as duas holonomias compartilham uma estrutura de interação de par extremamente alinhada: os 90 resíduos de interação são não nulos e têm sinais concordantes, com Pearson acima de 0,9995. Entretanto, o campo I6 final apresenta suporte distinto: 90 células não nulas em {1,4}, mas somente 36 em {2,3}. As 54 células adicionais formam exatamente o bloco 6×9 das classes P03, P06, P08, P12, P15, P19, P21, P22 e P26.

Isso indica que a diferença entre holonomias não está na ausência dos resíduos de interação fatorial, mas no cancelamento final entre termos da decomposição. O padrão se associa aos estratos de alta multiplicidade e baixa massa por componente, sem que se possa afirmar causalidade.

Os resultados descrevem exclusivamente a vizinhança rotulada 6×15. Não demonstram equivalência topológica, invariância por isotopia, causalidade, independência ou universalidade.

## Implementação, CI e integridade

- Script: `scripts/analyze_stage583cz3ah7_41_cross_holonomy_alignment.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_41_cross_holonomy_alignment.py` — quatro controles sintéticos aprovados.
- Workflow: `.github/workflows/verify-stage583cz3ah7-41.yml`.
- CI final: [49932592248 — sucesso](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49932592248).
- Commit da execução final: `5509ea367efad713fde23ad93b3dc19d0bdd0395`.
- Artefato: 17061765777, `borromean-stage583cz3ah7-41-cross-holonomy-alignment`.
- SHA-256 ZIP: `6e7f9ebbdbfc75124ffa0f94c34be9590cb98b50d339ce109c512cf53ea84fdd`.
- SHA-256 JSON: `63b7c369d4882b4c5f81ba42dbde26e6c539411da4750185c6fd2c4b466e58e5`.
- O SHA-256 do JSON confere com o arquivo `.sha256` interno do artefato baixado; o arquivo foi reaberto e conferido.
