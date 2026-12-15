# Etapa 413 — obstrução por quocientes finitos à inversão isolada de meridiano — 15/12/2026

## Pergunta

A correção diagonal \(D_i\) da Etapa 412 pode ser realizada pela substituição de Nielsen que inverte apenas o meridiano \(m_i\), mantendo os outros dois geradores de Wirtinger fixos?

A pergunta é mais restrita que a existência de qualquer automorfia com ação homológica semelhante. Ela testa a realização literal da inversão isolada na marcação de Wirtinger.

## Método

Usamos a apresentação de Wirtinger certificada na Etapa 329:
\[
G=\langle m_1,m_2,m_3\mid R_1,R_2,R_3\rangle.
\]

Para cada \(i\in\{1,2,3\}\), procuramos uma representação
\[
\rho_i:G\longrightarrow SL(2,\mathbb F_3)
\]
tal que todos os relatores originais sejam enviados à identidade, mas ao substituir somente \(m_i\) por \(m_i^{-1}\), pelo menos um relator deixe de ser identidade.

O grupo \(SL(2,\mathbb F_3)\) tem ordem 24. O script enumera suas 24 matrizes e encontra testemunhas explícitas para as três inversões.

## Testemunhas

As matrizes são escritas na ordem \([a,b,c,d]\), representando \(\begin{pmatrix}a&b\\c&d\end{pmatrix}\), com entradas em \(\mathbb F_3\).

| Inversão testada | Imagens de \((m_1,m_2,m_3)\) | Relatores que falham após a inversão |
|---|---|---|
| \(m_1\mapsto m_1^{-1}\) | \(( [0,1,2,1], [0,1,2,0], [1,1,1,2])\) | \(R_2,R_3\) |
| \(m_2\mapsto m_2^{-1}\) | \(( [0,1,2,0], [0,1,2,1], [1,2,2,2])\) | \(R_1,R_3\) |
| \(m_3\mapsto m_3^{-1}\) | \(( [0,1,2,0], [1,1,1,2], [0,1,2,1])\) | \(R_1,R_2\) |

Em cada linha, todas as três relações originais são satisfeitas. Após a inversão isolada, as imagens dos relatores que falham são \(-I=[2,0,0,2]\), não a identidade.

## Dedução

Se a substituição livre
\[
d_i(m_i)=m_i^{-1},\qquad d_i(m_j)=m_j\quad(j\ne i)
\]
induzisse um endomorfismo de \(G\), então cada \(d_i(R_k)\) pertenceria ao fecho normal dos relatores. Toda representação de \(G\) em qualquer grupo teria, portanto, de enviar \(d_i(R_k)\) à identidade.

As representações explícitas acima contradizem essa consequência para cada \(i\). Logo, nenhuma das três substituições isoladas \(d_i\) preserva o fecho normal da apresentação, e nenhuma induz um endomorfismo de \(G\) na marcação fixa de Wirtinger.

## Conclusão

A correção homológica da Etapa 412 **não se levanta à inversão literal de um único gerador de Wirtinger com os outros dois mantidos fixos**. Isso é uma obstrução algébrica exata, certificada por quocientes finitos.

A conclusão é deliberadamente limitada. Não exclui uma automorfia que envie o meridiano a um conjugado de seu inverso, que altere simultaneamente os outros geradores, ou que use outra marcação periférica. Também não classifica todas as automorfias do grupo Borromeano nem todos os homeomorfismos do exterior.

A Etapa 412 continua correta como cálculo em \(H_1\): a matriz diagonal corrige os vetores e a ação cíclica homológica. O que a Etapa 413 mostra é que essa matriz não é, por si só, a ação induzida pela substituição de Nielsen mais simples.

## Reprodutibilidade

- Script: `scripts/borromean_stage413_single_meridian_inversion_obstruction.py`.
- Certificado: `certificados/borromean_stage413_single_meridian_inversion_obstruction.json`.
- Workflow: `.github/workflows/borromean-stage413.yml`.
- CI: [49521090223](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49521090223), `success`.

**Classificação:** obstrução exata às três inversões isoladas na marcação de Wirtinger, via testemunhas em \(SL(2,\mathbb F_3)\); outras realizações periféricas continuam em aberto.
