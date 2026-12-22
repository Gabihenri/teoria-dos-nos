# AH.7.712 — vizinhança regular de arco PL e limite da extensão ambiente

**Data:** 22/12/2026  
**Branch:** main

## Teorema

Se (alphasubsetmathbb R^3) é um arco PL propriamente embutido em uma 3-variedade PL (M), então uma vizinhança regular suficientemente pequena (N(alpha)) é PL-homeomorfa ao produto (I	imes D^2), portanto a uma 3-bola. O arco (alpha) corresponde ao núcleo (I	imes{0}), e as duas extremidades do núcleo pertencem às duas regiões de extremidade da fronteira da vizinhança.

## Demonstração (estrutura local)

Uma subdivisão PL torna o arco um subcomplexo 1-dimensional. A teoria de vizinhanças regulares em variedades PL fornece um espessamento regular do subcomplexo. Localmente, ao longo de cada aresta do arco, o espessamento é um prisma (I	imes D^2); em cada vértice interno, os prismas adjacentes são colados por uma bola PL que preserva o disco transversal. Como o subcomplexo é um intervalo e não possui ciclos, a colagem dos discos transversais ao longo da ordem linear do arco produz um produto PL (I	imes D^2). A escolha de uma trivialização do fibrado normal PL ao longo de um intervalo não tem obstrução: o intervalo é contrátil. Assim (N(alpha)cong_{mathrm{PL}}I	imes D^2cong_{mathrm{PL}}B^3), com núcleo (alpha).

## Aplicação às configurações R1

A AH.683 fornece um arco poligonal espacial final e a AH.684 compara os extremos espaciais das configurações antes/depois. Se ambos os arcos são de fato PL embutidos (não apenas aceitos por um filtro conservador), cada um possui uma vizinhança regular que é uma 3-bola com o arco como núcleo. Portanto, cada par local (vizinhança, arco) tem tipo PL abstrato padrão.

## Limite decisivo: não é isotopia ambiente

A conclusão anterior é **individual para cada arco**. Ela não afirma que as duas vizinhanças regulares possam ser escolhidas como a mesma região espacial fixa, nem que exista um homeomorfismo entre elas que seja identidade na fronteira externa e leve o arco inicial ao final. Muito menos prova que esse homeomorfismo se estende por identidade ao complemento em (M).

Essa distinção é essencial: vizinhanças regulares de arcos knotted também são bolas com núcleo padrão como pares abstratos; a informação de nó pode residir no complemento da vizinhança. Logo, o teorema não pode ser usado isoladamente para concluir que dois arcos são ambientemente isotópicos.

## Próxima obrigação

Construir uma única 3-bola PL (Bsubsetmathbb R^3), com fronteira fixa, que contenha os dois patches em tempos distintos, e um homeomorfismo PL (h:B	o B) tal que:
1. (h|_{partial B}=mathrm{id});
2. (h(alpha_0)=alpha_1), preservando os extremos marcados;
3. a triangulação geométrica de (B) seja explicitamente embutida e todas as interseções de tetraedros sejam exatamente as faces combinatoriamente compartilhadas.

Somente então o princípio de Alexander da AH.678 pode converter (h) em isotopia ambiente suportada em (B).

## Natureza do resultado

Teorema padrão de vizinhanças regulares PL, com aplicação conceitual às configurações do estudo. Não é um certificado computacional novo, não reabilita a fixture geométrica rejeitada na AH.707 e não homologa G2.
