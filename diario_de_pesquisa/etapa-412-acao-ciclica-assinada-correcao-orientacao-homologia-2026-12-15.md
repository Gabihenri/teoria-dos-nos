# Etapa 412 — ação cíclica assinada e correção de orientação em homologia — 15/12/2026

## Pergunta

A discrepância de longitude da Etapa 411 pode resultar apenas de uma escolha de orientação de um componente? A mesma inversão de sinal também corrige a ação de ordem três induzida pela trança candidata?

## Dados

- Etapa 373: a ação de Artin \(\gamma\) induz em \(H_1(F_3)\) o ciclo \(x_1\mapsto x_2\mapsto x_3\mapsto x_1\).
- Etapa 397: a simetria geométrica \(\sigma\) induz o ciclo \(m_1\mapsto m_2\mapsto m_3\mapsto m_1\) em homologia.
- Etapa 411: sob cada uma das três marcações cíclicas certificadas, a imagem da longitude candidata tem exatamente uma coordenada negativa.

## Cálculo

Para cada marcação, seja \(F\) a matriz de permutação assinada que transporta a base candidata para a base de Wirtinger. A ação transportada é
\[
A=F P F^{-1},
\]
onde \(P\) é a matriz do ciclo positivo \(m_1\to m_2\to m_3\to m_1\).

Se \(v\) é o vetor homológico da longitude candidata, existe exatamente uma coordenada negativa. Seja \(D\) a matriz diagonal que troca o sinal precisamente nessa coordenada. O verificador calcula exatamente:
\[
DAD^{-1}=P,\qquad Dv=(1,1,1).
\]
Como \(D^{-1}=D\), as identidades são verificadas por multiplicação de matrizes inteiras.

Resultados:

| Marcação | Vetor inicial da longitude | Coordenada invertida | Vetor corrigido |
|---|---|---|---|
| 1 | \((1,1,-1)\) | \(m_3\) | \((1,1,1)\) |
| 2 | \((-1,1,1)\) | \(m_1\) | \((1,1,1)\) |
| 3 | \((1,-1,1)\) | \(m_2\) | \((1,1,1)\) |

Nas três linhas, a ação cíclica assinada transportada também se torna exatamente a matriz da simetria geométrica após a mesma correção de sinal.

## Conclusão

A discrepância homológica da Etapa 411 é removível por uma inversão de orientação de um único componente, e essa mesma inversão corrige simultaneamente:
1. o vetor homológico da longitude candidata;
2. a ação cíclica de ordem três em \(H_1\).

Portanto, a Etapa 411 não deve ser interpretada como uma obstrução homológica absoluta. Ela detectou uma incompatibilidade das orientações usadas naquela marcação específica.

## O que ainda não foi provado

A matriz diagonal \(D\) é, neste certificado, uma mudança de coordenadas de orientação em homologia. Não foi provado que ela se levanta a:
- uma automorfia do grupo Borromeano;
- uma automorfia do complexo de face-pairing;
- um mapa dos toros periféricos que inverta simultaneamente meridiano e longitude no componente escolhido;
- uma conjugação baseada das ações \(\gamma\) e \(\sigma\) nos grupos completos;
- um isomorfismo dos grupos dos exteriores não preenchidos que preserve todos os subgrupos periféricos.

O próximo passo é confrontar a correção de sinal com o grupo de automorfismos certificado na Etapa 324 e, em seguida, testar as palavras completas, não apenas suas imagens em \(H_1\).

## Reprodutibilidade

- Script: `scripts/borromean_stage412_signed_cyclic_action_h1.py`.
- Certificado: `certificados/borromean_stage412_signed_cyclic_action_h1.json`.
- Workflow: `.github/workflows/borromean-stage412.yml`.
- CI: [49520707620](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49520707620), `success`.

**Classificação:** compatibilidade homológica após uma inversão de orientação de componente, certificada nas três marcações; levantamento ao grupo e equivalência periférica completa permanecem em aberto.
