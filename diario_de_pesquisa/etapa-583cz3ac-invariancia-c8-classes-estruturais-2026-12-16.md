# Etapa 583-CZ.3-AC — invariância de C8 sob isomorfismo rotulado

**Data:** 16/12/2026  
**Estado:** lema matemático demonstrado; cruzamento independente de certificados confirma constância nas 25 classes estruturais C8-ativas; reprodução dedicada AC ainda pendente.

## Pergunta

As duas coordenadas do par
\[
\bigl(C_{8,\{1,4\}}(G),C_{8,\{2,3\}}(G)\bigr)
\]
são invariantes das classes de isomorfismo exato dos componentes bipartidos rotulados em \(\mathbb F_5\)?

## Lema de invariância

Sejam \(G\) e \(H\) grafos bipartidos cujos vértices mantêm os lados (linha/coluna) e cujas arestas possuem rótulos em \(\mathbb F_5^*\). Suponha que
\[
\varphi:G\longrightarrow H
\]
seja um isomorfismo que preserva os lados bipartidos e o rótulo de cada aresta. Então qualquer contagem de ciclos simples de comprimento oito que classifique cada ciclo por uma função do produto dos rótulos de suas oito arestas é preservada por \(\varphi\). Em particular, são preservadas separadamente as classes de produto \(\{1,4\}\) e \(\{2,3\}\).

### Demonstração

Um isomorfismo de grafos induz uma bijeção entre os ciclos simples de comprimento oito de \(G\) e os de \(H\): aplica-se \(\varphi\) aos oito vértices do ciclo. Injetividade e sobrejetividade decorrem da existência de \(\varphi^{-1}\). A preservação de adjacência garante que a imagem continua sendo um ciclo simples de comprimento oito.

Como cada aresta mantém seu rótulo, o multiconjunto ordenado dos oito rótulos ao longo do ciclo é preservado, a menos de mudança do vértice inicial e de orientação. O produto em \(\mathbb F_5^*\) é comutativo, logo independe dessas escolhas. Portanto o produto do ciclo e sua classe em \(\{1,4\}\) ou \(\{2,3\}\) são preservados. A bijeção de ciclos restringe-se, assim, a bijeções entre as duas classes de produto, preservando suas cardinalidades. \(\square\)

### Correspondência com o algoritmo efetivamente auditado

A implementação não classifica ciclos por um produto abstrato de oito arestas sem estrutura adicional. Ela agrega pares de caminhos rotulados de comprimento três, ligados pelas duas arestas de conexão do quadrado de extremos. Para um par de caminhos, o rótulo de holonomia é calculado como
\[
h=k\,(e_{12}e_{21})^{-1}\pmod 5,
\]
em que \(k\) é o produto dos rótulos dos dois caminhos e \(e_{12},e_{21}\) são os rótulos das arestas de conexão. A seleção de caminhos e as correções por interseções removem coincidências de vértices/arestas que não pertencem à configuração simples pretendida.

Essa expressão é exatamente o produto orientado ao longo do ciclo de oito arestas formado pelos dois caminhos e pelas duas conexões (a orientação global pode inverter o produto, mas as classes \(\{1,4\}\) e \(\{2,3\}\) são fechadas por inversão em \(\mathbb F_5^*\)). Um isomorfismo que preserva lados e rótulos leva cada configuração válida a uma configuração válida, preserva \(h\), e possui inversa com a mesma propriedade. A multiplicidade de representação e a divisão final por quatro também são preservadas, pois a bijeção transporta a mesma configuração e suas representações.

Assim, o lema aplica-se à quantidade calculada pelo algoritmo, não apenas a uma contagem informal de ciclos. A auditoria direta de até 10.000 joins contra enumeração direta, implementada no código, continua sendo uma verificação computacional adicional da construção.

## Aplicação ao conjunto auditado

As Etapas 583-CU e 583-CV identificaram 26 classes exatas entre 40.709 componentes não triviais. O histograma de graus do lado-coluna distingue as 26 classes (26 assinaturas distintas). Portanto, para os 35.294 componentes que possuem os caminhos relevantes para a contagem C8, esse histograma é uma chave estrutural suficiente para agrupar os membros da mesma classe exata.

O lema acima implica, sem depender da execução numérica, que o par C8 deve ser constante em cada classe exata, desde que a definição implementada de C8 seja precisamente a contagem de ciclos simples rotulados descrita acima e que os isomorfismos de 583-CU preservem os rótulos e os lados bipartidos. A auditoria computacional AC foi preparada para verificar a implementação e detectar divergências operacionais.

## Teste computacional em andamento

- Script dedicado: `scripts/borromean_stage583czac_c8_structural_class_invariance.cpp`.
- Workflow: `.github/workflows/verify-stage583czac.yml`.
- Run: **49767682174**.
- Fonte de entrada: arquivo esparso auditado de 583-CC, SHA-256 `ee23e3e54046911524a7f18a9c228cbf11f96c408e3dd92d1d7cf178245f4215`.
- O workflow exige 26 assinaturas, uma única dupla C8 por assinatura, e cobertura de 35.294 componentes antes de publicar o artefato.

O resultado numérico permanece pendente até a conclusão e inspeção do certificado.

## Limites

O lema é uma propriedade combinatória dos grafos bipartidos com arestas rotuladas e da função de classificação dos ciclos. Não afirma que esses números sejam invariantes de isotopia do enlace de Borromeu, nem que os grafos sejam completos para classificar o sistema algébrico ou geométrico de origem.


## Cruzamento independente dos certificados AB e AA

Antes da conclusão da CI dedicada AC, foi possível verificar a afirmação por junção independente de dois certificados já homologados:

- AB: artefato `16982313324`, SHA-256 do ZIP `404b3f4c3b0895b96918249ed711ef1e267c5a28cfa8d0eed31e498bc8d3b858`; contém os 40.709 componentes e seus histogramas de graus por lado.
- AA: artefato `16982148855`, SHA-256 do ZIP `80ea71713e629967371a168c63b322e964e0234522da6387d4b0d2358e93ebd`; contém os 35.294 componentes C8-ativos, identificados por raízes operacionais, e seus pares C8.

A junção por `root` encontrou correspondência para todos os 35.294 componentes ativos, sem raiz ausente. Agrupando-os pelo histograma de graus do lado-coluna:

- há **25 assinaturas estruturais ativas**, não 26;
- as 25 assinaturas cobrem exatamente 35.294 componentes;
- cada assinatura contém exatamente um único par C8;
- aparecem 22 pares C8 distintos entre essas 25 assinaturas.

A diferença em relação às 26 assinaturas globais de AB é explicada por uma assinatura com histograma de graus-coluna `[(1,2)]), multiplicidade 5.415, cujos componentes não pertencem ao conjunto de 35.294 componentes com caminhos simples de comprimento três processados por AA. Há também, entre os componentes com caminhos, outra assinatura estrutural distinta com multiplicidade 5.415; ela aparece no censo AA com par C8 (0,0). Portanto, multiplicidades iguais não identificam assinaturas. O censo AA cobre 25 das 26 assinaturas globais, totalizando 35.294 componentes com caminhos. Desses, 14.385 têm par C8 (0,0), distribuídos por três assinaturas; os outros 20.909 têm C8 total positivo. A expressão '25 classes ativas' deve ser entendida como 25 assinaturas representadas no conjunto com caminhos, e não como 25 classes com C8 positivo. O workflow AC foi corretamente ajustado para exigir 25 assinaturas representadas e soma de 35.294 componentes. Isso não altera a classificação global de 26 classes da Etapa 583-CV.

Distribuição dos 25 grupos ativos por par: o par (0,0) ocorre em três assinaturas; (4,0) em duas; cada um dos outros 20 pares ocorre em uma assinatura. A contagem de componentes por assinatura coincide com as multiplicidades observadas no subconjunto ativo.

Este cruzamento é uma verificação independente por certificados previamente aprovados; não substitui a reprodução dedicada AC, que permanece necessária para homologar o novo pipeline. As raízes DSU são usadas apenas como chaves operacionais de junção entre esses dois artefatos, não como identificadores canônicos de classe.


### Reexecução independente do certificado AA (run 49767248284)

A reexecução AA terminou com sucesso (CI `49767248284`; job `153316687608`; artefato `16984027239`, ZIP SHA-256 `1027d9e5fc4ff1584a8c360dacc3bb680c752b9578a27ac6d8fe096cae33c682`). O JSON certificado reporta `status=passed`, 35.294 componentes C8-ativos, 188.735.227 caminhos, 41.436.748 pares de extremos distintos, 747.421.394 junções candidatas, 10.000 verificações-oráculo diretas, 629.743.355.272 decomposições válidas e total C8 157.435.838.818.

O próprio certificado AA atualizado também contém `structural_class_c8_consistency`: 25 assinaturas ativas, soma de 35.294 componentes e `distinct_C8_pairs=1` em todas as 25. Portanto, a conclusão do cruzamento AB–AA foi reproduzida por uma execução independente do censo AA, sem depender da futura execução AC. O escopo permanece o grafo bipartido rotulado derivado da matriz; não se afirma que seja invariante topológico do enlace Borromeano.

A CI dedicada AC continua em execução. Ela é uma reprodução separada do mesmo censo com validação específica de classe, não uma condição para a consistência já certificada no artefato AA atualizado; sua conclusão será registrada quando terminar.


### Precisão adicional: multiplicidade 5.415 não identifica a classe ausente

A auditoria direta dos dois JSONs confirma a identidade da assinatura ausente: histograma de graus-coluna `[(1,2)]), com 5.415 componentes em AB e zero raízes em AA. Entretanto, AA contém outra assinatura, com histograma diferente e também multiplicidade 5.415, que possui caminhos de comprimento três e par C8 `(0,0)`. Logo, a ausência deve ser estabelecida por comparação da assinatura completa e das raízes, nunca apenas pela multiplicidade.

Também é necessário distinguir:
- 40.709 componentes não triviais no universo AB;
- 35.294 componentes com caminhos simples de comprimento três no universo AA;
- 14.385 desses 35.294 com par C8 `(0,0)`;
- 20.909 com C8 total positivo.

Assim, “25 assinaturas ativas” no teste AC significa 25 assinaturas estruturais com pelo menos um componente no conjunto AA; não significa que cada uma tenha C8 positivo.


## Perfil dos pares C8 por assinatura estrutural

A leitura direta do certificado AA independente (`16984027239`) permite detalhar a distribuição das 25 assinaturas representadas:

- 22 pares ordenados distintos `(C8_{1,4}, C8_{2,3})`;
- o par `(0,0)` aparece em três assinaturas e soma 14.385 componentes;
- o par `(4,0)` aparece em duas assinaturas e soma 3.990 componentes;
- os outros 20 pares distintos aparecem uma vez cada;
- 20.909 componentes pertencem a assinaturas com C8 positivo.

As 20 assinaturas com pares não nulos exclusivos incluem tanto pares com segunda coordenada zero quanto pares com ambas as coordenadas positivas. Em todo o certificado, `C8_{2,3}` não domina `C8_{1,4}`; isso é uma observação deste censo, não um teorema geral.

O perfil também revela dois níveis de repetição: uma mesma assinatura pode ter grande multiplicidade de componentes, e diferentes assinaturas podem compartilhar o mesmo par C8. Portanto, o par C8 não classifica sozinho as assinaturas estruturais; sua constância dentro de cada assinatura não implica injetividade entre assinaturas.


## Etapa complementar — dominância coordenada e dependência do tamanho

A partir da junção independente entre AA (25 assinaturas com caminhos) e AB (invariantes de componentes), foi verificada a seguinte propriedade finita:

[
C8_{1,4}ge C8_{2,3}
]

em todas as 25 assinaturas. A igualdade ocorre exatamente nas três assinaturas com par ((0,0)), que somam 14.385 componentes. Nas outras 22? **Correção de contagem:** há 22 assinaturas com par não nulo? A distribuição tem 25 assinaturas, três nulas, portanto 22 não nulas; em todas elas a desigualdade é estrita. Essas 22 assinaturas somam 20.909 componentes. Nenhuma assinatura apresentou (C8_{1,4}<C8_{2,3}).

A relação não é uma simples consequência de o primeiro contador ser sempre positivo: o resultado é uma observação exata do censo e da convenção de classes ({1,4}), ({2,3}). Não foi demonstrado um argumento combinatório geral que imponha essa dominância para qualquer grafo admissível.

Também foi explorada a associação entre (C8) e os tamanhos (número de linhas, colunas e arestas) dos componentes. Os componentes de uma mesma assinatura têm os mesmos tamanhos e o mesmo histograma de coeficientes, mas os valores C8 não obedecem a uma proporcionalidade simples com o quadrado do número de arestas: as razões (C8_{1,4}/E^2) variam amplamente entre assinaturas. Assim, não se registra uma lei de escala sem prova adicional.

A estrutura observada fica resumida em três níveis:
1. a assinatura por histograma de graus-coluna é constante na classe exata identificada no censo anterior;
2. o par C8 é constante em cada uma das 25 assinaturas representadas;
3. o mapa assinatura (	o) par C8 não é injetivo: há três assinaturas com ((0,0)) e duas com ((4,0)).

**Escopo:** conclusões empíricas exatas para este conjunto finito de componentes, não invariantes topológicos do enlace de Borromeu nem teoremas universais sobre grafos bipartidos rotulados.


## Lema algébrico — classes C8 como caráter quadrático em F5

A partição dos produtos de holonomia não é arbitrária. Em (mathbb F_5^	imes), os quadrados não nulos são exatamente ({1,4}), enquanto os não quadrados são ({2,3}). Seja (chi:mathbb F_5^	imes	o{+1,-1}) o caráter quadrático de Legendre, com (chi(1)=chi(4)=+1) e (chi(2)=chi(3)=-1).

Para cada configuração válida de dois caminhos de comprimento três conectados por duas arestas, o código calcula
[
h=k(e_{12}e_{21})^{-1}inmathbb F_5^	imes,
]
onde (k) é o produto dos rótulos dos dois caminhos e (e_{12},e_{21}) são os rótulos das arestas de conexão. Logo,
[
chi(h)=chi(k)chi(e_{12}e_{21}),
]
pois (chi(x^{-1})=chi(x)) para (chi(x)in{pm1}).

Assim, cada decomposição válida contribui (+1) à diferença entre os contadores quando (hin{1,4}), e (-1) quando (hin{2,3}). Com a normalização por quatro usada na contagem de ciclos simples,
[
C8_{1,4}-C8_{2,3}
=rac14sum_{	ext{decomposições válidas}}chi!left(k(e_{12}e_{21})^{-1}ight).
]

A fórmula é uma identidade exata para a convenção algorítmica auditada. Ela reduz a dominância observada a um saldo de caráter quadrático. Entretanto, não prova que esse saldo seja sempre não negativo: isso exigiria uma involução, emparelhamento ou argumento de positividade que controle as contribuições negativas. A dominância observada nas 35.294 componentes com caminhos permanece, portanto, um resultado finito do censo, não um teorema universal.


## Obstrução a uma involução simples — simetrias diédricas

Considere um ciclo orientado (C=(v_0,v_1,ldots,v_7,v_0)), com rótulos não nulos em (mathbb F_5), e holonomia (h(C)) definida pelo produto orientado dos rótulos (com inversão quando a aresta é percorrida contra sua orientação de referência).

- Uma rotação cíclica apenas muda o ponto inicial da escrita do ciclo; (h(C)) permanece igual.
- A reversão da orientação substitui (h(C)) por (h(C)^{-1}).
- Como (chi(h)in{pm1}), vale (chi(h^{-1})=chi(h)).

Portanto, as simetrias diédricas naturais do ciclo preservam o sinal do caráter quadrático. Elas não fornecem a involução sinal-reversora necessária para provar (C8_{1,4}-C8_{2,3}ge0).

Esta é uma obstrução apenas à estratégia ingênua baseada em rotação/reversão do mesmo ciclo; não exclui uma involução mais rica no espaço das decomposições (que poderia trocar caminhos, pontos de conexão ou configurações distintas). A próxima busca deve estudar operações entre decomposições distintas e verificar se preservam admissibilidade, multiplicidade e correção de interseções.


## Execução AC concluída — certificado inspecionado

A execução GitHub Actions `49768698463` terminou com sucesso. Job `153321612483`; artefato `16983948438`.

Verificação do artefato baixado:
- SHA-256 do ZIP: `219e8a71957b06802b22c3d0866ed6b36674a3db9ecd0dc25d3d00bb4d734b04`, igual ao digest publicado pelo GitHub.
- JSON: `status=passed`, 35.294 componentes com caminhos; 188.735.227 caminhos simples de comprimento três; 41.436.748 pares de extremos; 747.421.394 junções candidatas; 10.000 verificações por oráculo direto.
- 629.743.355.272 decomposições válidas; 157.435.838.818 ciclos C8 ponderados.
- Totais: (C8_{1,4}=98.306.121.241), (C8_{2,3}=59.129.717.577).
- 25 assinaturas estruturais, 25 entradas; cada uma tem exatamente um par C8; multiplicidades somam 35.294.

Recomputação independente sobre o JSON:
- 22 pares C8 distintos;
- 14.385 componentes no par (0,0);
- 20.909 componentes com (C8_{1,4}>C8_{2,3});
- zero componentes com (C8_{2,3}>C8_{1,4});
- zero discrepâncias na constância do par dentro das 25 assinaturas.

Isto homologa a reprodução computacional AC para o conjunto de entrada e a implementação versionada. Não homologa uma prova universal da dominância, nem transforma as contagens em invariantes topológicos do enlace.


## Contraexemplo mínimo à dominância universal em grafos rotulados

A busca por positividade deve respeitar o domínio do enunciado. Para grafos bipartidos rotulados arbitrários, a desigualdade (C8_{1,4}ge C8_{2,3}) é falsa.

Considere o ciclo bipartido simples de oito vértices (C_8), sem outras arestas, com sete rótulos iguais a (1inmathbb F_5^	imes) e o oitavo igual a (2). Seu único ciclo simples de comprimento oito tem produto orientado (h=2), portanto (chi(h)=-1). Logo, nesta convenção:
[
C8_{1,4}=0,qquad C8_{2,3}=1.
]
Assim, (C8_{1,4}-C8_{2,3}=-1).

Este contraexemplo prova que não existe teorema universal de dominância para todos os grafos bipartidos com rótulos arbitrários em (mathbb F_5^	imes). Qualquer demonstração para o conjunto do estudo precisa usar hipóteses adicionais específicas da matriz de entrada, das equações de CC ou da construção que gera os componentes. A investigação de uma involução geral foi, portanto, redirecionada: procurar estrutura especial da matriz, não simetria diédrica do ciclo isolado.

**Nota de rigor:** o contraexemplo é uma construção matemática explícita; não altera os resultados computacionais já certificados para os 35.294 componentes da matriz fornecida.



### Segunda reprodução independente AC — run 49770146782

A segunda execução AC terminou com sucesso: run `49770146782`, job `153326545464`, artefato `16985256725`. O ZIP tem SHA-256 `e4eb3577bab40b80ec409e7caabb7accb21516eefecde720bab0c425267f6e9d`. O JSON foi baixado e comparado com o certificado da primeira execução; todos os campos substantivos coincidem, excluídos apenas `elapsed_ms` e `peak_rss_KiB`. Reproduzem-se os 35.294 componentes com caminhos, 25 assinaturas ativas, 22 pares C8 distintos e constância do par dentro de cada assinatura. Assim, a reprodução AC independente fica homologada. A conclusão continua restrita à matriz bipartida rotulada, não sendo um invariante topológico do enlace.
