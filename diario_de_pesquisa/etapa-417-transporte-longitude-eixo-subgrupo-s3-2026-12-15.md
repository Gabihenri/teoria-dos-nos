# Etapa 417 — transporte da longitude do eixo sob o subgrupo S3 — 15/12/2026

## Questão

As seis automorfias do grupo de Wirtinger classificadas na Etapa 414 conseguem corrigir a discrepância homológica entre as três longitudes candidatas do eixo, da Etapa 411, e a translação do eixo original?

## Dados de entrada

A Etapa 411 registra as três palavras candidatas:
- marcação 1: \(m_1m_2m_3^{-1}\), vetor \((1,1,-1)\);
- marcação 2: \(m_2m_3m_1^{-1}\), vetor \((-1,1,1)\);
- marcação 3: \(m_3m_1m_2^{-1}\), vetor \((1,-1,1)\).

A palavra de translação do eixo original é
\[
h=m_1m_2m_1^{-1}m_3m_1,
\]
com vetor de abelianização \((1,1,1)\). Uma conjugação não altera a classe em \(H_1\), e a inversão de uma palavra muda o sinal do vetor.

## Método

Lemos as seis automorfias certificadas na Etapa 414, não as reconstruímos por suposição. Para cada uma das três palavras candidatas, substituímos os geradores pelas imagens exatas da automorfia, reduzimos a palavra livre e calculamos sua abelianização. Isso produz 18 transportes exatos.

A classe de uma palavra só pode ser conjugada à classe de \(h\) ou \(h^{-1}\) se seu vetor de abelianização for, respectivamente, \((1,1,1)\) ou \((-1,-1,-1)\).

## Resultado

Nos 18 casos:
- nenhuma imagem tem vetor \((1,1,1)\);
- nenhuma imagem tem vetor \((-1,-1,-1)\);
- automorfias pares preservam o padrão de um sinal negativo e dois positivos;
- automorfias ímpares produzem o padrão de dois sinais negativos e um positivo.

Portanto, nenhuma das seis automorfias do subgrupo \(S_3\) da Etapa 414 transporta qualquer uma das três longitudes candidatas à classe homológica da translação original, nem à sua inversa.

Este é um impedimento rigoroso, pois abelianização é invariante por conjugação. Não é apenas uma comparação visual das palavras.

## Alcance

A conclusão é restrita às seis automorfias certificadas na Etapa 414 e às três marcações explícitas da Etapa 411. Não exclui automorfismos do grupo Borromeano fora desse subgrupo.

O teste é homológico: não classifica conjugação de palavras baseadas completas, não determina a ação nas longitudes dos componentes como elementos do grupo, e não compara os grupos periféricos completos do exterior não preenchido de quatro componentes. Também não prova nem refuta isotopia ambiente dos pares de enlaces.

A correção diagonal da Etapa 412 continua sendo apenas uma correção de coordenadas em \(H_1\); esta etapa mostra que ela não é realizada por nenhuma das seis automorfias do subgrupo \(S_3\) testado.

## Reprodutibilidade

- Script: `scripts/borromean_stage417_axis_longitude_s3_transport.py`.
- Certificado: `certificados/borromean_stage417_axis_longitude_s3_transport.json`.
- Workflow: `.github/workflows/borromean-stage417.yml`.
- CI: [49523204871](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49523204871).

**Classificação:** obstrução homológica exata para as 18 combinações testadas; zero correspondências com a classe de \(h\) ou \(h^{-1}\). Não é uma classificação de todos os automorfismos.
