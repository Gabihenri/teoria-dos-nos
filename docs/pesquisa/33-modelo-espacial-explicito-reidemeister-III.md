# 33. Modelo espacial explícito para o movimento de Reidemeister III

**Estado:** lema local demonstrado por uma isotopia ambiente explícita em \(\mathbb R^3\); verificador racional aprovado em CI. A identificação ponto a ponto com as poligonais ilustrativas do SVG TN-V-008 não é afirmada.

## 33.1. Três fios espaciais

Considere os três fios parametrizados por \(x\in\mathbb R\), com parâmetro temporal \(t\in[-1,1]\):

\[
 A(x)=(x,0,1),\qquad
 B(x)=(x,x,0),\qquad
 C_t(x)=(x,-x+t,-1).
\]

As alturas são distintas e constantes: \(z_A=1\), \(z_B=0\) e \(z_C=-1\). Portanto, os três fios são disjuntos em \(\mathbb R^3\) para todo \(t\). Cada fio é uma imersão própria e regular; como a primeira coordenada é \(x\), cada parametrização é injetiva.

## 33.2. Isotopia ambiente explícita

Defina
\[
 f(z)=\frac{z(z-1)}2,\qquad
 F_t(x,y,z)=\bigl(x,\ y+t f(z),\ z\bigr).
\]

Temos \(f(1)=0\), \(f(0)=0\) e \(f(-1)=1\). Logo:
- \(F_t(A(x))=A(x)\);
- \(F_t(B(x))=B(x)\);
- \(F_t(C_0(x))=C_t(x)\).

Além disso, para cada \(t\), a aplicação é um difeomorfismo global, com inversa explícita
\[
 F_t^{-1}(x,y,z)=\bigl(x,\ y-t f(z),\ z\bigr).
\]
A dependência em \(t\) é suave e \(F_0=\mathrm{id}\). Assim \((F_t)_{t\in[-1,1]}\) é uma isotopia ambiente explícita de \(\mathbb R^3\), não apenas uma família de configurações sem colisão.

## 33.3. Projeções e cruzamentos

Na projeção \(\pi(x,y,z)=(x,y)\), os traços são
\[
 a(x)=0,\qquad b(x)=x,\qquad c_t(x)=-x+t.
\]
As abscissas dos cruzamentos são obtidas exatamente:
\[
 x_{AB}=0,\qquad x_{AC}=t,\qquad x_{BC}=t/2.
\]

Para \(t<0\), a ordem ao longo da coordenada \(x\) é
\[
 AC < BC < AB.
\]
Para \(t>0\), a ordem é
\[
 AB < BC < AC.
\]
Portanto, a ordem se inverte ao atravessar \(t=0\), como no movimento III.

Em \(t=0\), os três traços projetados passam por \((0,0)\). No espaço, porém, os pontos são
\[
 (0,0,1),\quad(0,0,0),\quad(0,0,-1),
\]
que são distintos. O ponto triplo é uma singularidade da projeção, não uma colisão dos fios espaciais.

## 33.4. Relação com o diagrama TN-V-008

O modelo fornece uma realização espacial normal-form do evento de Reidemeister III e uma isotopia ambiente que o executa. A ordem de alturas \(A>B>C\) corresponde à convenção de sobrepassagem usada na figura. Contudo, o SVG atual é uma ilustração poligonal com coordenadas próprias; não foi demonstrado que seus seis caminhos sejam exatamente as projeções dos fios parametrizados acima sob uma única mudança de coordenadas. A equivalência entre a figura e este modelo normal-form deve ser documentada por uma construção de interpolação/correspondência antes de se declarar que o verificador do SVG certifica a isotopia espacial desenhada.

## 33.5. Versão com suporte compacto e fronteira fixa

Escolha uma função suave \(\theta:\mathbb R\to[0,1]\), com \(\theta(s)=0\) para \(s\leq0\) e \(\theta(s)=1\) para \(s\geq1\). Defina
\[
\eta(x)=1-\theta\left(\frac{x^2-1/4}{2}\right),\quad
\rho(y)=1-\theta\left(\frac{y^2-1}{3}\right),\quad
\zeta(z)=1-\theta\left(\frac{z^2-1}{3}\right).
\]
Assim, \(\eta=1\) para \(|x|\leq1/2\) e \(\eta=0\) para \(|x|\geq3/2\); \(\rho=1\) para \(|y|\leq1\) e \(\rho=0\) para \(|y|\geq2\); \(\zeta=1\) para \(|z|\leq1\) e \(\zeta=0\) para \(|z|\geq2\).

Considere o campo vetorial suave
\[
V(x,y,z)=\eta(x)\rho(y)\zeta(z)f(z)\,\partial_y,
\qquad f(z)=\frac{z(z-1)}2.
\]
Seu suporte está contido no bloco compacto
\[
K=[-3/2,3/2]\times[-2,2]\times[-2,2].
\]
O campo se anula numa vizinhança da fronteira de K; seu fluxo, portanto, fixa essa fronteira ponto a ponto e é a identidade fora de K.

Para \(|x|\leq1/2\) e \(|t|\leq1/4\), os três fios permanecem nas regiões onde os cortes valem 1: A tem \(y=0,z=1\); B tem \(|y|=|x|\leq1/2,z=0\); e C tem \(y=-x+t\), logo \(|y|\leq3/4,z=-1\). Nessas regiões, o campo reduz-se a \(f(z)\partial_y\). Como \(f(1)=f(0)=0\) e \(f(-1)=1\), o fluxo fixa A e B e envia exatamente \(C_0(x)\) para \(C_t(x)\).

Como V é suave e compacto-suportado, seu fluxo existe para todo t limitado e cada mapa é um difeomorfismo. A inversa é o fluxo no tempo \(-t\). Isso demonstra uma isotopia ambiente compactamente suportada, relativa à fronteira de K, que realiza o movimento III no sub-tangle central \(|x|\leq1/2\), \(|t|\leq1/4\).

## 33.6. Limites e próximos passos

1. A isotopia compactamente suportada foi demonstrada para o modelo normal-form no sub-tangle central e fixa a fronteira do bloco K.
2. A correspondência por uma isotopia planar parametrizada entre o modelo normal-form e os seis caminhos poligonais específicos do SVG TN-V-008 ainda não foi demonstrada.
3. O verificador computacional confere as identidades racionais e as regiões de corte; a existência suave do fluxo e sua propriedade de fixar a fronteira são justificadas analiticamente.
4. O resultado não prova os movimentos I e II nem resolve a colagem C15 ou \(Wh(C15)\).

## 33.7. Verificação reproduzível

O script `verificadores/reidemeister_III_spatial_isotopy.py` usa aritmética racional exata para conferir as abscissas dos três cruzamentos, a inversão da ordem, os três níveis de altura, as regiões planas das funções de corte e o fluxo exato nos fios centrais. A existência e a fixação da fronteira decorrem da construção do campo suave compacto-suportado. A identidade de isotopia e a inversa são apresentadas simbolicamente acima; o script verifica as consequências algébricas finitas necessárias à auditoria.

Workflow: `.github/workflows/reidemeister-iii-spatial-isotopy.yml` — CI normal-form **53179215034** e CI compactamente suportada **53180242000**, ambas com sucesso.


## 33.8. Correspondência combinatória com a figura TN-V-008

A auditoria exata AH.859 compara a forma normal de 33.1–33.3 com os caminhos poligonais do SVG TN-V-008, após o transporte PL para o disco comum. Na forma normal, \(x_{AB}=0\), \(x_{AC}=t\) e \(x_{BC}=t/2\). A leitura dos caminhos SVG, com deduplicação de incidências em vértices, dá:

- **SVG Before:** A percorre AB antes de AC; B percorre AB antes de BC; C percorre BC antes de AC. Isso coincide com a forma normal em \(t=+1/4\).
- **SVG After:** A percorre AC antes de AB; B percorre BC antes de AB; C percorre AC antes de BC. Isso coincide com a forma normal em \(t=-1/4\).
- Em ambos, os dados de altura são A sobre B e C, e B sobre C.

Portanto, a sequência temporal gráfica do SVG é inversa ao sentido crescente do parâmetro \(t\) escolhido em 33.1–33.3. A diferença é apenas de orientação do parâmetro na comparação combinatória; os rótulos dos fios e a informação over/under coincidem.

A CI AH.859 (`53196999467`) verifica essas ordens por aritmética racional exata. A conclusão estabelece a mesma classe combinatória de diagramas e o mesmo padrão de sobrepassagem. **Não** constrói uma conjugação ambiente ponto a ponto entre as duas realizações, nem um mapa específico de fronteira fixa que transporte a parametrização normal-form para cada poligonal do SVG. A isotopia ambiente da candidata PL é a conclusão independente da AH.858; a isotopia do modelo normal-form é a construção analítica de 33.2 e 33.5.


## 33.9. AH.862 — certificação exata do evento triplo da projeção

A AH.862 verifica simbolicamente as abscissas dos cruzamentos projetados:
\[
x_{AB}=0,\qquad x_{AC}=t,\qquad x_{BC}=t/2.
\]
Para (t\ne0), os três valores são distintos; em (t=0), todos coincidem em (x=0), e os três traços projetados passam por ((0,0)). No espaço, os pontos correspondentes são ((0,0,1)), ((0,0,0)) e ((0,0,-1)), que são distintos. Portanto, o ponto triplo é um evento da projeção, não uma interseção espacial dos fios.

A CI AH.862 (`53197831267`) também verifica a transformação (F_t(x,y,z)=(x,y+t z(z-1)/2,z)): seu jacobiano tem determinante 1, a inversa é explícita, A e B são fixados e (C_0) é levado exatamente a (C_t). Isso complementa a demonstração analítica de 33.2 com um certificado simbólico reproduzível.

**Escopo:** a conclusão é do modelo normal-form deste capítulo. Não identifica ponto a ponto o modelo com as seis poligonais SVG TN-V-008; a AH.861 já mostrou por que uma equivalência planar rotulada não é a ponte correta.


## 33.10. AH.863 — reparametrizações PL individuais dos fios

A AH.863 calcula os parâmetros exatos dos cruzamentos nas poligonais transportadas ao disco comum e os associa aos parâmetros (x) da forma normal. Para cada fio e em cada painel, inclui os dois extremos marcados e os dois cruzamentos rotulados. A interpolação linear por partes entre esses nós tem inclinações estritamente positivas.

No painel Before, os nós-alvo ao longo de A, B e C são, respectivamente, ((-1/2,0,1/4,1/2)), ((-1/2,0,1/8,1/2)) e ((-1/2,1/8,1/4,1/2)). No painel After, são ((-1/2,-1/4,0,1/2)), ((-1/2,-1/8,0,1/2)) e ((-1/2,-1/4,-1/8,1/2)).

CI AH.863 (`53198033894`): **success**. As seis reparametrizações PL foram verificadas com aritmética racional exata. Assim, cada arco individual tem uma parametrização crescente compatível com os extremos e eventos rotulados da forma normal.

**Limite:** as reparametrizações são construídas separadamente para cada arco e para cada painel. Não fornecem um único homeomorfismo planar que transporte os três fios simultaneamente, nem uma conjugação ambiente ponto a ponto entre as realizações. A obstrução global da AH.861 permanece.


## 33.11. Retificação de fronteira — AH.866

A transformação (F_t(x,y,z)=(x,y+t z(z-1)/2,z)) fixa A e B, mas, na versão compacta (x\in[-1/2,1/2]), desloca os dois extremos de C por ((0,t,0)). CI AH.866 (`53198725567`) confirma essa conta exatamente. Assim, a transformação fornece isotopia ambiente da configuração não marcada, mas **não** uma isotopia relativa aos seis extremos marcados. Uma correção de fronteira adicional seria necessária para obter essa conclusão no modelo compacto. A isotopia relativa aos extremos da AH.858 pertence à candidata PL específica e permanece logicamente separada.


## 33.12. AH.867 — forma normal com fronteira marcada fixa

A ressalva da AH.866 é resolvida para uma nova família, modificando o cisalhamento por um fator que se anula nos extremos horizontais:
\[
\widetilde F_t(x,y,z)=\left(x,y+t(1-4x^2)\frac{z(z-1)}2,z\right).
\]
O fator (1-4x^2) zera em (x=\pm1/2), enquanto (z(z-1)/2) zera nos níveis de A e B. Logo, os seis extremos marcados permanecem fixos. A transformação tem jacobiano 1 e inversa obtida subtraindo o mesmo termo; portanto, fornece uma isotopia ambiente da nova família relativa aos seis extremos.

O fio C passa a ser (C_t(x)=(x,-x+t(1-4x^2),-1)). Os cruzamentos projetados são (x_{AB}=0), (x_{AC}) raiz de (x=t(1-4x^2)) e (x_{BC}) raiz de (2x=t(1-4x^2)). CI AH.867 (`53199263544`) verificou exatamente, para (t=\pm1/4), as raízes interiores (x_{AC}=\pm(\sqrt2-1)/2) com sinal de t e (x_{BC}=\pm(\sqrt5-2)/2) com sinal de t, além da fixação dos seis extremos.

**Limite:** esta é uma forma normal corrigida, diferente da família linear anterior. Não está identificada ponto a ponto com as poligonais do SVG TN-V-008 nem com a candidata PL da AH.858. A etapa verifica os dois valores (t=\pm1/4), não uma classificação completa de todos os eventos para todo (t\in[-1/4,1/4]).


## 33.13. AH.868 — censo completo dos cruzamentos no intervalo

Na família corrigida da AH.867, os eventos AC e BC são equivalentes às equações (t=f_1(x)=x/(1-4x^2)) e (t=f_2(x)=2x/(1-4x^2)). Em ((-1/2,1/2)), ambas as funções têm derivada estritamente positiva e limites (-\infty,+\infty) nos extremos. Portanto, cada par tem exatamente um cruzamento projetado para todo (t\in[-1/4,1/4]). O par AB cruza uma única vez em (x=0).

Como (f_2=2f_1), a ordem dos eventos é (x_{AC}<x_{BC}<0) para (t<0), e (0<x_{BC}<x_{AC}) para (t>0). Em (t=0), os três cruzamentos coincidem na origem da projeção, formando um único ponto triplo projetado. As diferenças de inclinação são não nulas em cada par, inclusive no evento triplo, cujas três retas têm inclinações distintas. Os níveis espaciais (z_A=1,z_B=0,z_C=-1) mantêm os fios disjuntos no espaço.

CI AH.868 (`53199919302`): **success**. O certificado cobre todo o intervalo por monotonicidade e limites, não por amostragem finita. A transformação ambiente da AH.867 permanece relativa aos seis extremos e tem jacobiano 1.

**Limite:** resultado estabelecido para a família corrigida. A identificação dessa família com o SVG TN-V-008 e com a candidata PL da AH.858 continua em aberto.


## 33.14. AH.869 — sinais orientados dos cruzamentos

A AH.869 complementa a correspondência combinatória da AH.859 com os sinais orientados dos cruzamentos. Orientando cada fio do extremo marcado esquerdo para o direito e fixando a ordem dos pares AB, AC e BC, calcula-se o sinal de (\det(v_a,v_b)) a partir dos vetores tangentes projetados.

Nos dois painéis, SVG e forma normal corrigida têm os mesmos sinais:
- AB: (+1);
- AC: (-1);
- BC: (-1).

A auditoria dos caminhos poligonais testa os germes de entrada e saída nos cruzamentos que caem em vértices e exige que o sinal seja não nulo e independente da escolha do segmento incidente. A hierarquia de alturas também coincide: A>B>C. CI AH.869 (`53200252729`): **success**.

Com AH.859 (ordem dos eventos e sobrepassagem) e AH.868 (ordem durante todo o movimento da forma normal corrigida), a AH.869 estabelece concordância combinatória orientada dos dois diagramas extremos. **Não** constrói uma conjugação ambiente ponto a ponto nem uma isotopia entre o SVG e a família corrigida. A ponte geométrica continua sendo uma questão separada.


## 33.15. AH.870 — assinatura orientada consolidada dos diagramas extremos

A AH.870 reúne em um único verificador os dados exatos de ordem dos cruzamentos, sinais orientados e hierarquia de alturas para os dois painéis. No Before, a ordem ao longo dos fios é A: AB–AC, B: AB–BC, C: BC–AC; no After, A: AC–AB, B: BC–AB, C: AC–BC. Os sinais dos pares AB, AC e BC são, em ambos os painéis, respectivamente (+1,-1,-1). A ordem dos eventos se inverte em cada fio.

A CI AH.870 (`53200482435`) passou. O verificador reexecuta as comparações exatas do SVG transportado ao disco comum com a forma normal corrigida, em vez de apenas copiar os resultados das etapas anteriores.

**Escopo:** assinatura combinatória orientada dos diagramas extremos. Não afirma homeomorfismo planar que preserve os cruzamentos rotulados, nem conjugação ambiente ponto a ponto. A isotopia ambiente relativa aos seis extremos da candidata PL explícita continua sendo o resultado independente da AH.858.


## 33.16. AH.871 — equivalências PL individuais dos três fios

A AH.871 constrói uma correspondência PL explícita entre cada fio poligonal transportado do SVG e o fio correspondente da forma normal corrigida. Em cada componente, são preservados quatro marcos ordenados: extremo inicial, dois cruzamentos rotulados e extremo final. Os parâmetros de origem são calculados exatamente a partir das interseções de segmentos; os marcos-alvo são os quatro vértices da poligonal correspondente.

A aplicação entre intervalos é linear em cada um dos três subintervalos. CI AH.871 (`53200695244`) verificou que todas as inclinações são estritamente positivas nos seis casos (três fios em cada um dos dois painéis). Assim, cada componente admite um homeomorfismo PL crescente que preserva orientação, extremos e cruzamentos rotulados.

**Limite:** as aplicações são construídas componente a componente. Não foi demonstrado que se estendam conjuntamente a um único homeomorfismo ambiente da 3-bola ou que sejam compatíveis com uma triangulação ambiente comum. Não se conclui conjugação ambiente global.


## 33.17. AH.872 — compatibilidade dos extremos e das cartas coordenadas

A AH.872 mostra que os seis extremos mantêm seus rótulos e pareamentos, mas não coincidem literalmente em coordenadas entre a carta do SVG transportado e a carta normalizada da forma normal corrigida. No SVG transportado, os extremos são A: ((-50,87)\to(17,-98)), B: ((-77,64)\to(100,0)), C: ((-17,98)\to(-77,-64)). Na forma normal, são A: ((-1/2,0)\to(1/2,0)), B: ((-1/2,-1/2)\to(1/2,1/2)), C: ((-1/2,1/2)\to(1/2,-1/2)).

CI AH.872 (`53200945349`): **success**. A conclusão é que não se pode usar a identidade da carta coordenada como mapa de fronteira. A diferença não constitui obstrução topológica: um mapa de fronteira marcado explícito pode levar um conjunto de seis pontos ao outro. A AH.831 construiu um mapa PL entre discos abstratos marcados, mas sua compatibilidade com a parametrização completa dos fios e com uma extensão 3D comum ainda está por provar.


## 33.18. AH.873 — mapa PL da fronteira com os extremos reais

A AH.873 substitui o hexágono abstrato da AH.831 pelo hexágono formado pelos seis extremos efetivamente extraídos do SVG. Na ordem (R_B,R_A,R_C,L_B,L_A,L_C), constrói-se um leque a partir do centroide. O alvo é o hexágono normalizado da forma normal corrigida, na mesma ordem de rótulos.

A primeira execução detectou um detalhe geométrico real: no painel Before, três extremos consecutivos são colineares. A fronteira é fracamente convexa, não estritamente convexa. O verificador foi ajustado para aceitar giro zero, mas proíbe qualquer giro de sinal oposto e exige que cada triângulo do leque tenha área orientada estritamente não nula. CI AH.873 (`53201235076`): **success**. Todos os doze triângulos (seis em cada painel) são não degenerados e as razões dos determinantes afins são positivas.

Assim, há um homeomorfismo PL dos discos que leva cada extremo real ao extremo normalizado correspondente e preserva orientação.

**Limite:** o mapa de discos ainda não foi provado compatível com o traçado completo dos três fios, nem estendido a uma aplicação ambiente tridimensional comum.


## 33.19. AH.874 — compatibilidade de extremos na carta do disco comum

A AH.874 compara o mapa PL de fronteira com os extremos dos mapas de arcos da AH.871. A primeira execução comparou incorretamente coordenadas do SVG bruto com coordenadas já transportadas ao disco comum e falhou. Essa falha revelou que as cartas são distintas: o mapa AH.873 parte dos extremos do SVG bruto, enquanto AH.871 parte das poligonais transportadas. A comparação só é válida após colocar ambas as construções na mesma carta.

A versão corrigida constrói um leque com os seis extremos dos caminhos no disco comum. Nos dois painéis, o centro é ((-52/3,29/2)); os seis determinantes são estritamente negativos e as razões afins para o hexágono normalizado são positivas. As correspondências A (L_A\to R_A), B (L_B\to R_B) e C (L_C\to R_C) coincidem exatamente com os extremos usados em AH.871. CI AH.874 (`53201644220`): **success**.

**Limite:** isso prova compatibilidade na fronteira marcada dentro da carta comum, não a identidade com o mapa AH.873 na carta bruta. A transição entre as duas cartas ainda deve ser composta explicitamente. Não há ainda certificado de compatibilidade dos traços interiores nem de extensão ambiente 3D.


## 33.20. AH.875 — transição PL entre a carta do SVG bruto e a carta do disco comum

A AH.875 constrói a transição de fronteira que faltava entre as duas cartas identificadas em AH.874. A fonte usa os seis extremos reais extraídos do SVG; o alvo usa os extremos dos caminhos transportados ao disco comum. A ordem (R_B,R_A,R_C,L_B,L_A,L_C) é preservada nos dois painéis.

Em ambas as cartas, os polígonos são fracamente convexos e cada triângulo do leque centrado no centroide tem determinante estritamente negativo. As razões entre determinantes dos triângulos correspondentes são estritamente positivas. CI AH.875 (`53201799320`): **success**. Os centros e determinantes foram calculados exatamente, sem aproximação numérica.

Assim, existe uma transição PL de discos marcada e orientada entre a carta bruta do SVG e a carta do disco comum. **Limite:** a compatibilidade dos seis pontos de fronteira não demonstra que a transição leve os traços interiores completos dos três fios aos caminhos transportados. Tampouco fornece extensão ambiente tridimensional.


## 33.21. AH.876 — resultado negativo para o mapa de leque de seis extremos

A AH.876 testa se o mapa de discos construído a partir dos seis extremos em AH.873/AH.875 também transporta os traços interiores completos. A resposta é negativa para esse mapa específico.

No painel Before, as falhas exatas de inclusão dos traços (imagem do mapa não contida no traço AH.871 / traço AH.871 não contido na imagem) são A (3/15), B (5/9), C (7/10). No painel After, os traços completos saem do hexágono de seis extremos: A contém ((920,370)), B contém ((920,190)), C contém ((920,430)), pontos nos quais o mapa de leque não está definido.

CI AH.876 (`53202330164`): **success**, certificando esse diagnóstico negativo. Logo, a compatibilidade de fronteira de AH.875 não se estende automaticamente aos traços completos. O hexágono de seis extremos não é um domínio adequado para o mapa de leque que se pretendia usar.

**Ressalva:** isso refuta a construção específica de seis pontos, não a existência de outro homeomorfismo de discos, de uma triangulação comum mais rica ou de uma isotopia ambiente tridimensional.


## 33.22. AH.877 — domínios convexos para os traços completos

A AH.877 substitui o hexágono inadequado de seis extremos por envoltórias convexas calculadas a partir de todos os vértices dos três caminhos do SVG. A envoltória do painel Before tem 5 vértices; a do After, 4. Os seis extremos marcados pertencem à fronteira em ambos os painéis, e todos os segmentos dos três fios estão contidos nas respectivas envoltórias.

CI AH.877 (`53202654133`): **success**. A convexidade garante que cada segmento cujos extremos pertencem à envoltória fica integralmente contido nela. O resultado fornece domínios poligonais que cobrem os traços completos, mas não constrói ainda um homeomorfismo que identifique os dois domínios nem uma isotopia relativa à fronteira.


## 33.23. AH.878 — grafo planar exato dos traços completos

A AH.878 converte cada diagrama em um grafo planar finito, mantendo os vértices das poligonais e inserindo os três cruzamentos exatos como vértices de grau 4. Cada segmento é subdividido em todos os pontos marcados que incidem nele.

Nos dois painéis, a CI `53202953739` (success) certificou 15 vértices, 15 arestas, sequência de graus (1^6,2^6,4^3), conectividade e (F=2), com (V-E+F=2). As coordenadas dos três cruzamentos foram calculadas racionalmente. Os dois diagramas possuem, portanto, o mesmo perfil de grafo planar abstrato.

**Limite:** igualdade de contagens e sequência de graus não substitui um isomorfismo de grafos com rótulos, ordem dos fios e dados de cruzamento. Não prova homeomorfismo marcado dos discos nem isotopia ambiente tridimensional.


## 33.24. AH.881 — separação espacial uniforme da candidata TN-V-008

A AH.881 não altera o modelo normal-form nem afirma uma identificação ponto a ponto entre ele e o SVG. Seu papel é complementar: para a candidata PL obtida transportando os dois painéis SVG ao disco comum e interpolando os vértices correspondentes, a CI `53215873163` confirma seis extremos fixos, 38 trajetórias de vértices e contenção uniforme no quadrado `[-100,100]^2`. O levantamento com alturas constantes `z_A=2`, `z_B=1`, `z_C=0` garante separação vertical mínima 1 entre fios distintos. Com AH.851/AH.853 e os testes de segmentos adjacentes de AH.858, cada instante é uma união de três arcos PL embutidos. A família é, portanto, uma isotopia do tangle relativa aos seis extremos; o teorema PL de extensão fornece uma isotopia ambiente de `R^3` que fixa esses pontos.

**Distinção:** a isotopia da candidata PL derivada do SVG está agora certificada em seu escopo. A isotopia explícita da forma normal do Capítulo 33 continua sendo uma construção separada. A equivalência ponto a ponto entre as duas realizações, e a fixação de toda a fronteira do disco de projeção, não foram demonstradas.

Verificador: `verificadores/tn_v_008_uniform_spatial_separation.py`. Diário: [AH.7.881](../diario_de_pesquisa/etapa-583cz3ah7-881-tn-v-008-separacao-espacial-uniforme-2027-01-01.md).


## 33.25. AH.882 — identificação ambiente dos diagramas extremos do SVG

A AH.882 fornece uma ponte que não exige um mapa planar comum para os três fios. Um mapa PL preservador de orientação leva o disco retangular que contém os representantes PL extremos da forma normal ao disco comum de AH.833, preservando exatamente os seis extremos marcados. A CI `53217136637` verifica os 18 triângulos de leque, as razões de determinantes positivas, os cruzamentos algébricos e a correspondência dos extremos.

Depois do transporte, cada arco do painel SVG e o arco-alvo correspondente são arcos PL próprios do mesmo disco, com os mesmos extremos. O teorema PL de isotopia de arcos no disco fornece, para cada fio, uma isotopia fixa na fronteira. Como os fios são levantados em três níveis distintos, as isotopias podem ser estendidas em faixas verticais disjuntas e combinadas numa isotopia ambiente do tangle que fixa a fronteira do cilindro e os seis extremos. A transformação varia com a altura, razão pela qual não contradiz a obstrução planar AH.861.

**Escopo:** a identificação é por isotopia ambiente, não por igualdade nem conjugação ponto a ponto das parametrizações. O alvo é o representante PL dos dados extremos da forma normal usado em AH.871; a relação com a curva analítica corrigida de AH.867 é uma equivalência de arcos, não uma identificação geométrica literal.

Verificador: `verificadores/tn_v_008_normal_form_endpoint_bridge.py`. Diário: [AH.7.882](../diario_de_pesquisa/etapa-583cz3ah7-882-ponte-pl-alturas-separadas-forma-normal-2027-01-01.md).


## 33.26. AH.883 — fatoração da isotopia do SVG pela forma normal corrigida

A AH.883 compõe a ponte de extremos AH.882 com a isotopia ambiente da forma normal corrigida AH.867. Depois de transladar os níveis espaciais para `z_A=2`, `z_B=1`, `z_C=0`, a transformação

`F_t(x,y,z)=(x,y+t(1-4x²)(z-1)(z-2)/2,z)`

possui jacobiano 1, inversa explícita e fixa os seis extremos. A CI `53217136631` verifica que, para `t=±1/4`, os dois cruzamentos de C na forma corrigida coincidem com os marcos algébricos do representante PL AH.871, e que o arco analítico é simples e tem os mesmos extremos. A isotopia de arcos no disco relaciona o representante PL ao arco analítico; como os fios têm alturas distintas, as isotopias podem ser estendidas em faixas disjuntas.

Obtém-se a fatoração SVG Before → normal-form PL Before → normal-form corrigida Before → normal-form corrigida After → normal-form PL After → SVG After. A composição é uma isotopia ambiente relativa aos seis extremos, através da forma normal corrigida. O resultado não é uma conjugação ponto a ponto nem uma fórmula única explícita para a isotopia composta; a ponte de arcos é garantida pelo teorema PL.

Verificador: `verificadores/tn_v_008_composite_normal_form_isotopy.py`. Diário: [AH.7.883](../diario_de_pesquisa/etapa-583cz3ah7-883-composicao-isotopia-forma-normal-2027-01-01.md).


## 33.27. AH.884 — isotopia explícita entre o arco PL e a curva corrigida

Para cada painel, seja `g` a interpolação linear por partes dos quatro nós do arco C do representante PL: os extremos e os dois cruzamentos marcados. Esses quatro nós pertencem exatamente à curva corrigida `f(x)=-x+t(1-4x²)`, com `t=+1/4` no Before e `t=-1/4` no After. A AH.884 define `f_s=(1-s)g+s f`, `0≤s≤1`.

As funções `f`, `f-x` são estritamente decrescentes no intervalo; os valores nodais de `g` e `g-x` também são estritamente decrescentes. Portanto, as combinações convexas `f_s` e `f_s-x` têm exatamente um zero cada, nos nós AC e BC, respectivamente. Os extremos e os cruzamentos marcados permanecem fixos. Além disso, `f_s(0)` mantém sinal estrito, logo C_s não passa pelo cruzamento AB na origem. A CI `53218298563` verifica esses fatos para Before e After.

Esta é uma isotopia explícita por gráficos; os arcos intermediários em geral não são PL, pois combinam uma função PL com uma quadrática. Ela substitui a aplicação abstrata do teorema de isotopia de arcos apenas na passagem PL→curva analítica corrigida. A ponte SVG→PL de AH.882 continua separada e ainda usa o teorema PL de isotopia de arcos.

Verificador: `verificadores/tn_v_008_explicit_graph_arc_isotopy.py`. Diário: [AH.7.884](../diario_de_pesquisa/etapa-583cz3ah7-884-isotopia-explicita-grafos-corrigidos-2027-01-01.md).
