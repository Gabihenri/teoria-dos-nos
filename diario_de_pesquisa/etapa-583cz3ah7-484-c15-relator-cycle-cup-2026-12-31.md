# Etapa 583-CZ.3-AH.7.484-C15 — avaliação do cociclo em ciclos bar genuínos

**Data:** 31/12/2026  
**Verificador:** \`verificadores/ah7484_c15_relator_cycle_cup.py\`

## 1. Correção da construção de ciclos

Uma palavra de relação \(r=s_1\cdots s_m=1\) não torna, por si só, o caminho bar \(\sum_k[p_{k-1}\mid s_k]\) um 2-ciclo: sua fronteira contém \(\sum_k[s_k]\), que não é literalmente zero na cadeia bar normalizada. Para um comutador \(t_it_jt_i^{-1}t_j^{-1}\), corrigimos isso subtraindo os 2-símplices \([t_i\mid t_i^{-1}]\) e \([t_j\mid t_j^{-1}]\). A fronteira resultante é
\[
[t_i]+[t_j]-[t_i]-[t_j]=0.
\]
Assim, os seis ciclos de comutadores são ciclos bar genuínos.

As palavras de conjugação e a relação quadrática não têm soma de expoentes nula na cadeia livre de grau um; seus caminhos isolados não são ciclos. Foram removidas da tabela de avaliações, em vez de serem tratadas incorretamente como ciclos.

## 2. Avaliação do cociclo

Para \(c(u,v)=\varphi(u)\psi(v)\), a avaliação corrigida em cada ciclo de comutador é o valor do caminho menos as duas correções inversas. Na ordem \((12),(13),(14),(23),(24),(34)\), obtemos:

| Modelo | Avaliações |
|---|---|
| M1 | \((6,0,2,-6,0,2)\) |
| M2 | \((6,0,6,-4,0,4)\) |
| M3 | \((-6,0,-6,4,2,-4)\) |

Os valores M3 corrigem a avaliação anterior, que usava caminhos de relação sem corrigir os termos inversos. Os valores de M1 e M2 coincidem numericamente com a primeira tabela, mas agora são calculados em ciclos genuínos.

## 3. Limite do resultado

São avaliações exatas de uma classe de cohomologia em seis ciclos explícitos de \(H_2(\Gamma_i;\mathbb Z)\). Ainda não sabemos se esses ciclos geram \(H_2\), quais relações entre eles vêm de 3-cadeias, nem como se comparam a uma base integral. Portanto, não inferimos coordenadas globais ou torsionais a partir desta tabela.

**Demonstrado:** construção de seis ciclos bar genuínos por modelo e avaliação exata do cociclo nesses ciclos.

**Em aberto:** determinar o subgrupo que esses ciclos geram em \(H_2\), as relações de 3-cadeias e as coordenadas integrais da classe.
