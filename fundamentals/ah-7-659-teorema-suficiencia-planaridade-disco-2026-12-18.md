# AH.7.659 — suficiência do critério de planaridade relativa ao disco

**Data:** 18/12/2026  
**Branch:** \`main\`

## Teorema

Seja \(T\) uma transcrição orientada válida de tangle com quatro portos distintos em ordem cíclica marcada \(p_1,p_2,p_3,p_4\). Construa o mapa ribbon aumentado \(G^+\) acrescentando o ciclo
\[
p_1p_2,\ p_2p_3,\ p_3p_4,\ p_4p_1
\]
e, em cada porto \(p_i\), imponha a rotação cíclica
\[
(b_i^-,b_i^+,t_i),
\]
onde \(b_i^-\) é o dart da aresta de fronteira que chega a \(p_i\), \(b_i^+\) é o dart da aresta de fronteira que sai de \(p_i\), e \(t_i\) é o dart incidente ao tangle. Nos crossings, mantenha exatamente as rotações cíclicas transcritas.

**Teorema (critério de realização no disco).** A transcrição \(T\) admite uma realização por embedding no disco orientado, com os portos na ordem cíclica marcada e com todas as rotações locais prescritas, se e somente se cada componente conexa \(C\) do mapa ribbon aumentado \(G^+\) tem gênero zero.

O critério pressupõe a validade local da transcrição (incidência dos halfedges, orientação das strands, pares over/under e sinais). O gênero é determinado pelas rotações e incidências; os dados over/under e os sinais não alteram a planaridade do grafo subjacente.

## Demonstração

### Lema 1 — o ciclo prescrito é uma face

Seja \(\alpha\) a involução que troca os dois darts de cada aresta e \(\sigma\) a permutação de rotação. Defina a permutação de faces \(\varphi=\sigma\circ\alpha\).

Se \(b_i^+\) é o dart da fronteira que sai de \(p_i\), então
\[
\alpha(b_i^+)=b_{i+1}^-.
\]
Pela rotação escolhida no porto \(p_{i+1}\),
\[
\sigma(b_{i+1}^-)=b_{i+1}^+.
\]
Logo,
\[
\varphi(b_i^+)=b_{i+1}^+,
\]
com índices módulo quatro. Portanto, os quatro darts \(b_1^+,b_2^+,b_3^+,b_4^+\) formam exatamente um ciclo de \(\varphi\): o ciclo de fronteira prescrito é uma face.

Essa propriedade é forçada pela construção. A verificação correspondente no código é uma asserção de consistência da implementação, não uma obstrução independente adicional.

### Lema 2 — gênero zero equivale à realização esférica de uma componente

Um sistema de rotações finito e conexo define uma superfície ribbon orientável: engrossam-se os vértices em discos, ligam-se esses discos por bandas segundo as arestas e preservam-se as ordens cíclicas. As componentes da fronteira dessa vizinhança são então preenchidas por discos, obtendo uma superfície fechada orientável na qual o grafo está celularmente embutido.

Se \(V_C,E_C,F_C\) são, respectivamente, os números de vértices, arestas e faces da componente conexa \(C\), sua característica de Euler é
\[
\chi_C=V_C-E_C+F_C.
\]
Como a superfície é fechada, conexa e orientável,
\[
\chi_C=2-2g_C.
\]
Assim,
\[
g_C=\frac{2-V_C+E_C-F_C}{2}.
\]
A superfície é uma esfera se e somente se \(g_C=0\). Portanto, gênero zero é necessário e suficiente para que a componente tenha uma realização esférica que preserve o sistema de rotações.

### Necessidade

Suponha que \(T\) tenha uma realização no disco com a ordem de portos e as rotações prescritas. Acrescente a circunferência do disco como ciclo de fronteira e considere a face exterior. Isso produz uma realização planar do mapa aumentado na esfera. Cada componente conexa do mapa aumentado está, portanto, embutida na esfera. Pelo Lema 2, seu gênero é zero.

### Suficiência

Suponha que todas as componentes conexas do mapa aumentado tenham gênero zero. Pelo Lema 2, cada uma admite uma realização esférica que preserva suas rotações.

A componente que contém o ciclo dos quatro portos possui, pelo Lema 1, uma face cuja fronteira é exatamente o ciclo marcado \(p_1p_2p_3p_4p_1\). Remova o interior dessa face na esfera. O restante da esfera é um disco fechado, e a componente com os portos fica embutida nesse disco com a ordem de fronteira prescrita.

As demais componentes são fechadas e desconexas do ciclo de portos. Como cada uma tem gênero zero, admite uma realização esférica. A componente que contém o ciclo de fronteira tem pelo menos uma face no lado interno desse ciclo, pois o ciclo é simples e separa a esfera; escolhemos uma dessas faces, que é um disco aberto no embedding celular. Colocamos nela a realização de cada componente fechada, dentro de pequenos subdiscos mutuamente disjuntos. Isso não altera as rotações da componente de fronteira nem as rotações internas das componentes fechadas. O resultado é uma realização conjunta no disco.

Conclui-se a suficiência.

\(\square\)

## Consequência computacional

O verificador \`validate_disk_planarity\` calcula, para cada componente conexa do mapa aumentado,
\[
g_C=\frac{2-V_C+E_C-F_C}{2}.
\]
Ele rejeita gêneros positivos ou valores incompatíveis com uma superfície orientável fechada. O ciclo de fronteira é imposto pela própria construção e verificado como invariante de consistência.

Assim, sob as hipóteses do teorema, a condição implementada de gênero zero em todas as componentes é necessária e suficiente para a realizabilidade combinatória no disco. Não é apenas uma heurística.

## Teste exaustivo de quatro portos

Foi acrescentado um teste que percorre as \(4!=24\) associações entre os quatro portos marcados e os quatro halfedges de um crossing. As orientações das arestas são escolhidas para satisfazer a condição local de uma entrada e uma saída em cada strand.

Resultado:
- exatamente **4** associações são aceitas;
- são precisamente as quatro rotações cíclicas da sequência \((a,b,c,d)\);
- as outras **20** associações são rejeitadas por incompatibilidade com a ordem orientada da fronteira.

O teste não substitui a demonstração, mas verifica um conjunto completo de casos para essa fixture mínima e detecta erros de implementação na relação entre rotação local e ordem de fronteira.

## Escopo e limites

O teorema decide a existência de uma realização planar para o sistema de rotações fornecido. Não:
- recupera rotações a partir de uma imagem;
- decide se duas transcrições diferentes são isotópicas relativamente à fronteira;
- fornece uma sequência de movimentos de Reidemeister;
- certifica que uma transcrição empírica foi feita corretamente;
- homologa a conjectura G2.

Isomorfismo combinatório, planaridade relativa ao disco e isotopia relativa à fronteira continuam sendo níveis matemáticos distintos.

## CI

- Planarity **#18**, execução \`50206055355\`, job \`154838694093\`: **8 testes aprovados** (\`Ran 8 tests\`, \`OK\`), incluindo a enumeração completa das 24 associações. Esta execução ocorreu após a atualização da documentação do verificador, que esclarece que a face de fronteira é forçada pela construção. A execução #17 também aprovou os mesmos 8 testes antes desse ajuste documental.

G2 permanece sem homologação geométrica independente.
