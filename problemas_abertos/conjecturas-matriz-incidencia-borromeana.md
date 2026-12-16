# Conjecturas sobre a matriz de incidência CC e seus componentes

**Data de formulação:** 16/12/2026  
**Origem:** síntese das Etapas 583-CP a 583-CZ.3-AE.  
**Estado:** conjecturas de trabalho; nenhuma alegação de originalidade ou prioridade.

## Convenções e universo

Seja \(A\) a matriz esparsa sobre \(\mathbb F_5\) exportada na Etapa 583-CC. Seu grafo bipartido de incidência rotulado tem vértices-linha e vértices-coluna; cada coeficiente não nulo é uma aresta com o respectivo rótulo em \(\mathbb F_5^\times\). Denote por \(\mathcal C\) o conjunto dos 40.709 componentes não triviais.

Para \(C\in\mathcal C\), escreva:
- \(A_C\) para a submatriz correspondente;
- \(\rho_s(C)\) para o posto estrutural, isto é, o tamanho do emparelhamento bipartido máximo;
- \(\rho_5(C)=\operatorname{rank}_{\mathbb F_5}(A_C)\);
- \(d(C)=\rho_s(C)-\rho_5(C)\);
- \(C_{14}(C)\) e \(C_{23}(C)\) para os contadores de ciclos simples C8 cuja holonomia pertence, respectivamente, a \(\{1,4\}\) e \(\{2,3\}\). Para componentes sem configurações C8 admissíveis, ambos os contadores são definidos como zero.

Todas as conjecturas abaixo dizem respeito à construção CC e à sua proveniência algébrica. Não são enunciados sobre todos os grafos rotulados nem, sem uma ponte adicional, sobre isotopia de enlaces.

## Conjectura 1 — ação de ordem 35 por trás das oito coortes repetidas

**Enunciado.** Existem oito famílias \(\mathcal F_1,\ldots,\mathcal F_8\subset\mathcal C\), cada uma com 35 componentes, e uma transformação \(\sigma\) de ordem 35 nos índices originais de blocos/coordenadas do sistema CC, preservando operador, filtragem e proveniência dos coeficientes, tal que \(\sigma\) atua livre e transitivamente em cada \(\mathcal F_j\). Em particular, cada família seria a órbita de um componente-modelo sob uma simetria cíclica de origem, não apenas uma coleção de cópias abstratamente isomorfas.

**Evidência observada.**
- A classificação 583-CU/583-CV encontrou 26 classes exatas de grafos bipartidos rotulados.
- Oito dessas classes têm multiplicidade exatamente 35.
- Cada membro das coortes repetidas é isomorfo ao representante preservando as duas partes bipartidas e todos os rótulos em \(\mathbb F_5\).
- Os oito perfis têm déficits algébricos, respectivamente, \(69,87,87,92,92,92,105\), isto é, oito ocorrências de perfil com a lista de valores \(69\), três \(87\), três \(92\) e um \(105\).

**O que a refutaria.** A conjectura é refutada se uma reconstrução dos índices originais mostrar que não existe permutação de ordem 35 que preserve simultaneamente as matrizes \(X,Y\), os blocos de filtragem, o operador e a proveniência termo a termo, ou se a ação induzida não for livre e transitiva em alguma das oito famílias. Uma permutação arbitrária dos componentes abstratos do grafo não conta como evidência: a ação deve vir dos índices matemáticos originais.

**Teste decisivo.** Recuperar, para cada aresta, os índices \((G,T,S,t,s,A,B,a,b)\) e a contribuição de cada um dos dois termos da equação CC; procurar uma transformação cíclica nos índices-fonte; verificar simbolicamente sua ordem, preservação das equações e ação nas oito coortes.

**Confronto com a literatura.** Kotelskiy–Watson–Zibrowius (KWZ) desenvolvem invariantes de multicurvas imersas para tangles de quatro pontas e restrições geométricas/lineares dessas curvas; Lewark–Zibrowius usam essa tecnologia em fórmulas de invariantes de Rasmussen para certos satélites. Nas fontes consultadas, não foi localizado um resultado que classifique componentes de uma matriz CC sobre \(\mathbb F_5\) por 26 tipos nem que explique coortes de multiplicidade 35 por uma ação cíclica nos índices-fonte. Essa comparação não é uma revisão exaustiva da literatura.

## Conjectura 2 — positividade do caráter quadrático para componentes de origem CC

**Enunciado.** Para todo componente \(C\in\mathcal C\),
\[
D(C):=C_{14}(C)-C_{23}(C)\geq 0.
\]
Equivalentemente, a soma do caráter quadrático de Legendre dos produtos de holonomia, tomada sobre as decomposições válidas e com a normalização por quatro do algoritmo auditado, é não negativa em cada componente CC.

**Evidência observada.**
- O censo exato encontrou 35.294 componentes com caminhos relevantes para C8.
- Em 20.909 componentes, \(C_{14}>C_{23}\); em nenhum, \(C_{23}>C_{14}\).
- Os outros 14.385 componentes têm par \((0,0)\).
- Os totais são \(C_{14}=98.306.121.241\) e \(C_{23}=59.129.717.577\), diferença \(39.176.403.664\).
- A correlação de Pearson entre as duas contagens é aproximadamente \(0,999987525\). A correlação é descritiva e não implica causalidade nem demonstra a desigualdade.
- A identidade de caráter quadrático e a constância do par C8 por assinatura estrutural foram verificadas. A reprodução AC independente confirmou os mesmos campos substantivos.

**Limite já demonstrado.** A desigualdade é falsa para grafos bipartidos com rótulos arbitrários em \(\mathbb F_5^\times\): um ciclo C8 isolado com sete rótulos 1 e um rótulo 2 tem \(C_{14}=0\), \(C_{23}=1\). Logo, qualquer prova deve usar a proveniência especial dos coeficientes CC, não apenas bipartição e rótulos não nulos.

**O que a refutaria.** Um único componente de outra instância admissível da mesma construção CC com \(D(C)<0\) refuta a conjectura. Também a refutaria um certificado verificável de sinal negativo para um componente omitido do universo declarado. O ciclo arbitrariamente rotulado acima não a refuta, pois não satisfaz as hipóteses de proveniência CC.

**Teste decisivo.** Separar cada aresta em contribuição do termo esquerdo, contribuição do termo direito ou soma dos dois; acompanhar essa proveniência nos ciclos/decomposições válidas; procurar uma involução ou identidade de caráter que emparelhe as contribuições negativas com contribuições positivas, preservando admissibilidade, multiplicidade e correção de interseções.

**Confronto com a literatura.** KWZ estudam multicurvas, colagem de tangles, thinness e invariantes de Floer/Khovanov; Lewark–Zibrowius estudam invariantes de Rasmussen e operações satélite. Não foi localizado nesses trabalhos um teorema de positividade para o caráter quadrático de holonomias C8 de matrizes CC sobre \(\mathbb F_5\). Isso não exclui resultados relacionados em literatura não examinada.

## Conjectura 3 — núcleo comum de déficit nos quatro componentes macroscópicos

**Enunciado exploratório.** Os quatro componentes de maior déficit não são quatro fenômenos independentes: os três componentes com \(d(C)=2.686\) e o componente com \(d(C)=2.991\) compartilham, após uma identificação que preserve a proveniência CC, um mecanismo comum de perda de posto de dimensão 2.686; o quarto componente contém, além desse mecanismo comum, uma contribuição residual de dimensão 305.

A expressão “mecanismo de perda de posto” ainda precisa receber uma realização canônica em termos de certificados de dependência/minores máximos. A conjectura não afirma que exista já um subespaço canônico de dimensão \(d(C)\); \(d(C)\) é, no estado atual, a diferença entre posto estrutural e posto algébrico.

**Evidência observada.**
- Os quatro maiores déficits são \(2.991,2.686,2.686,2.686\).
- A diferença é \(2.991-2.686=305\).
- Os quatro blocos são componentes singleton na classificação de 26 perfis, portanto não são cópias isomorfas completas entre si.
- Os três blocos com déficit 2.686 têm nulidade estrutural 299; o bloco com déficit 2.991 tem nulidade estrutural 4.211. Isso alerta que qualquer “núcleo comum” não pode ser inferido apenas pela igualdade dos déficits.

**O que a refutaria.** A conjectura é refutada se certificados exatos de perda de posto, construídos de modo natural e compatível com a proveniência CC, não admitirem identificações que transportem um mecanismo comum de dimensão 2.686 entre os quatro componentes, ou se a diferença residual de 305 não puder ser isolada no componente de déficit 2.991.

**Teste decisivo.** Construir certificados de posto por menores e dependências sobre \(\mathbb F_5\), com suporte mínimo e proveniência dos termos CC; comparar os quatro componentes após normalização dos índices; testar se os certificados admitem um núcleo comum de 2.686 direções e uma extensão de 305. Se a noção de certificado não for canônica sob permutações admissíveis, reformular ou abandonar a conjectura.

**Confronto com a literatura.** Os trabalhos de KWZ e Lewark–Zibrowius citados na síntese tratam de invariantes de tangles e de satélites, não de decomposição de déficits entre postos estrutural e algébrico de matrizes esparsas sobre corpos finitos. Não foi localizada uma correspondência direta. A conjectura é, por isso, uma hipótese interna sugerida por uma coincidência numérica forte, mas ainda frágil do ponto de vista estrutural.

## Classificação finita já estabelecida — não confundir com conjectura

Para a matriz CC fixa e auditada, a classificação de 40.709 componentes em 26 classes exatas não é uma conjectura: é um resultado computacional certificado por isomorfismos rotulados nas 22 coortes repetidas e por fingerprints invariantes distintos nas quatro classes singleton. O histograma de graus do lado-coluna distingue as 26 classes nesta instância. A conjectura 1 trata da explicação da multiplicidade 35 pela simetria dos índices-fonte, não da existência das 26 classes já verificadas.

## Critério para promover ou abandonar as conjecturas

- **Promover a teorema:** apresentar prova matemática que use explicitamente todas as hipóteses e seja independente do censo numérico.
- **Promover a resultado computacional robusto:** fornecer certificado verificável, entrada identificada por hash, implementação versionada e reprodução independente.
- **Refutar:** publicar um contraexemplo que satisfaça integralmente as hipóteses do enunciado.
- **Abandonar/reformular:** se os testes de proveniência não encontrarem a estrutura postulada, registrar o fracasso e reduzir o enunciado, sem proteger a conjectura por hipóteses ad hoc.

Nenhuma das três conjecturas recebe aqui rótulo de inédita ou aberta na literatura. A busca bibliográfica feita é direcionada, não exaustiva.
