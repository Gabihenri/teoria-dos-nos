# Etapa 583-CZ.3-AH.7.48 — estrutura de interseção e suporte dos blockers

**Data:** 16/12/2026  
**Estado:** ANÁLISE EXATA PRELIMINAR; HOMOLOGAÇÃO PENDENTE DE CI E CONFERÊNCIA DO ARTEFATO.

## Objetivo

A AH.7.47 verificou a dualidade involutiva dos blockers. Esta etapa descreve a geometria combinatória interna das famílias: frequência de cada classe nos blockers, equivalência de suportes, coocorrências, distribuição das interseções par a par e relações de inclusão.

## Método

- Mesmo manifesto AH.7.35 e universo fixo de 13 classes ativas; SHA-256 do manifesto: `c7e250ecbd08cb3ae2ee4b57ed90ebec10f652cec256b5e36942105724c1f595`.
- Reenumeração exata dos blockers por subconjuntos do universo.
- Suporte de uma classe = conjunto dos blockers que a contêm.
- Duas classes são equivalentes quando seus suportes completos coincidem.
- Histograma de interseção conta, para cada par não ordenado de blockers distintos, o tamanho da interseção.
- Comparabilidade verifica se um blocker está contido em outro.

## Resultados: distribuição dos tamanhos e antichain

| Limiar | Família | Blockers | Tamanhos | Pares comparáveis |
|---|---|---:|---|---:|
| 0,01 | {1,4} | 126 | 2:3; 3:9; 4:39; 5:52; 6:23 | 0 |
| 0,01 | {2,3} | 98 | 3:31; 4:37; 5:19; 6:11 | 0 |
| 0,01 | união | 153 | 3:20; 4:49; 5:61; 6:23 | 0 |
| 0,1 | {1,4} | 21 | 1:2; 2:7; 4:12 | 0 |
| 0,1 | {2,3} | 18 | 1:2; 2:16 | 0 |
| 0,1 | união | 21 | 1:2; 2:7; 4:12 | 0 |

Não há relações próprias de inclusão entre blockers distintos: cada família é uma antichain, como esperado para uma família de transversais mínimos por inclusão. Isso não significa ausência de relações entre as classes internas de cada blocker; significa que nenhum blocker inteiro contém outro.

## Frequência das classes nos blockers

A ordem das frequências segue as 13 classes ativas.

| Classe | {1,4} 0,01 | {2,3} 0,01 | União 0,01 | {1,4} 0,1 | {2,3} 0,1 |
|---|---:|---:|---:|---:|---:|
| P01 | 45 | 36 | 53 | 5 | 4 |
| P04 | 71 | 34 | 75 | 4 | 4 |
| P05 | 48 | 33 | 60 | 10 | 4 |
| P09 | 53 | 33 | 57 | 0 | 0 |
| P10 | 53 | 37 | 61 | 5 | 4 |
| P11 | 43 | 30 | 51 | 10 | 4 |
| P13 | 9 | 27 | 27 | 4 | 4 |
| P17 | 43 | 39 | 56 | 5 | 4 |
| P18 | 52 | 33 | 64 | 10 | 4 |
| P20 | 51 | 34 | 63 | 1 | 1 |
| P23 | 28 | 12 | 28 | 0 | 0 |
| P24 | 37 | 24 | 40 | 1 | 1 |
| P25 | 54 | 30 | 64 | 9 | 0 |

Na união a 0,01, P04 aparece em 75 dos 153 blockers, enquanto P18 e P25 aparecem em 64 cada; P13 aparece em 27. A frequência é contagem de suporte, não medida de causalidade ou importância topológica.

No limiar 0,1, P09 e P23 têm suporte vazio nas três famílias (não aparecem em nenhum blocker). Em {2,3}, P25 também tem suporte vazio. Essas ausências são fatos relativos às famílias finitas analisadas.

## Equivalência por suporte

- Limiar 0,01: nenhuma dupla de classes ativas possui vetores de suporte idênticos na união.
- Limiar 0,1: na união, P09 e P23 têm suportes idênticos e vazios; não foi encontrada outra classe equivalente.
- A equivalência de suporte é dependente do limiar e da família, não uma equivalência topológica.

## Interseções entre blockers

Histograma: tamanho da interseção : quantidade de pares não ordenados.

| Limiar | Família | Histograma de interseções |
|---|---|---|
| 0,01 | {1,4} | 0:799; 1:2434; 2:2646; 3:1485; 4:459; 5:52 |
| 0,01 | {2,3} | 0:956; 1:1981; 2:1255; 3:447; 4:96; 5:18 |
| 0,01 | união | 0:1364; 1:3965; 2:3830; 3:1895; 4:522; 5:52 |
| 0,1 | {1,4} | 0:93; 1:51; 2:36; 3:30 |
| 0,1 | {2,3} | 0:105; 1:48 |
| 0,1 | união | 0:93; 1:51; 2:36; 3:30 |

A interseção média por par de blockers na união é 1,690574 no limiar 0,01 e 1,014286 no limiar 0,1. O valor médio depende da distribuição dos tamanhos; não deve ser lido isoladamente como densidade normalizada.

## Sobreposição entre blockers das duas holonomias

| Limiar | Comuns | União das duas famílias de blockers | Jaccard |
|---|---:|---:|---:|
| 0,01 | 37 | 187 | 0,197861 |
| 0,1 | 9 | 30 | 0,300000 |

A similaridade entre blockers das holonomias aumenta no limiar mais restritivo, embora as famílias de entrada também mudem de tamanho. A união dos blockers de cada holonomia não deve ser confundida com o blocker da união das famílias de sextuplos.

## Conclusões e ressalvas

1. Os blockers formam antichains em todos os seis casos: não há pares distintos comparáveis por inclusão.
2. No limiar 0,01, a união concentra suporte sobretudo em P04, P18, P25 e P20; P13 tem frequência relativamente baixa.
3. No limiar 0,1, P09 e P23 ficam fora de todos os blockers; a equivalência de suporte entre ambas é trivialmente vazia.
4. A sobreposição de blockers entre holonomias é parcial: Jaccard 0,197861 em 0,01 e 0,3 em 0,1.
5. Nenhum desses resultados estabelece causalidade, invariância topológica ou generalização para outros limiares.

## Implementação reprodutível

- Verificador: `scripts/analyze_stage583cz3ah7_48_blocker_structure.py`.
- Testes sintéticos: `scripts/tests/test_stage583cz3ah7_48_blocker_structure.py` (cinco controles).
- Workflow: `.github/workflows/verify-stage583cz3ah7-48.yml`.
- O workflow foi incluído e um commit posterior buscou disparar a execução, mas a consulta ao GitHub não retornou runs associados. A CI e o artefato ainda não foram confirmados; portanto, esta etapa não é homologada.
