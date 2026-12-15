# Etapa 537 — restrições algébricas aos automorfismos abstratos — 15/12/2026

## Objetivo

Avançar da simetria geométrica (etapa 536) para automorfismos abstratos de
\[
\Gamma=\Gamma(2,3,\Delta)
=\langle x,y,z\mid x^2=y^3=z^\Delta=xyz=1\rangle,
\qquad \Delta\ge7.
\]
A questão é saber o que um isomorfismo abstrato precisa preservar sem supor previamente que seja realizado por um homeomorfismo do orbifold.

## Subgrupos finitos e ordens

O grupo é um grupo Fuchsiano cocompacto. Pela ação discreta e fiel sobre o plano hiperbólico, todo subgrupo finito fixa um ponto do plano; o estabilizador desse ponto é conjugado a um grupo cíclico de isotropia de um dos três pontos cônicos. Assim, os subgrupos finitos não triviais estão contidos em conjugados dos estabilizadores cônicos, cujas ordens são \(2,3,\Delta\).

Como \(\Delta\ge7\), há uma única ordem máxima entre esses estabilizadores: \(\Delta\). Logo os subgrupos cíclicos finitos maximais de ordem \(\Delta\) são caracterizados algebricamente por sua ordem e maximalidade. Qualquer automorfismo abstrato de \(\Gamma\) preserva a coleção desses subgrupos e sua classe de conjugação.

Isso identifica o subgrupo
\[
C=\langle z\rangle\cong C_\Delta
\]
até conjugação, sem recorrer a uma realização geométrica do automorfismo.

## O que ainda não se segue

Se \(\varphi\) é um automorfismo abstrato e, após conjugação, \(\varphi(C)=C\), então
\[
\varphi(z)=z^u,\qquad u\in(\mathbb Z/\Delta\mathbb Z)^\times.
\]
A preservação do subgrupo cíclico não implica, por si só, que \(u=\pm1\).

Por exemplo, para \(\Delta=9\),
\[
(\mathbb Z/9\mathbb Z)^\times=\{1,2,4,5,7,8\}.
\]
A informação de ordem permite seis geradores possíveis. A etapa 536 demonstrou que a ação geométrica considerada só produz \(u=\pm1\), mas não provou que todos os automorfismos abstratos sejam geométricos.

Portanto, o argumento de subgrupos finitos fecha uma parte da lacuna: a classe do subgrupo cônico de ordem \(\Delta\) é intrínseca. Não fecha a ação no gerador, que é o dado necessário para controlar a classe da extensão central.

## Consequência para o resíduo da etapa 535

O resíduo \(c=sq\bmod\Delta\) pode, sob uma ação abstrata que induza \(z\mapsto z^u\), transformar-se segundo uma regra que envolve \(u\), além da possível inversão da fibra. A regra exata depende da identificação entre a classe de extensão em \(H^2(\Gamma;\mathbb Z)\) e o parâmetro da relação periférica. Não afirmamos aqui que a órbita completa seja a unidade inteira, nem que o resíduo isolado já classifique a extensão.

O exemplo \(\Delta=9\), resíduos \(8\) e \(7\), deixa de ser uma obstrução conclusiva: como \(7\) e \(8\) são unidades, o argumento de ordem não exclui uma automorfia que realize uma potência apropriada.

## Resultado rigoroso desta etapa

1. Para \(\Delta\ge7\), os subgrupos finitos maximais da base triangular têm ordens \(2,3,\Delta\).
2. A ordem \(\Delta\) é única e, portanto, a classe de conjugação dos subgrupos cíclicos maximais de ordem \(\Delta\) é preservada por qualquer automorfismo abstrato.
3. O automorfismo induzido no gerador desse subgrupo pode, com os argumentos atuais, ser apenas limitado a uma unidade \(u\pmod\Delta\); não foi provado que \(u=\pm1\).
4. Não há, portanto, classificação abstrata completa nesta etapa.

A afirmação sobre subgrupos finitos usa a ação Fuchsiana: um grupo finito de isometrias do plano hiperbólico fixa um ponto, e os estabilizadores finitos são precisamente os grupos de isotropia dos pontos cônicos. O verificador apenas checa a aritmética das ordens e das unidades; não prova o teorema geométrico.

## Próxima questão

Estudar a realização de automorfismos de grupos Fuchsianos cocompactos e, de modo mais direto, determinar a imagem do homomorfismo de restrição
\[
\operatorname{Aut}(\Gamma)\longrightarrow
\operatorname{Aut}(C_\Delta)\cong(\mathbb Z/\Delta)^\times
\]
para o subgrupo elíptico maximal característico até conjugação. Em seguida, calcular a ação compatível em \(H^2(\Gamma;\mathbb Z)\).

## Dependências

- Etapa 525: apresentação triangular.
- Etapa 530: extensão central.
- Etapa 535: resíduo \(sq\bmod\Delta\).
- Etapa 536: automorfismos geométricos e distinção geométrica.

## Homologação

CI aprovada nas execuções `49614782077` e `49614772655`; job `verify` concluído com `success`.
