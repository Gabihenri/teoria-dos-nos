# Etapa 583-CZ.3-AH.7.45 — concentração combinatória dos sextuplos significativos

**Data:** 16/12/2026  
**Estado:** HOMOLOGADA — listas significativas reconciliadas com AH.7.35, partição ativa verificada, cinco testes sintéticos aprovados, CI verde e artefato conferido por SHA-256.

## Pergunta e proveniência

A AH.7.44 reduziu o suporte potencial não nulo em {2,3} a 1.716 sextuplos das treze classes ativas. A AH.7.35 registrou 48 e 45 sextuplos acima de 0,01 bit, e oito e dois acima de 0,1 bit, em {1,4} e {2,3}. Esta etapa mede a concentração das classes e pares que aparecem nesses conjuntos e sua concordância entre holonomias.

O artefato original AH.7.35 (137,7 MB) foi baixado e seu SHA-256 conferido localmente: `769d2f33bc4356293e5637c1029c2d4f3aed1cad711dc6646de03f97d486fadc`. Como o artefato de Actions expirou e não estava mais disponível para download dentro de uma nova execução CI, foi preservado no repositório um extrato compacto com as listas exatas dos 48/45 e 8/2 sextuplos significativos. O extrato contém a referência ao SHA-256 original e foi validado por hash próprio. A CI verifica esse extrato; não afirma baixar novamente o arquivo original expirado.

## Universo combinatório

As treze classes ativas são P01, P04, P05, P09, P10, P11, P13, P17, P18, P20, P23, P24 e P25. Com elas:
[
\binom{13}{6}=1.716.
]
As outras nove classes têm massa zero em {2,3}, e portanto 72.897 dos 74.613 sextuplos são estruturalmente nulos nessa holonomia. Todos os sextuplos acima de 0,01 e 0,1 bit nas duas holonomias pertencem ao universo ativo de 1.716; não houve exceção.

## Concordância entre holonomias

| Limiar | {1,4} | {2,3} | Interseção | Só {1,4} | Só {2,3} | Jaccard |
|---|---:|---:|---:|---:|---:|---:|
| 0,01 bit | 48 | 45 | 41 | 7 | 4 | 0,7885 |
| 0,1 bit | 8 | 2 | 2 | 6 | 0 | 0,2500 |

No limiar de 0,01 bit, há um núcleo comum forte: 41 sextuplos são significativos nas duas holonomias. A diferença entre holonomias concentra-se em onze combinações limítrofes, sete exclusivas de {1,4} e quatro exclusivas de {2,3}.

No limiar de 0,1 bit, os dois sextuplos de {2,3} também aparecem em {1,4}; {1,4} possui seis sextuplos adicionais acima do limiar. Assim, a holonomia {2,3} tem um conjunto de grandes resíduos estritamente contido no conjunto de {1,4}, nesse limiar.

O sextuplo dominante Q*=P04–P05–P11–P18–P20–P24 está presente nos conjuntos acima de ambos os limiares e nas duas holonomias.

## Frequência de classes

| Classe | {1,4}, >0,01 | {2,3}, >0,01 | {1,4}, >0,1 | {2,3}, >0,1 |
|---|---:|---:|---:|---:|
| P13 | 41 | 35 | 7 | 1 |
| P24 | 37 | 37 | 8 | 2 |
| P20 | 33 | 32 | 8 | 2 |
| P04 | 29 | 30 | 7 | 1 |
| P17 | 23 | 24 | 1 | 1 |
| P11 | 21 | 17 | 4 | 1 |
| P05 | 20 | 16 | 4 | 1 |
| P18 | 19 | 14 | 4 | 1 |
| P01 | 18 | 20 | 1 | 1 |
| P25 | 15 | 10 | 3 | 0 |
| P10 | 14 | 16 | 1 | 1 |
| P09 | 12 | 13 | 0 | 0 |
| P23 | 6 | 6 | 0 | 0 |

P13, P24 e P20 são as classes mais recorrentes no conjunto de sextuplos acima de 0,01 bit. No limiar de 0,1 bit, P20 e P24 aparecem em todos os sextuplos significativos das duas holonomias. P13 e P04 aparecem em sete dos oito sextuplos de {1,4}, mas em apenas um dos dois de {2,3}.

A recorrência não significa que uma classe, isoladamente, cause o resíduo: os sextuplos são combinações de seis classes e as contagens medem apenas participação.

## Frequência de pares

No limiar de 0,01 bit, o par P13–P24 é o mais frequente em ambas as holonomias: 32/48 em {1,4} e 29/45 em {2,3}. P13–P20 aparece 28 e 24 vezes; P20–P24, 24 e 25 vezes. Os pares que envolvem P04 também são recorrentes.

No limiar de 0,1 bit, P20–P24 está presente nos oito sextuplos de {1,4} e nos dois de {2,3}. Isso destaca a coocorrência do par P20/P24 como núcleo combinatório dos maiores resíduos, embora não determine um mecanismo geométrico ou topológico.

## Conclusão científica

**Conclusão AH.7.45:** os sextuplos significativos de sexta ordem concentram-se no universo ativo de 1.716 combinações. No limiar de 0,01 bit, 41 de 52 combinações distintas são comuns às duas holonomias (Jaccard 0,7885). No limiar de 0,1 bit, os dois sextuplos de {2,3} estão contidos nos oito de {1,4}. P13, P24 e P20 são as classes mais recorrentes no limiar inferior; P20–P24 aparece em todos os sextuplos do limiar superior.

O padrão sustenta uma estrutura combinatória compartilhada entre holonomias, com maior extensão de grandes resíduos em {1,4}. Não demonstra causalidade, significância estatística, invariância por isotopia ou universalidade. Frequências de classes e pares são contagens de participação em conjuntos selecionados por limiares.

## Implementação, CI e integridade

- Extrato: `dados/ah735-significant-sextuple-manifest.json`.
- SHA-256 do extrato: `c7e250ecbd08cb3ae2ee4b57ed90ebec10f652cec256b5e36942105724c1f595`.
- Fonte original AH.7.35 SHA-256: `769d2f33bc4356293e5637c1029c2d4f3aed1cad711dc6646de03f97d486fadc`.
- Script: `scripts/analyze_stage583cz3ah7_45_significant_sextuple_concentration.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_45_significant_sextuple_concentration.py` — cinco controles sintéticos aprovados.
- Workflow: `.github/workflows/verify-stage583cz3ah7-45.yml`.
- CI: [49936341319 — sucesso](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49936341319).
- Commit da execução: `696fc00d59447116fb15b99cc7d69591705f0612`.
- Artefato: 17061084336, `borromean-stage583cz3ah7-45-significant-sextuple-concentration`.
- SHA-256 ZIP: `265b778605626e4ccb4a7add87ff3f890460ca74f06f1b8c4651441f7b190223`.
- SHA-256 JSON: `265b778605626e4ccb4a7add87ff3f890460ca74f06f1b8c4651441f7b190223`.
- O JSON foi baixado, reaberto e seu hash confere com o arquivo interno `.sha256`.
