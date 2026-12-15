# Etapa 414 — classificação exata das automorfias por permutações assinadas — 15/12/2026

## Pergunta

Entre as transformações da forma
\[
m_i\longmapsto m_{p(i)}^{\varepsilon_i},
\qquad p\in S_3,\quad \varepsilon_i\in\{+1,-1\},
\]
quais preservam a apresentação de Wirtinger do grupo Borromeano?

A classe tem exatamente \(3!\,2^3=48\) candidatos. Ela inclui as inversões isoladas testadas na Etapa 413, mas também permite permutar os componentes e inverter vários meridianos simultaneamente.

## Critério algébrico

Sejam \(R_1,R_2,R_3\) os três relatores da apresentação certificada na Etapa 329. Para cada permutação assinada, calculamos as imagens dos três relatores em palavras livres reduzidas.

Aceitamos uma transformação quando:
1. cada imagem é conjugada ciclicamente a algum \(R_j\) ou \(R_j^{-1}\);
2. a correspondência dos três relatores é bijetiva.

A transformação é uma automorfia do grupo livre sobre os três geradores. Como ela permuta os relatores até conjugação e inversão, preserva exatamente o fecho normal que define o grupo apresentado. Assim, o critério certifica automorfias do grupo, não apenas endomorfismos.

## Resultado da enumeração

Das 48 permutações assinadas, exatamente seis passam no critério.

A regra que descreve as seis é:
\[
\boxed{\varepsilon_1=\varepsilon_2=\varepsilon_3=\operatorname{sgn}(p).}
\]

Ou seja:
- permutações pares: os três meridianos permanecem positivos;
- permutações ímpares: os três meridianos são todos invertidos.

O conjunto das seis transformações forma um grupo isomorfo a \(S_3\), de ordem seis.

Em particular, nenhuma transformação aceita inverte exatamente um meridiano ou exatamente dois meridianos. Isso estende o resultado da Etapa 413 dentro da classe de permutações assinadas: a correção de sinal isolada da Etapa 412 não aparece nesse subgrupo.

## Relação com a Etapa 324

A Etapa 324 classificou o grupo de automorfismos combinatoriais \(D_8\) de um complexo de face-pairing específico e sua ação em \(H_1\) de um toro de cúspide, onde as matrizes são \(I\) e \(-I\).

A Etapa 414 classifica uma classe diferente: automorfismos do grupo de Wirtinger que são permutações assinadas dos três geradores. O grupo encontrado é \(S_3\).

Esses resultados não devem ser identificados entre si: os objetos, as marcações e as ações periféricas examinadas são distintos.

## Limites

- A classificação é exaustiva somente entre as 48 permutações assinadas dos geradores fixos.
- Não classifica automorfismos que enviam meridianos a conjugados não triviais de meridianos ou de seus inversos.
- Não calcula ainda a ação das seis automorfias em palavras periféricas baseadas completas.
- Não prova que cada automorfia algébrica se estenda a um homeomorfismo do exterior.
- Não prova nem refuta isotopia ambiente entre os pares de enlaces de quatro componentes em comparação.

## Reprodutibilidade

- Script: `scripts/borromean_stage414_signed_permutation_automorphisms.py`.
- Certificado: `certificados/borromean_stage414_signed_permutation_automorphisms.json`.
- Workflow: `.github/workflows/borromean-stage414.yml`.
- CI: [49521394483](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49521394483), `success`.

**Classificação:** exatamente seis automorfias por permutações assinadas na marcação fixa de Wirtinger, formando \(S_3\); a correção de um único sinal não é realizável nessa classe.
