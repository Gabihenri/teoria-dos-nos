# Etapa 583-CZ.3-AH.7.49 — posto e espectro da matriz de incidência dos blockers

**Data:** 16/12/2026  
**Estado:** RESULTADOS NUMÉRICOS E CERTIFICADOS DE POSTO PRELIMINARES; HOMOLOGAÇÃO PENDENTE DE CI E CONFERÊNCIA DO ARTEFATO.

## Pergunta

As famílias de blockers estudadas em AH.7.47–AH.7.48 possuem organização matricial que distingue os limiares e as duas holonomias?

## Construção

Para cada família de blockers \(B=(B_1,\ldots,B_m)\), constrói-se a matriz binária de incidência \(M\in\{0,1\}^{13\times m}\), com
\[
M_{ij}=1\iff P_i\in B_j.
\]
A matriz de Gram é \(G=MM^{\mathsf T}\). Seus elementos diagonais são as frequências de cada classe nos blockers; os elementos fora da diagonal são coocorrências. As correlações normalizadas são
\[
\rho_{ij}=\frac{G_{ij}}{\sqrt{G_{ii}G_{jj}}}
\]
quando ambos os suportes são não vazios.

## Certificação do posto racional

O posto foi certificado por limites coincidentes: o posto calculado módulo o primo 1.000.003 fornece um limite inferior para o posto racional; o número de linhas não nulas fornece um limite superior. Quando os limites coincidem, o posto racional fica determinado exatamente. A nulidade reportada é no espaço de coordenadas das 13 classes.

| Limiar | Família | Blockers | Posto em Q | Nulidade |
|---|---|---:|---:|---:|
| 0,01 | {1,4} | 126 | 13 | 0 |
| 0,01 | {2,3} | 98 | 13 | 0 |
| 0,01 | união | 153 | 13 | 0 |
| 0,1 | {1,4} | 21 | 11 | 2 |
| 0,1 | {2,3} | 18 | 9 | 4 |
| 0,1 | união | 21 | 11 | 2 |

Os postos modulares atingem exatamente os limites superiores dados pelas linhas não nulas. No limiar 0,1, as nulidades correspondem às classes sem suporte:
- {1,4}: P09 e P23;
- {2,3}: P09, P23 e P25;
- união: P09 e P23.

A família {2,3} a 0,1 tem nulidade 4, embora apenas três linhas sejam nulas: existe uma dependência linear adicional entre as linhas restantes. Isto é certificado pelo posto modular 9 e não apenas inferido numericamente.

## Espectros singulares

Valores singulares de \(M\), arredondados a seis casas decimais e ordenados de forma decrescente:

| Limiar | Família | Valores singulares |
|---|---|---|
| 0,01 | {1,4} | 15,703728; 7,170516; 6,635421; 6,120013; 5,835816; 5,776360; 5,718077; 5,668801; 5,364085; 5,196110; 3,133898; 2,880745; 1,159949 |
| 0,01 | {2,3} | 12,012041; 6,294352; 5,747597; 5,322284; 5,224817; 5,162477; 5,105191; 4,867569; 4,422061; 4,056641; 3,137355; 2,345743; 1,291468 |
| 0,01 | união | 16,691892; 7,836407; 7,073145; 6,637346; 6,493728; 6,407959; 6,264309; 6,155092; 5,997585; 5,672252; 4,894774; 3,248699; 1,368289 |
| 0,1 | {1,4} | 5,645893; 2,286175; 2,236068; 2,236068; 2,048589; 2; 2; 1,625460; 1; 1; 0,241790; 0; 0 |
| 0,1 | {2,3} | 2,828427; 2; 2; 2; 2; 2; 2; 1; 1; 0; 0; 0; 0 |
| 0,1 | união | 5,645893; 2,286175; 2,236068; 2,236068; 2,048589; 2; 2; 1,625460; 1; 1; 0,241790; 0; 0 |

O espectro é calculado numericamente a partir de \(MM^{\mathsf T}\); a afirmação de posto não depende da tolerância numérica, pois tem certificado modular independente.

## Correlações normalizadas mais altas

- {1,4}, limiar 0,01: P09–P23 (0,623009); P04–P23 (0,538274); P17–P25 (0,498058).
- {2,3}, limiar 0,01: P18–P25 (0,667424); P09–P23 (0,552771); P09–P10 (0,515127).
- União, limiar 0,01: P09–P23 (0,600751); P04–P23 (0,523723); P17–P25 (0,501115).
- {1,4}, limiar 0,1: P05–P25, P11–P25 e P18–P25 (0,632456 cada).
- {2,3}, limiar 0,1: as maiores correlações não nulas são 0,25, com vários pares empatados.
- União, limiar 0,1: coincide com {1,4}, pois as famílias de blockers coincidem neste limiar.

## Interpretação

1. A 0,01 bit, todas as seis? Não: as três famílias examinadas têm posto completo 13 no espaço das classes. Portanto, nenhuma direção linear de classe fica invisível à matriz de incidência.
2. A 0,1 bit, o posto cai para 11 na família {1,4} e na união, e para 9 em {2,3}. Parte da perda vem de classes de suporte nulo; em {2,3}, há ainda uma dependência linear entre linhas não nulas.
3. A coincidência entre os espectros de {1,4} e da união a 0,1 decorre da coincidência já observada entre suas famílias de blockers, não de uma nova lei espectral.
4. P09–P23 apresenta correlação elevada no limiar 0,01 em todas as três famílias, mas essa associação é uma propriedade da incidência finita, não uma relação causal.
5. Não se conclui que os valores singulares sejam invariantes topológicos ou autovalores de um operador físico. A escolha de rotulagem e do conjunto de blockers é parte essencial da construção.

## Implementação reprodutível

- Verificador: `scripts/analyze_stage583cz3ah7_49_incidence_spectrum.py`.
- Testes sintéticos: `scripts/tests/test_stage583cz3ah7_49_incidence_spectrum.py` (cinco controles).
- Workflow: `.github/workflows/verify-stage583cz3ah7-49.yml`.
- Dependência numérica explícita: NumPy.
- Manifesto AH.7.35: SHA-256 `c7e250ecbd08cb3ae2ee4b57ed90ebec10f652cec256b5e36942105724c1f595`.
- A consulta GitHub para o commit de ativação do workflow não retornou runs nem status checks. Logo, CI e artefato não foram conferidos; esta etapa não está homologada.
