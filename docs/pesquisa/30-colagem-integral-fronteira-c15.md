# Capítulo 30 — A colagem integral de \(\mathbb Z[C_{15}]\) e a fronteira externa

**Parte III — Torção de Whitehead e espaços lens**  
**Estado editorial:** capítulo técnico extenso em desenvolvimento, com 30.1–30.337 contendo resultados e registros de pesquisa. A seção 30.337 registra a busca limitada de perturbações racionais da AH.7.894 (não é prova de inexistência nem minimalidade). Os resultados algébricos incluem a classe residual de \\(F_3^{(4)}\\), a fronteira externa e análises cohomológicas e de extensões; as conclusões locais devem ser lidas com seus escopos e correções indicados em cada seção. As seções 30.301.a–30.302.b documentam buscas limitadas e não exaustivas; as seções 30.329–30.335 registram correções sucessivas nas fibras e na classificação das reflexões, culminando na distribuição corrigida de 1024 seções em M2/M3, k=1, apenas na janela \\(|U_{ij}|\\leq2\\). **Nada disso identifica a colagem geométrica original C15 com os modelos auxiliares nem determina \\(\\mathrm{Wh}(C15)\\), que permanece em aberto.**


> **Nota de escopo topológico (frente editorial, 01/01/2027).** Os cálculos algébricos e as classes residuais apresentados neste capítulo não encerram a identificação da colagem geométrica original C15 com os modelos algébricos auxiliares. Em particular, não se declara resolvida a torção de Whitehead da aplicação/colagem topológica original. A passagem de um representante algébrico para a torção topológica requer uma identificação e um mapa celular apropriados, com cadeia de argumentos auditada. Até essa demonstração, a questão topológica C15 permanece aberta.

## 30.1. Contexto histórico e matemático

A teoria algébrica de \(K\)-grupos fornece uma linguagem para estudar como módulos e unidades se comportam quando um anel é reconstruído como produto fibrado. Os quadrados de Milnor e a sequência de Mayer–Vietoris conectam a informação dos blocos com a informação do anel colado. No estudo de espaços lens, essa estrutura é relevante porque a torção de uma equivalência celular é representada por uma classe em um grupo de Whitehead.

O caso de ordem 15 é o primeiro caso composto que surge nesta família depois dos exemplos de ordem prima. Ele exige cuidado adicional: a decomposição racional do anel de grupo em componentes ciclotômicas não é uma decomposição integral em produto direto. As congruências de colagem são parte essencial do problema.

Este capítulo organiza o percurso das etapas AH.7.405–449-C15 e as auditorias de continuidade subsequentes. Não afirma originalidade, prioridade ou completude da literatura; é uma exposição encadeada dos cálculos documentados e das questões que ainda precisam ser resolvidas.

## 30.2. O mapa celular e a unidade residual

Para as autoaplicações consideradas de \(L(15,1)\), a condição aritmética de grau um é
\[
a^2\equiv1\pmod{15},
\]
com soluções \(a=1,4,11,14\). As etapas AH.7.405–406 construíram representantes celulares para os multiplicadores escolhidos e reduziram a torção a uma unidade integral residual \(F_3^{(4)}\) em \(R=\mathbb Z[C_{15}]\).

As avaliações ciclotômicas e normas das componentes são dados úteis, mas norma 1 não implica que uma unidade seja uma raiz da unidade nem que sua classe seja trivial em \(\operatorname{Wh}(C_{15})\). Essa distinção orienta todo o capítulo.

## 30.3. Por que a decomposição racional não basta

A fatoração
\[
t^{15}-1=\Phi_1(t)\Phi_3(t)\Phi_5(t)\Phi_{15}(t)
\]
produz componentes racionais, mas os fatores não são coprimos em \(\mathbb Z[t]\). As etapas AH.7.407–408 organizaram o anel por quadrados de pullback e identificaram os anéis finitos de colagem relevantes, incluindo
\[
C_0\cong\mathbb F_3\times\mathbb F_{81},
\qquad D\cong\mathbb F_{25}.
\]
Para um quadrado de Milnor \(P=A\times_C B\), a sequência relevante é
\[
K_1(P)\to K_1(A)\oplus K_1(B)
\xrightarrow{\Delta}K_1(C)
\xrightarrow{\partial}K_0(P).
\]
A sequência não autoriza substituir \(K_1(P)\) por um produto simples dos grupos dos blocos.

## 30.4. Cálculo da imagem externa

Nas etapas AH.7.423–427 foram calculadas reduções de unidades de Bass, unidades ciclotômicas e raízes da unidade. Em
\[
\mathbb F_{81}=\mathbb F_3[x]/(\Phi_5(x)),
\qquad y=1+x,
\]
as identidades exatas incluem
\[
\operatorname{ord}(y)=40,\quad
\operatorname{ord}(1-x)=80,\quad
y^{32}=x.
\]
A AH.7.428 propôs a inclusão superior da imagem em \(\mathbb F_3^\times\times\langle y\rangle\). A auditoria AH.7.431 identificou uma lacuna na exposição das reduções; a AH.7.443-C15 corrigiu a base de unidades reais e a AH.7.444-C15 completou a prova com a unidade \(\lambda=1-\zeta_{15}\). O resultado atual é
\[
\operatorname{im}\Delta=\mathbb F_3^\times\times\langle y\rangle,
\qquad |\operatorname{im}\Delta|=80,
\]
e, portanto, \(|\operatorname{im}\partial|=2\). A enumeração de raízes e unidades reais das etapas AH.7.430–443 não deve ser confundida com a imagem completa; o controle da unidade \(\lambda\) é necessário para fechar a inclusão superior.

## 30.5. O elemento não nulo da fronteira

A etapa AH.7.429 propôs
\[
u=(1,1-x)\in\mathbb F_3^\times\times\mathbb F_{81}^\times.
\]
Como a AH.7.444-C15 prova \(\operatorname{im}\Delta=\mathbb F_3^\times\times\langle y\rangle\), o elemento \(1-x\), de ordem 80, representa o coset não trivial do quociente
\[
C_0^\times/\operatorname{im}\Delta\cong C_2.
\]
A construção de colagem de Milnor associa o módulo projetivo
\[
P_u=\{(a,b)\in A\oplus B:\bar a=u\bar b\}.
\]
A classe
\[
[P_u]-[R]\in K_0(R)
\]
é o elemento não nulo de ordem 2 na imagem da fronteira externa. A classe em \(K_0(R)\) não é a torção em \(\operatorname{Wh}(C_{15})\).

## 30.6. O que ainda não foi demonstrado

A AH.7.432 prova que a classe de \(F_3^{(4)}\) é não trivial e de ordem infinita em \(\operatorname{Wh}(C_{15})\), por argumento independente da fronteira. A AH.7.446-C15 constrói uma base integral e dá as coordenadas \((0,2,0,-3)\) para essa classe. Permanecem abertas:
1. a análise das colagens internas que definem os blocos \(A\) e \(B\);
2. a identificação precisa das classes em \(K_1(A)\) e \(K_1(B)\) associadas à unidade residual;
3. o acompanhamento dessas classes através das sequências de Mayer–Vietoris internas;
4. a construção de uma base integral explícita e a obtenção das coordenadas inteiras da torção, além da comparação dos multiplicadores admissíveis.

A não trivialidade e a infinitude da classe residual do representante \(a=4\) estão demonstradas na AH.7.432; as coordenadas e a comparação completa dos mapas permanecem abertas.

## 30.7. Fontes e leitura complementar

- H. Bass, *Algebraic K-Theory*, W. A. Benjamin, 1968, capítulo XII, §8.3 — quadrados de Milnor e sequências de Mayer–Vietoris.
- R. Kučera, *Circular units in a cyclotomic field* — descrição e índice das unidades circulares.
- R. Sharifi, *Iwasawa Theory*, Teorema 4.3.4 — fórmula de índice de Sinnott.
- J. F. Davis e P. Kirk, *Lecture Notes in Algebraic Topology* — torção de Whitehead e espaços lens.

## 30.8. Mapa dos registros técnicos

- AH.7.405–406: mapas celulares e unidade residual.
- AH.7.407–408: colagens integrais e sequência de Mayer–Vietoris.
- AH.7.423–427: reduções de unidades e raízes da unidade.
- AH.7.428: imagem da aplicação externa e ordem da fronteira.
- AH.7.429: módulo projetivo que representa a classe não nula da fronteira.

Os registros técnicos e seus limites prevalecem sobre esta síntese editorial.


## 30.9. Compatibilidade das raízes da unidade e imagem combinada

A etapa AH.7.430 isolou a contribuição das unidades circulares reais compatíveis. A auditoria corrigiu as reduções: essa imagem tem ordem 8, não 16. A etapa AH.7.431 demonstra corretamente o pareamento de \(\mu_{30}\) com \(\mu_6\), mas a soma de unidades reais e raízes tem ordem 40, não 80.

Com as reduções corrigidas, os expoentes relevantes são \(30,10,32,20\), que geram \(\langle y^2\rangle\), não \(\langle y\rangle\). A imagem gerada apenas pela parte real compatível e por \(\mu_{30}\) tem ordem 40. A unidade \(1+t\), separadamente, fornece a inclusão inferior de ordem 80 para \(\operatorname{im}\Delta\). A inclusão superior necessária para determinar a fronteira segue em auditoria.

A AH.7.431 é aceita apenas como lema de compatibilidade de \(\mu_{30}\); sua conclusão de ordem 80 para a soma “unidades reais + raízes” foi corrigida. A inclusão superior de AH.7.428 requer completar as reduções de todos os geradores, em especial as razões do divisor 5. A classe de \(F_3^{(4)}\) já foi provada não trivial e de ordem infinita na AH.7.432.


## 30.10. Não trivialidade e ordem infinita da torção residual

A unidade residual construída na AH.7.405 tem a expressão
\[
F_3^{(4)}=t+2t^2+3t^3+2t^4+t^5-t^7-t^8-t^9-t^{10}-t^{11}-t^{12}-t^{13}-t^{14},
\]
e augmentation 1. Seu inverso integral está registrado naquela etapa. Como possui vários coeficientes não nulos, não é nenhuma das unidades triviais \(\pm t^j\).

O anel \(R=\mathbb Z[C_{15}]\) é comutativo; portanto o determinante define \(K_1(R)\to R^\times\). Se a classe de \(F_3^{(4)}\) fosse trivial em \(\operatorname{Wh}(C_{15})\), o determinante obrigaria \(F_3^{(4)}=\pm t^j\), o que é falso. Mais ainda, se sua classe tivesse ordem finita, alguma potência seria igual a uma unidade trivial em \(K_1(R)\), e o determinante faria uma potência de \(F_3^{(4)}\) ser \(\pm t^j\). Assim \(F_3^{(4)}\) teria ordem finita como unidade.

Pelo teorema de Higman para grupos abelianos finitos, toda unidade de ordem finita em \(\mathbb Z[C_{15}]\) é trivial. Contradição. Logo
\[
\boxed{[F_3^{(4)}]^{-1}\text{ tem ordem infinita em }\operatorname{Wh}(C_{15}).}
\]
A etapa AH.7.432 estabelece, portanto, a não trivialidade e a infinitude da torção residual do mapa candidato. Ainda não fornece suas coordenadas numa base integral explícita de \(\operatorname{Wh}(C_{15})\), nem encerra a comparação de todos os mapas geométricos admissíveis.

**Referência:** G. Higman, “The Units of Group-Rings”, *Proceedings of the London Mathematical Society* (2) 46 (1940), 231–248, Teorema 3, https://webhomes.maths.ed.ac.uk/~v1ranick/papers/higman.pdf.


## 30.11. Posto do grupo de Whitehead e suporte da classe residual

Pela fórmula de Bass, \(\operatorname{rank}\operatorname{Wh}(C_{15})=r(C_{15})-q(C_{15})=8-4=4\). Para grupos cíclicos finitos, o grupo de Whitehead é livre de torção; portanto \(\operatorname{Wh}(C_{15})\cong\mathbb Z^4\).

A unidade residual \(F=F_3^{(4)}\) satisfaz, para \(d=3,5,15\), \(F(\zeta_d)=F_1(\zeta_d)^2\). As avaliações exatas dão \(F(\zeta_3)=1\) e \(F(\zeta_5)=\zeta_5^3\), uma raiz da unidade. Assim, após o quociente por unidades triviais, a contribuição não trivial está no componente de condutor 15.

Nas quatro classes de embeddings representadas por \(k=1,2,4,7\), o vetor de logaritmos é definido por \(2\log|1+\zeta_{15}^k+\zeta_{15}^{2k}+\zeta_{15}^{3k}|\). A avaliação numérica fornece aproximadamente \((2.547555038879108,1.788192414233886,-2.547555038879108,-1.788192414233886)\), cuja soma é zero. Esses valores localizam a classe no espaço real de dimensão 3 do campo real de condutor 15, mas não são coordenadas inteiras.

Portanto, a busca de coordenadas pode ser concentrada no reticulado integral de unidades do componente de condutor 15. A direção livre proveniente do condutor 5 tem coordenada zero para esta classe. Permanecem em aberto a construção de uma base integral explícita, sua matriz de regulador e as três coordenadas inteiras da torção.

**Referências:** W. Lück, *The Projective Class Group and the Whitehead Group*, Remark 5.19, https://webhomes.maths.ed.ac.uk/~v1ranick/papers/owsem.pdf; *A Basic Introduction to Surgery Theory*, Example 8.8, https://webhomes.maths.ed.ac.uk/~v1ranick/books/surgery.pdf.


## 30.12. Redução dos geradores circulares a três candidatos

Ponha \(\theta=\zeta_{15}+\zeta_{15}^{-1}\), com polinômio mínimo \(q(X)=X^4-X^3-4X^2+4X+1\). As unidades circulares das etapas AH.7.429–430 admitem as expressões exatas
\[
\eta_2=\theta+2,\quad \eta_4=\theta^3+2\theta^2,\quad
\eta_7=6\theta^3+5\theta^2-15\theta-3,
\]
e a unidade de condutor 5 é \(u_5=\theta^3-3\theta+1\). A redução módulo \(q(\theta)\) prova
\[
\boxed{\eta_4u_5^4=\eta_2\eta_7.}
\]
Portanto, os quatro geradores são redundantes e o subgrupo que geram também é gerado por \((\eta_2,\eta_4,u_5)\).

A matriz logarítmica dessas três unidades tem determinante numericamente próximo de \(-4.6618207772966844\), indicando independência. Ainda não foi produzida certificação intervalar do sinal nem a prova formal de que essa família constitui uma base integral do grupo completo de unidades. Por isso, o capítulo a denomina **base candidata**, e nenhuma coordenada integral da torção é anunciada nesta etapa.


## 30.13. Certificação intervalar da independência das unidades candidatas

A etapa AH.7.435 substituiu a evidência decimal da AH.7.434 por uma certificação intervalar. As quatro raízes reais de \(q(X)=X^4-X^3-4X^2+4X+1\) foram isoladas em intervalos racionais disjuntos, cada qual contendo uma única raiz simples. Avaliando por intervalos a matriz de logaritmos de \((\eta_2,\eta_4,u_5)\) nas três primeiras embeddings, obteve-se um intervalo estritamente negativo para o determinante, contido aproximadamente em \((-4.661820777296685,-4.661820777296684)\). Logo as três unidades são multiplicativamente independentes e geram um subgrupo de posto 3.

Isso não prova que o subgrupo tenha índice 1 no grupo completo de unidades. A designação correta permanece **família independente de posto completo / base candidata**. A determinação do índice e as coordenadas integrais da torção residual continuam pendentes. O verificador é \`verificadores/ah7435_c15_logdet_interval.py\`; as asserções locais passaram, sem CI remota.


## 30.14. Correção da base integral das unidades reais do campo de condutor 15

A AH.7.443-C15 corrige a lista de geradores usada na versão anterior desta seção. As unidades \(\eta_a\) são quadrados das unidades reais normalizadas \(\xi_a=\zeta_{30}^{1-a}(1-\zeta_{15}^a)/(1-\zeta_{15})\). Em particular, \(\xi_2^2=\eta_2\), \(\xi_4^2=\eta_4\), \(\xi_7^2=\eta_7\), e \(\xi_4u_5^2=\xi_2\xi_7\).

Com a lista completa de unidades circulares reais, o grupo é gerado por \(-1,\xi_2,\xi_4,\xi_7,u_5\); a relação elimina \(\xi_7\). A certificação intervalar de AH.7.435 continua válida, pois o determinante logarítmico de \((\xi_2,\xi_4,u_5)\) é um quarto do determinante de \((\eta_2,\eta_4,u_5)\), ainda estritamente negativo. Pelo índice de Sinnott 1,
\[
E(K^+)/\{\pm1\}=\langle\xi_2,\xi_4,u_5\rangle\cong\mathbb Z^3.
\]
A família antiga \((\eta_2,\eta_4,u_5)\) tem índice 4, não 1. Esta base é do grupo de unidades reais, não de \(\operatorname{Wh}(C_{15})\).

## 30.15. Fatoração ciclotômica da unidade residual

A AH.7.437 identifica a avaliação da unidade residual no componente de condutor 15. Para \(\zeta=\zeta_{15}\), a soma geométrica \(1+\zeta+\zeta^2+\zeta^3=(1-\zeta^4)/(1-\zeta)\) e a definição de \(\eta_4\) dão a identidade exata
\[
F_3^{(4)}(\zeta)=\zeta^3\eta_4.
\]
Nos componentes de condutores 3 e 5, as avaliações são \(F_3^{(4)}(\zeta_3)=1\) e \(F_3^{(4)}(\zeta_5)=\zeta_5^3\). Logo, a parte real não torsional da avaliação aparece apenas no componente de condutor 15 e corresponde a \(\eta_4\).

Na base integral corrigida \((\xi_2,\xi_4,u_5)\) de \(E(K^+)/\{\pm1\}\), a coordenada da unidade real \(\eta_4\) é \((0,2,0)\), pois \(\eta_4=\xi_4^2\). Esta não é ainda a coordenada de \([F_3^{(4)}]\) em \(\operatorname{Wh}(C_{15})\): a avaliação componente a componente não basta para garantir integralidade no anel de grupo, pois permanecem as congruências de colagem entre os fatores ciclotômicos. A raiz \(\zeta^3\) deve igualmente ser considerada dentro do quociente global por unidades triviais.


## 30.16. Normalização integral da unidade η₄

A etapa AH.7.436 estabelece uma identidade no próprio anel \(R=\mathbb Z[C_{15}]\). A unidade circular \(\eta_4\) admite a expressão de Laurent
\[
\eta_4=(1+t+t^2+t^3)(1+t^{-1}+t^{-2}+t^{-3}),
\]
cuja augmentation é 16. Com \(N=1+t+\cdots+t^{14}\), a unidade \(U_4=\eta_4-N\) tem augmentation 1. Como \((1+t+t^2+t^3)^2=t^3\eta_4\) e \(t^3N=N\), a unidade residual da AH.7.405 satisfaz exatamente
\[
\boxed{F_3^{(4)}=t^3U_4=t^3(\eta_4-N).}
\]
Consequentemente, \([F_3^{(4)}]=[U_4]\) em \(\operatorname{Wh}(C_{15})\), e a torção é \([U_4]^{-1}\). Trata-se de uma identificação integral de representantes, não apenas de igualdade de avaliações ciclotômicas.

O resultado não fornece uma coordenada numa base integral de \(\operatorname{Wh}(C_{15})\). Em particular, não se deve chamar \([U_4]\) de “uma coordenada unitária” antes de construir os levantamentos compatíveis das demais direções e provar que eles formam uma base. A AH.7.436 apenas fornece um representante normalizado explícito da classe residual.


## 30.17. Obstrução CRT aos levantamentos puros das direções reais

A AH.7.438-C15 considera o mapa de avaliação racional
\[
\mathbb Q[t]/(t^{15}-1)\longrightarrow
\mathbb Q[t]/(\Phi_1)\times\mathbb Q[t]/(\Phi_3)\times
\mathbb Q[t]/(\Phi_5)\times\mathbb Q[t]/(\Phi_{15}).
\]
Na base de potências em cada fator, a matriz inteira que leva os coeficientes de um polinômio de grau menor que 15 aos restos ciclotômicos tem determinante
\[
\det M=30375=3^5 5^3.
\]
O mapa é invertível sobre \(\mathbb Q\), mas não é uma mudança de base unimodular sobre \(\mathbb Z\).

Para isolar a direção \(\eta_2=2+t+t^{-1}\) no fator de condutor 15, com valores 1 nos outros fatores, a solução racional única é
\[
P_{\eta_2}(t)=
\frac{5+2t-t^4-t^5-t^6-t^9-t^{10}-t^{11}+2t^{14}}{3}.
\]
Para isolar \(u_5=1+t^3+t^{-3}\) no fator de condutor 5, com valores 1 nos demais fatores, a solução racional única tem denominador 15:
\[
\begin{aligned}
P_{u_5}(t)=\frac1{15}(&13-2t+3t^2+3t^3-2t^4-2t^5-2t^6\\
&+3t^7+3t^8-2t^9-2t^{10}-2t^{11}+3t^{12}+3t^{13}-2t^{14}).
\end{aligned}
\]
Como \(R=\mathbb Z[t]/(t^{15}-1)\) tem base integral \(1,t,\ldots,t^{14}\), esses representantes racionais únicos provam que não há levantamentos integrais com os alvos puros \((1,1,1,\eta_2)\) e \((1,1,u_5,1)\).

A direção \(\eta_4\) é diferente: \(U_4=\eta_4-N\) tem coeficientes inteiros, avaliações \((1,1,1,\eta_4)\), e é unidade, pois \(U_4=t^{-3}F_3^{(4)}\). Portanto, uma direção da base real possui levantamento integral puro, enquanto as duas outras não o possuem com os valores exatos acima.

A obstrução não exclui levantamentos após ajustes por raízes da unidade compatíveis, nem mostra que \(\eta_2\) ou \(u_5\) não pertençam à imagem global de \(\operatorname{Wh}(C_{15})\). A etapa seguinte deve enumerar esses ajustes de torção e testar a integralidade dos alvos ajustados. A base integral completa de \(\operatorname{Wh}(C_{15})\) e as coordenadas globais da torção permanecem em aberto.


## 30.18. Obstrução após todos os ajustes por raízes da unidade

A AH.7.439-C15 amplia o teste da seção anterior. Em cada componente de condutor (d=1,3,5,15), todas as raízes da unidade são (pmzeta_d^k), com (0\le k<d). Há (2\cdot6\cdot10\cdot30=3600) escolhas independentes. Para cada tupla, o mapa de avaliação racional determina um único polinômio de grau menor que 15; ele pertence a (R=\mathbb Z[C_{15}]) exatamente quando todos os coeficientes são inteiros.

A matriz integral de avaliação tem determinante (30375=3^5\cdot5^3). A enumeração exata, com aritmética racional, dá:
- alvo ((1,1,1,\eta_2)), ajustado por raízes em todos os fatores: 3600 casos, nenhum levantamento integral; denominadores mínimos 3 em 300 casos e 15 em 3300;
- alvo ((1,1,u_5,1)), ajustado da mesma forma: 3600 casos, nenhum levantamento integral; denominador mínimo 15 em todos os casos.

Logo as direções puras (eta_2) e (u_5) não admitem levantamento integral nem após qualquer escolha independente de raízes da unidade. A enumeração é mais ampla que as escolhas necessariamente compatíveis com os quadrados de Milnor; a ausência de soluções nessa família ampliada é, portanto, uma obstrução suficiente.

Isso não exclui levantamentos de combinações mistas (\eta_2^a\eta_4^b u_5^c), nem determina o sub-reticulado global de unidades. Também não converte automaticamente um elemento integral em unidade: a inversibilidade de cada levantamento misto terá de ser verificada. O verificador reproduzível é `verificadores/ah7439_c15_root_twist_lifts.py`; a execução local passou, mas a CI remota específica ainda precisa concluir.


## 30.19. Forma de Smith da avaliação e obstrução a levantamentos puros

A etapa AH.7.438-C15 calcula a forma normal de Smith do mapa integral de avaliação
\[
\mathcal E:\mathbb Z[t]/(t^{15}-1)\longrightarrow\bigoplus_{d\mid15}\mathbb Z[t]/(\Phi_d(t)).
\]
Na base das potências, \(\det M=30375=3^5 5^3\), e os fatores invariantes são
\[
1^{\times10},\;3,3,15,15,15.
\]
Logo o cokernel é \((\mathbb Z/3)^2\oplus(\mathbb Z/15)^3\). A avaliação é racionalmente invertível, mas não integralmente unimodular.

A enumeração exata de todos os 3600 ajustes independentes por raízes \(\pm\zeta_d^k\) não encontrou levantamento integral para os alvos puros \((1,1,1,\eta_2)\) e \((1,1,u_5,1)\). Para \(\eta_2\), os denominadores mínimos foram 3 em 300 casos e 15 em 3300; para \(u_5\), foram 15 em todos os casos. Como a família testada permite mais ajustes que os compatíveis com as colagens, a ausência de soluções é uma obstrução suficiente para esses levantamentos puros.

O resultado não exclui levantamentos de combinações mistas \(\eta_2^a\eta_4^b u_5^c\), nem prova que um levantamento integral seja unidade. O problema seguinte é determinar o sub-reticulado de expoentes que admite levantamento e, depois, testar a inversibilidade dos levantamentos. O cokernel da avaliação não deve ser identificado com \(\operatorname{Wh}(C_{15})\).


## 30.20. Reticulado normalizado de levantamentos mistos

A AH.7.440-C15 considera o alvo normalizado
\[
(1,1,1,\eta_2^a\eta_4^b u_5^c)
\]
nos componentes de condutores (1,3,5,15). A matriz de avaliação tem determinante (3^5\cdot5^3), e cada alvo possui um único representante racional de grau menor que 15.

Os levantamentos de (eta_2^4), (u_5^8) e seus inversos são integrais e multiplicam-se a 1 em (R=\mathbb Z[C_{15}]). Isso reduz a análise dos expoentes ((a,c)) a 32 resíduos, com (a\pmod4) e (c\pmod8). A enumeração exata encontra apenas ((0,0)) e ((2,4)). O segundo resíduo tem o levantamento unitário (P_{2,4}) explicitado na AH.7.440-C15, cujo inverso também é integral.

Logo o reticulado no plano ((a,c)) é
\[
\langle(4,0),(2,4)\rangle,
\]
de índice 16 em (\mathbb Z^2). A direção (eta_4) tem o levantamento unitário (U_4=\eta_4-N), de modo que o reticulado de expoentes normalizados ((a,b,c)) é
\[
\boxed{\langle(4,0,0),(2,0,4),(0,1,0)\rangle,}
\]
também de índice 16 em (\mathbb Z^3).

A conclusão vale para a normalização com os três primeiros componentes iguais a 1. Não classifica ainda os alvos após ajustes independentes por raízes da unidade em combinações mistas. Tampouco identifica automaticamente esse reticulado com a imagem completa de (K_1(R)) ou fornece as coordenadas da torção residual em uma base de (\operatorname{Wh}(C_{15})). O verificador exato é `verificadores/ah7440_c15_mixed_unit_lattice.py`.


## 30.21. Ajustes por raízes da unidade em combinações mistas

A AH.7.441-C15 classifica os alvos obtidos de \(\eta_2^a\eta_4^b u_5^c\) após ajustes independentes por raízes da unidade nos quatro componentes ciclotômicos. Como os levantamentos de \(\eta_2^4\), \(u_5^8\) e \(\eta_4\) são unidades integrais, basta examinar os 32 resíduos \((a\bmod4,c\bmod8)\), com 3600 ajustes por resíduo: 115200 alvos no total.

A enumeração racional exata encontra somente
\[
(a,c)\equiv(0,0),(1,6),(2,4),(3,2)\pmod{(4,8)}.
\]
Para cada resíduo, exatamente 30 ajustes funcionam. Eles são precisamente
\[
\left(\epsilon,\epsilon\zeta_3^k,\epsilon\zeta_5^k,
\epsilon(-1)^a\zeta_{15}^k\right),
\qquad \epsilon\in\{\pm1\},\quad k\pmod{15}.
\]
A condição equivalente nos expoentes é \(c+2a\equiv0\pmod8\). Portanto o reticulado ajustado em \((a,c)\) é
\[
\langle(1,6),(0,8)\rangle
\]
e tem índice 8 em \(\mathbb Z^2\). Com a direção independente \(\eta_4\), o reticulado em \((a,b,c)\) é
\[
\boxed{\langle(1,0,6),(0,1,0),(0,0,8)\rangle}
\]
e também tem índice 8 em \(\mathbb Z^3\).

Os quatro representantes canônicos, usando o sinal \((-1)^a\) no componente de condutor 15, e seus inversos são explicitados na AH.7.441-C15. A multiplicação cíclica confirma que cada par é exatamente 1 em \(R=\mathbb Z[C_{15}]\); assim, os levantamentos são unidades. Os outros ajustes admissíveis diferem por \(\epsilon t^k\).

A conclusão classifica a família de unidades reais considerada e seus ajustes por raízes da unidade. Não identifica automaticamente esse reticulado com a imagem completa de \(K_1(R)\), não determina as colagens internas de Milnor e não fornece as coordenadas integrais da torção residual em \(\operatorname{Wh}(C_{15})\). Essas questões permanecem abertas.


## 30.22. Contribuição do reticulado ajustado à imagem de \(K_1(B)\)

A AH.7.442-C15 mostra que, para todo expoente admissível \(c+2a\equiv0\pmod8\), a unidade
\[
V=(-1)^a\eta_2^a\eta_4^b u_5^c
\]
reduz a 1 no anel interno \(D=\mathbb F_{25}\), pois \(\bar\eta_2=\bar\eta_4=1\), \(\bar u_5=3\) e \(3^2=-1\). Assim o par \((1,V)\) define unidade no pullback \(B=\mathbb Z[\zeta_3]\times_D\mathbb Z[\zeta_{15}]\).

Na componente externa \(\mathbb F_{81}\), com \(y=1+x\) de ordem 40, as reduções corrigidas \(\eta_2=y^{10}\), \(\eta_4=1\), \(u_5=y^{15}\) dão
\[
\bar V=y^{20a+10a+15c}=y^{15(2a+c)}=1.
\]
Portanto a parte normalizada do reticulado está no núcleo da redução externa de \(K_1(B)\).

Os ajustes admissíveis por raízes da unidade correspondem a pares \((\epsilon\zeta_3^k,\epsilon\zeta_{15}^kV)\), que reduzem externamente a \((\epsilon,\epsilon x^k)\). Sua imagem é
\[
H_\mu=\langle(-1,-1),(1,x)\rangle
\]
de ordem 10. Mas \(H_\mu\) já é a imagem das unidades \(-1,t\in A\). Logo o subgrupo de \(K_1(B)\) construído pelo reticulado AH.7.441-C15 não amplia a imagem de \(\Delta\) no quadrado externo.

Esta conclusão não calcula a imagem completa de \(K_1(B)\): unidades fora do subgrupo estudado ainda podem ampliar \(\operatorname{im}\Delta\). O verificador finito é \`verificadores/ah7442_c15_internal_pullback_image.py\`.


## 30.23. Levantamentos integrais de combinações mistas

A etapa AH.7.439-C15 constrói três unidades explícitas em \(R=\mathbb Z[C_{15}]\) cujas avaliações ciclotômicas são, respectivamente, \((1,1,1,\eta_4)\), \((1,1,1,\eta_2^4)\) e \((1,1,u_5^4,\eta_2^2)\). Os polinômios são \(P_4=\eta_4-N\),
\[
\begin{aligned}
P_{20}={}&47+37t+16t^2-4t^3-18t^4-23t^5-19t^6-12t^7-12t^8\\
&-19t^9-23t^{10}-18t^{11}-4t^{12}+16t^{13}+37t^{14},
\end{aligned}
\]
\[
P_{24}=5+2t+t^2-2t^4-t^5-2t^6-2t^9-t^{10}-2t^{11}+t^{13}+2t^{14}.
\]
Para cada um, a inversa do alvo ciclotômico também tem levantamento com coeficientes inteiros; logo os três polinômios são unidades de \(R\). Os vetores de expoentes \((0,1,0),(4,0,0),(2,0,4)\), na base \((\eta_2,\eta_4,u_5)\), geram subreticulado de índice 16 em \(\mathbb Z^3\).

Este é um resultado construtivo: a obstrução aos levantamentos puros de \(\eta_2\) e \(u_5\) não impede combinações mistas. Não se conclui que o subreticulado seja maximal, nem que as classes correspondentes formem uma base de \(\operatorname{Wh}(C_{15})\). Ainda é necessário calcular relações módulo \(\pm t^j\), determinar o subgrupo completo de levantamentos e seu índice no grupo de Whitehead.


## 30.24. Reticulado antigo transportado para a base integral corrigida

A AH.7.443-C15 substituiu a família antiga \((\eta_2,\eta_4,u_5)\) pela base integral \((\xi_2,\xi_4,u_5)\), com \(\eta_2=\xi_2^2\) e \(\eta_4=\xi_4^2\). A condição da AH.7.441-C15 para levantamentos ajustados, \(c+2a\equiv0\pmod8\), transforma-se, na subfamília \(A=2a\), \(B=2b\), em
\[
A\equiv B\equiv0\pmod2,\qquad C+A\equiv0\pmod8.
\]
O subreticulado certificado na base corrigida é, portanto,
\[
L_{\rm even}=\langle(2,0,6),(0,2,0),(0,0,8)\rangle,
\qquad [\mathbb Z^3:L_{\rm even}]=32.
\]
Os três geradores têm levantamentos unitários herdados das etapas AH.7.436, AH.7.440 e AH.7.441. Este é o índice do subreticulado correspondente à subfamília de expoentes pares nas direções \(\xi_2,\xi_4\), não o índice do reticulado completo na base corrigida. A AH.7.445-C15 completou a classificação das direções ímpares: o reticulado antigo (L_{\rm even}) tem índice 2 no reticulado completo (L_{\rm real}), de índice 16. Assim, o índice 32 aqui calculado é relativo à subfamília antiga, não à base real completa.

## 30.25. Fechamento da imagem externa e da fronteira de Milnor

A AH.7.444-C15 completa a inclusão superior que faltava na auditoria AH.7.431. Com a base real corrigida \((\xi_2,\xi_4,u_5)\) e \(\lambda=1-\zeta_{15}\), o grupo de unidades de \(\mathcal O_{15}\) é gerado por \(\mu_{30}\), essas três unidades reais e \(\lambda\). A compatibilidade em \(D=\mathbb F_{25}\) impõe
\[
e+2c\equiv0\pmod4
\]
para o expoente \(e\) de \(\lambda\) e o expoente \(c\) de \(u_5\). Em particular, \(e\) é par. Como \((1-x)^2=y^{37}\) e \(y=1+x\) tem ordem 40, toda unidade compatível reduz na componente \(\mathbb F_{81}\) a uma potência de \(y\). O mesmo controle vale para o bloco \(A\).

Logo
\[
\operatorname{im}\Delta\subseteq\mathbb F_3^\times\times\langle y\rangle.
\]
A inclusão inversa vem das unidades \(1+t\) e \(-1\), cujas imagens \((2,y)\) e \((2,-1)\) geram todo o produto, pois \(\gcd(21,40)=1\). Portanto
\[
\boxed{\operatorname{im}\Delta=\mathbb F_3^\times\times\langle y\rangle,\quad
|\operatorname{im}\Delta|=80.}
\]
Como \(|K_1(C_0)|=160\), a fronteira externa tem imagem de ordem exatamente 2. O coset de \((1,1-x)\) é não trivial, e a classe de colagem \([P_{(1,1-x)}]-[R]\) da AH.7.429 é o elemento não nulo de ordem 2 em \(K_0(R)\).

Este fechamento resolve a fronteira externa, mas não a classe residual de Whitehead. A construção de uma base integral de \(\operatorname{Wh}(C_{15})\), as coordenadas de \([F_3^{(4)}]^{-1}\) e a comparação dos multiplicadores continuam abertas.


## 30.26. Reticulado de levantamentos na base real integral corrigida

A AH.7.445-C15 amplia a classificação da família antiga \((\eta_2,\eta_4,u_5)\) para a base integral real corrigida \((\xi_2,\xi_4,u_5)\). Como \(\xi_2^8=\eta_2^4\), \(\xi_4^2=\eta_4\) e \(u_5^8\) já têm levantamentos unitários, basta examinar \(128\) resíduos de expoentes e \(3600\) ajustes de raízes por resíduo: \(460800\) alvos.

Os únicos resíduos admissíveis são os oito listados na AH.7.445-C15. A condição equivalente é
\[
a\equiv0\pmod2,\qquad c+a-4b\equiv0\pmod8.
\]
O reticulado é
\[
\boxed{L_{\rm real}=\langle(2,0,-2),(0,1,4),(0,0,8)\rangle}
\]
e tem índice 16 em \(\mathbb Z^3\). Para cada resíduo, os 30 ajustes admissíveis são
\[
(\epsilon,\epsilon\zeta_3^k,\epsilon\zeta_5^k,
\epsilon(-1)^{a/2+b}\zeta_{15}^k).
\]
Os três geradores têm levantamentos unitários explícitos \(P_1,P_2,P_3\) e inversos integrais; além disso, \(P_2^2P_3^{-1}=U_4=\eta_4-N\).

O reticulado AH.7.441-C15 é a interseção de \(L_{\rm real}\) com a sub-rede de coordenadas pares \((a,b)\) correspondente à família \((\eta_2,\eta_4,u_5)\). Essa interseção tem índice 2 em \(L_{\rm real}\). O índice 8 da AH.7.441 é relativo à família antiga; o índice 16 desta seção é relativo à base integral real completa. A direção não real \(\lambda=1-\zeta_{15}\) foi incorporada à classificação global na AH.7.446-C15; as coordenadas em \(\operatorname{Wh}(C_{15})\) estão na seção 30.27.


## 30.27. Transgressão de grau um na sequência de Cartan–Leray (AH.7.458-C15)

A extensão \(1\to T_i\to\Gamma_i\to C_2\to1\) é representada pelo vetor \(a_i=r_i^2\), com \(r_i(x)=H_ix+a_i/2\). Para cada covetor invariável \(\lambda\in(T_i^*)^{C_2}\), o diferencial transgressivo é
\[
d_2^{0,1}(\lambda)=\lambda(a_i)\pmod2\in H^2(C_2;\mathbb Z)\cong\mathbb Z/2.
\]
A fórmula é independente do levantamento, pois trocar \(a_i\) por \(a_i+(I+H_i)b\) altera o emparelhamento por \(2\lambda(b)\).

Bases integrais invariantes e valores:
\[
\begin{array}{c|cc|cc}
 &\lambda_1&\lambda_2&d_2(\lambda_1)&d_2(\lambda_2)\\ \hline
M_1&(1,0,1,0)&(0,3,0,1)&1&0\\
M_2&(3,0,2,0)&(0,1,0,1)&0&1\\
M_3&(3,-1,2,0)&(0,1,0,1)&1&1
\end{array}
\]
Logo \(d_2^{0,1}\) é sobrejetivo nos três casos; \(E_3^{2,0}=0\) e \(E_3^{0,1}\cong\mathbb Z^2\). O núcleo é um sub-reticulado de índice dois em \(E_2^{0,1}\). Bases integrais do núcleo, em coordenadas da base invariável, são \((2\lambda_1,\lambda_2)\) para \(M_1\), \((\lambda_1,2\lambda_2)\) para \(M_2\) e \((\lambda_1+\lambda_2,\lambda_1-\lambda_2)\) para \(M_3\). A etapa determina apenas esse diferencial, não os demais diferenciais nem os produtos cup integrais. Verificador: \`verificadores/ah7458_c15_transgressao_grau1.py\`.

## 30.28. Anulação estrutural de \(d_2^{1,1}\) (AH.7.459-C15)

O diferencial
\[
d_2^{1,1}:E_2^{1,1}\longrightarrow E_2^{3,0}=H^3(C_2;\mathbb Z)
\]
tem alvo nulo. Para o módulo trivial \(\mathbb Z\), a resolução periódica de \(C_2\) produz a sequência de co cadeias com diferenciais alternados \(0,2,0,2,\ldots\), de modo que \(H^{2k+1}(C_2;\mathbb Z)=0\) e \(H^{2k}(C_2;\mathbb Z)=\mathbb Z/2\) para \(k\ge1\). Portanto \(H^3(C_2;\mathbb Z)=0\), e \(d_2^{1,1}=0\) para as três variedades. Assim \(E_3^{1,1}=E_2^{1,1}\). Isso não determina \(d_2^{0,2}:E_2^{0,2}\to E_2^{2,1}\), que permanece como próximo alvo substantivo. Verificador: \`verificadores/ah7459_c15_d2_11_zero.py\`.

## 30.29. Diferencial \(d_2^{0,2}\) por contração com a classe de extensão (AH.7.460-C15)

A extensão \(1\to T_i\to\Gamma_i\to C_2\to1\) tem classe \(a_i=r_i^2\). Para um bivetor cohomológico invariante \(\omega\in(\Lambda^2T_i^*)^{C_2}\), o diferencial é a contração
\[
d_2^{0,2}(\omega)=[\iota_{a_i}\omega]\in
(T_i^*)^{C_2}/(I+H_i^T)T_i^*=H^2(C_2,T_i^*).
\]
Com a base exterior ordenada \(e_1^*\wedge e_2^*,e_1^*\wedge e_3^*,e_1^*\wedge e_4^*,e_2^*\wedge e_3^*,e_2^*\wedge e_4^*,e_3^*\wedge e_4^*\), bases integrais dos invariantes são:
\[
\begin{aligned}
M_1:\;&e_1^*\wedge e_3^*-3e_2^*\wedge e_3^*+e_3^*\wedge e_4^*,\quad e_1^*\wedge e_2^*;\\
M_2:\;&-3e_1^*\wedge e_2^*+2e_2^*\wedge e_3^*-2e_3^*\wedge e_4^*,\quad e_1^*\wedge e_3^*;\\
M_3:\;&-3e_1^*\wedge e_2^*+2e_2^*\wedge e_3^*+e_2^*\wedge e_4^*-2e_3^*\wedge e_4^*,\quad e_1^*\wedge e_3^*.
\end{aligned}
\]
As contrações dos primeiros geradores são, respectivamente, \((0,3,0,1)\), \((3,0,2,0)\) e \((3,0,2,1)\); as dos segundos são zero. O primeiro covetor não pertence à rede de normas \((I+H_1^T)T_1^*\), e representa a classe não nula de ordem dois em \(H^2(C_2,T_1^*)\). Já os covetores dos casos \(M_2,M_3\) são normas:
\[
(3,0,2,0)=(I+H_2^T)(0,0,1,0),\quad
(3,0,2,1)=(I+H_3^T)(0,0,1,0).
\]
Portanto \(d_2^{0,2}\) tem imagem \(\mathbb Z/2\) e núcleo de índice dois em \(M_1\), enquanto é nulo em \(M_2,M_3\). Verificador: \`verificadores/ah7460_c15_d2_02_contraction.py\`.

## 30.30. \(d_2^{2,1}\) e o alvo não nulo de \(d_2^{1,2}\) (AH.7.461-C15)

A multiplicatividade da sequência espectral, com \(u\) gerador de \(H^2(C_2;\mathbb Z)\), dá
\[
d_2^{2,1}(u\lambda)=u\,d_2^{0,1}(\lambda)
=\lambda(a_i)u^2\in H^4(C_2;\mathbb Z)\cong\mathbb Z/2.
\]
A avaliação nos covetores invariantes da AH.7.458 é não nula em cada variedade: valores \((1,0)\) para \(M_1\), \((0,1)\) para \(M_2\) e \((1,1)\) para \(M_3\). Logo \(d_2^{2,1}\) é sobrejetivo nos três casos. Como \(E_2^{2,1}\) é \((\mathbb Z/2)^2\) em \(M_1\) e \(\mathbb Z/2\) em \(M_2,M_3\), os núcleos têm ordens \(2,1,1\), respectivamente, e \(E_3^{4,0}=0\).

A auditoria do alvo de \(d_2^{1,2}:E_2^{1,2}\to E_2^{3,1}\) corrige uma simplificação indevida: \(E_2^{3,1}\) não é nulo. O cálculo
\[
H^3(C_2,T_i^*)=\ker(I+H_i^T)/(H_i^T-I)T_i^*
\]
dá \((\mathbb Z/2)^2\) para \(M_1\) e \(\mathbb Z/2\) para \(M_2,M_3\). Portanto o valor de \(d_2^{1,2}\) não é determinado por anulação do alvo e permanece em aberto. Verificador: \`verificadores/ah7461_c15_d2_21_d12.py\`.

## 30.31. \(d_2^{1,2}\) por produto cup e contração (AH.7.462-C15)

A classe de extensão \(a_i=r_i^2\in H^2(C_2,T_i)\) determina o diferencial por produto cup, seguido da contração equivariante \(\Lambda^2T_i^*\otimes T_i\to T_i^*\):
\[
d_2^{1,2}([f])=[\iota_{a_i}f]\in
\ker(I+H_i^T)/(H_i^T-I)T_i^*.
\]
Aqui \(f\in\ker(I+\Lambda^2H_i^T)\) representa uma classe de \(H^1(C_2,\Lambda^2T_i^*)\). A verificação integral confirma que as relações \((\Lambda^2H_i^T-I)T_i^*\) são enviadas à rede de cobordos do alvo, de modo que a aplicação desce aos quocientes.

Os grupos são \(E_2^{1,2}=(\mathbb Z/2)^4\), \(E_2^{3,1}=(\mathbb Z/2)^2\) para \(M_1\), e \(E_2^{1,2}=E_2^{3,1}=\mathbb Z/2\) para \(M_2,M_3\). As contrações dos geradores da rede anti-invariante geram todo o alvo em cada caso. Portanto \(d_2^{1,2}\) é sobrejetivo nas três variedades e
\[
E_3^{3,1}=0.
\]
A etapa fecha o diferencial que permanecia aberto na AH.7.461-C15; não determina todos os diferenciais nem as extensões aditivas finais. Verificador: \`verificadores/ah7462_c15_d2_12_contraction.py\`.

## 30.32. Diferencial \(d_2^{0,3}\) (AH.7.463-C15)

A contração com a classe de extensão \(a_i=r_i^2\) fornece
\[
d_2^{0,3}(\omega)=[\iota_{a_i}\omega]\in
(\Lambda^2T_i^*)^{C_2}/(I+\Lambda^2H_i^T)\Lambda^2T_i^*.
\]
As bases integrais de \(E_2^{0,3}\cong\mathbb Z^2\) são \((e_{124},e_{123})\) em \(M_1\) e \((e_{124},e_{134})\) em \(M_2,M_3\), com \(e_{ijk}=e_i^*\wedge e_j^*\wedge e_k^*\). O alvo é \((\mathbb Z/2)^2\) em \(M_1\) e zero em \(M_2,M_3\). Em \(M_1\), as contrações dos dois geradores são \(0\) e \(e_{12}\), sendo a segunda classe não nula de ordem dois. Logo a imagem é \(\mathbb Z/2\) e o núcleo tem índice dois. Em \(M_2,M_3\), \(d_2^{0,3}=0\). O cokernel entrante tem ordem dois em \(M_1\), mas a saída \(d_2^{2,2}\) também precisa ser considerada; a AH.7.468 conclui \(E_3^{2,2}=0\) nos três modelos. Verificador: \`verificadores/ah7463_c15_d2_03_contraction.py\`.

## 30.33. Diferencial \(d_2^{1,3}\) (AH.7.464-C15)

O diferencial
\[
d_2^{1,3}:H^1(C_2,\Lambda^3T_i^*)\to H^3(C_2,\Lambda^2T_i^*)
\]
é induzido pelo produto cup com a classe de extensão \(a_i\), seguido de contração. Os grupos fonte e alvo são, respectivamente, \((\mathbb Z/2)^2\to(\mathbb Z/2)^4\) em \(M_1\) e \(\mathbb Z/2\to(\mathbb Z/2)^2\) em \(M_2,M_3\). As imagens dos geradores, em coordenadas Smith do alvo, são \((0,0,0,1),(1,0,0,0)\) em \(M_1\); \((0,0,0,0),(0,0,1,0)\) em \(M_2\); e \((0,0,0,1),(0,0,0,0)\) em \(M_3\). O mapa é bem definido e injetivo nos três casos, logo \(E_3^{1,3}=0\). O cokernel entrante em \(E_2^{3,2}\) não basta para determinar \(E_3^{3,2}\); a saída \(d_2^{3,2}\) foi calculada na AH.7.467 e resulta em \(E_3^{3,2}=0\) nos três modelos. Verificador: \`verificadores/ah7464_c15_d2_13_contraction.py\`.

## 30.34. Diferencial \(d_2^{0,4}\) (AH.7.465-C15)

Como \(\det H_i=1\), a classe de volume \(e_{1234}\) gera \(E_2^{0,4}\cong\mathbb Z\). O diferencial \(d_2^{0,4}\) é a contração com a classe de extensão:
\[
d_2^{0,4}(e_{1234})=[-a_4e_{123}+a_3e_{124}-a_2e_{134}+a_1e_{234}].
\]
As redes invariantes de \(\Lambda^3T_i^*\) têm bases \((e_{123},e_{124})\) em \(M_1\) e \((e_{124},e_{134})\) em \(M_2,M_3\). As apresentações integrais por normas têm formas de Smith \((2,2)\) para \(M_1\) e \((1,2)\) para \(M_2,M_3\). Logo \(E_2^{2,3}\cong(\mathbb Z/2)^2,\mathbb Z/2,\mathbb Z/2\), respectivamente. A classe de contração tem coordenadas \((0,1)\), \((0,-1)\), \((0,-1)\) e é não nula de ordem dois em cada alvo. Assim a imagem é \(\mathbb Z/2\) nos três casos, o núcleo é \(2\mathbb Z\), e
\[
O núcleo da transgressão é \(2\mathbb Z\), portanto \(E_3^{0,4}\cong\mathbb Z\). A AH.7.468 calcula também a saída \(d_2^{2,3}\) e conclui \(E_3^{2,3}=0\) nos três modelos. Verificador: \`verificadores/ah7465_c15_d2_04_contraction.py\`.

## 30.35. Anulação estrutural de \(d_3^{0,2}\) e \(d_3^{0,3}\) (AH.7.466-C15)

Para coeficientes triviais, a resolução periódica de \(C_2\) tem diferenciais cochain \(0,2,0,2,\ldots\). Logo \(H^3(C_2;\mathbb Z)=\ker(2)/\operatorname{im}(0)=0\), de modo que \(E_3^{3,0}=0\) e \(d_3^{0,2}=0\). Além disso, a AH.7.462-C15 provou que \(d_2^{1,2}:E_2^{1,2}\to E_2^{3,1}\) é sobrejetivo nos três modelos; como \(E_2^{5,0}=H^5(C_2;\mathbb Z)=0\), segue \(E_3^{3,1}=0\). Portanto \(d_3^{0,3}=0\). Não se extrapola a fórmula de contração de \(d_2\) para diferenciais de ordem três. Permanece em aberto \(d_3^{0,4}:E_3^{0,4}\to E_3^{3,2}\). Verificador: \`verificadores/ah7466_c15_d3_zero_targets.py\`.


## 30.36. Auditoria de \(E_3^{3,2}\) e anulação de \(d_3^{0,4}\) (AH.7.467-C15)

A AH.7.464 calculou a imagem entrante \(d_2^{1,3}\), mas o cokernel dessa aplicação não é, por si só, \(E_3^{3,2}\): é necessário considerar também o núcleo do diferencial de saída \(d_2^{3,2}\). Pela periodicidade de dois da cohomologia de \(C_2\), \(d_2^{3,2}\) é identificado com \(d_2^{1,2}\), que é sobrejetivo. As ordens exatas de \(E_2^{3,2}\) e \(E_2^{5,1}\) dão núcleos de ordens \(4,2,2\), iguais às ordens das imagens entrantes da AH.7.464. Como \(d_2^2=0\), a imagem entrante está contida no núcleo; a igualdade das ordens prova que coincidem. Portanto \(E_3^{3,2}=0\) e \(d_3^{0,4}=0\). Verificador: \`verificadores/ah7467_c15_d2_32_periodicity.py\`.


## 30.37. Compilação integral de \(E_3\) até grau total quatro (AH.7.468-C15)

A AH.7.468 calculou por forma normal de Smith os mapas adicionais \(d_2^{0,2}\), \(d_2^{2,2}\) e \(d_2^{2,3}\), verificando também que as relações integrais das fontes são enviadas a cobordos nos alvos. A compilação de todos os bidegraus \(p+q\leq4\) corrige duas leituras anteriores que consideravam apenas a imagem entrante: \(E_3^{2,2}=0\) e \(E_3^{2,3}=0\) nos três modelos. Em geral, a página correta exige simultaneamente o núcleo do diferencial de saída e o quociente pela imagem do diferencial de entrada.

Os únicos termos não nulos nessa faixa são:
\[
\begin{array}{c|ccc}
(p,q)&M_1&M_2&M_3\\\hline
(0,0)&\mathbb Z&\mathbb Z&\mathbb Z\\
(0,1)&\mathbb Z^2&\mathbb Z^2&\mathbb Z^2\\
(0,2)&\mathbb Z^2&\mathbb Z^2&\mathbb Z^2\\
(1,1)&(\mathbb Z/2)^2&\mathbb Z/2&\mathbb Z/2\\
(0,3)&\mathbb Z^2&\mathbb Z^2&\mathbb Z^2\\
(1,2)&(\mathbb Z/2)^2&\mathbb Z/2&\mathbb Z/2\\
(0,4)&2\mathbb Z&2\mathbb Z&2\mathbb Z
\end{array}
\]
Nos termos livres, os índices dos núcleos em suas redes invariantes são: \((0,1)\), índice dois em todos; \((0,2)\), índices \(2,1,1\); \((0,3)\), índices \(2,1,1\); e \((0,4)\), subgrupo \(2\mathbb Z\) em todos. Como grupos abstratos, \(2\mathbb Z\cong\mathbb Z\).

A página \(E_3\) não é ainda \(H^*(M_i;\mathbb Z)\). Diferenciais posteriores que saem de termos desta faixa para graus superiores, extensões aditivas e produtos integrais continuam a exigir análise. Verificador: \`verificadores/ah7468_c15_e3_total_degree_le4.py\`.


## 30.38. Estabilização do termo superior e \(H^4\) (AH.7.469-C15)

A AH.7.468 mostrou que o único termo não nulo de grau total quatro em \(E_3\) é \(E_3^{0,4}=2\mathbb Z\cong\mathbb Z\). Para verificar sua sobrevivência, a AH.7.469 usa a periodicidade de dois para identificar \(d_2^{4,1}\) com o mapa sobrejetivo \(d_2^{2,1}\). Os núcleos de \(d_2^{4,1}\) têm ordens \(2,1,1\), iguais às ordens das imagens de \(d_2^{2,2}\) calculadas na AH.7.468. Como \(d_2^2=0\), a imagem está contida no núcleo e, por igualdade das ordens, coincide com ele. Logo \(E_3^{4,1}=0\).

Assim \(d_4^{0,4}\) tem alvo nulo; \(d_3^{0,4}\) já havia sido anulado pela AH.7.467, e \(d_5^{0,4}\) tem alvo \(E_5^{5,0}=0\), pois \(H^5(C_2;\mathbb Z)=0\). Para \(r\geq6\), não há bidegrau de destino. Não existem diferenciais entrando em \(E_r^{0,4}\). Portanto \(E_\infty^{0,4}=2\mathbb Z\cong\mathbb Z\). Como os demais termos de grau total quatro são nulos, a filtração de \(H^4\) tem um único quociente graduado não nulo:
\[
H^4(M_1;\mathbb Z)\cong H^4(M_2;\mathbb Z)\cong H^4(M_3;\mathbb Z)\cong\mathbb Z.
\]
A conclusão é compatível com a orientabilidade das variedades e foi obtida pela sequência de Cartan–Leray. Verificador: \`verificadores/ah7469_c15_top_degree_h4.py\`.


## 30.39. Grupos abelianos de cohomologia integral (AH.7.470-C15)

As etapas AH.7.468–469 estabilizam todos os termos da sequência de Cartan–Leray que contribuem nos graus totais de zero a quatro. Os termos sobreviventes em graus um a quatro são \(E_\infty^{0,1}\cong\mathbb Z^2\), \(E_\infty^{0,2}\cong\mathbb Z^2\), \(E_\infty^{1,1}\cong T_i\), \(E_\infty^{0,3}\cong\mathbb Z^2\), \(E_\infty^{1,2}\cong T_i\) e \(E_\infty^{0,4}\cong\mathbb Z\), onde \(T_1=(\mathbb Z/2)^2\) e \(T_2=T_3=\mathbb Z/2\). Todos os demais termos nesses graus são nulos.

As filtrações de \(H^2\) e \(H^3\) produzem extensões de \(T_i\) por \(\mathbb Z^2\). Como o quociente é livre, as extensões se cindem como grupos abelianos, sem escolha canônica. Portanto:
\[
\begin{array}{c|ccc}
&M_1&M_2&M_3\\\hline
H^0&\mathbb Z&\mathbb Z&\mathbb Z\\
H^1&\mathbb Z^2&\mathbb Z^2&\mathbb Z^2\\
H^2&\mathbb Z^2\oplus(\mathbb Z/2)^2&\mathbb Z^2\oplus\mathbb Z/2&\mathbb Z^2\oplus\mathbb Z/2\\
H^3&\mathbb Z^2\oplus(\mathbb Z/2)^2&\mathbb Z^2\oplus\mathbb Z/2&\mathbb Z^2\oplus\mathbb Z/2\\
H^4&\mathbb Z&\mathbb Z&\mathbb Z
\end{array}
\]
Esta é a estrutura aditiva integral, não o anel: os produtos cup envolvendo classes de torção e os quadrados de classes de grau dois permanecem por calcular. Verificador: \`verificadores/ah7470_c15_additive_cohomology.py\`.


## 30.40. Produto cup dos geradores livres de \(H^1\) (AH.7.471-C15)

Para os pares de geradores de \(H^1\) determinados na AH.7.458, a AH.7.471 calcula o produto exterior na rede invariante \(\Lambda^2T_i^*\) e impõe a condição de estar no núcleo integral de \(d_2^{0,2}\), isto é, que a contração pertença à imagem da norma \((I+H_i^T)\mathbb Z^4\) no reticulado invariante. O denominador é a norma aplicada ao módulo inteiro, não apenas ao subreticulado invariante. A condição é resolvida por Smith e Hermite, não por anulação da contração como vetor integral.

Com a correção da rede-norma registrada em AH.568, as coordenadas da projeção de \(x_1\smile x_2\) são \((1,6)\), \((-2,6)\) e \((2,-6)\), para \(M_1,M_2,M_3\), respectivamente. A projeção é primitiva apenas em M1; em M2/M3 é duas vezes uma classe primitiva. Em todos os casos gera a linha exterior racional, compatível com AH.7.456.

O resultado é apenas a projeção para \(H^2/T_i\cong E_\infty^{0,2}\). A possível componente em \(T_i\), bem como os quadrados \(x_1^2,x_2^2\), não foi determinada. Em grau um, a anticomutatividade graduada não permite descartar esses quadrados, pois eles podem ser 2-torção. Verificador: \`verificadores/ah7471_c15_cup_h1_h1.py\`.


## 30.41. Quadrados de classes de \(H^1\) (AH.7.472-C15)

A AH.7.472 prova que todo \(x\in H^1(M_i;\mathbb Z)\) satisfaz \(x^2=0\). A redução \(\bar x\in H^1(M_i;\mathbb Z/2)\) levanta a coeficientes \(\mathbb Z/4\), de modo que \(Sq^1(\bar x)=0\); como \(Sq^1\) coincide com o quadrado para classes de grau um, a redução de \(x^2\) é zero. Logo \(x^2\in2H^2\). Por comutatividade graduada, \(2x^2=0\). Como \(H^2\cong\mathbb Z^2\oplus T_i\) e \(T_i\) tem expoente dois, \(2H^2\cap H^2[2]=0\), forçando \(x^2=0\).

Assim, todos os quadrados de classes de grau um são nulos nos três modelos. Isso não determina a componente torsional do produto cruzado \(x_1\smile x_2\), cuja projeção livre foi calculada na AH.7.471. Verificador: \`verificadores/ah7472_c15_h1_squares_zero.py\`.


## 30.42. Diagnóstico de Bockstein da torção em \(H^2\) (AH.7.473-C15)

A AH.7.473 aplica o teorema dos coeficientes universais à estrutura integral determinada na AH.7.470. Com \(T_1=(\mathbb Z/2)^2\) e \(T_2=T_3=\mathbb Z/2\), as dimensões de cohomologia módulo dois são:
\[
\begin{array}{c|ccc}
&M_1&M_2&M_3\\\hline
\dim H^1(-;\mathbb F_2)&4&3&3\\
\dim H^2(-;\mathbb F_2)&6&4&4\\
\dim H^3(-;\mathbb F_2)&4&3&3
\end{array}
\]
As imagens das reduções integrais têm dimensões \(2\) em grau um e \(4,3,3\) em grau dois. Os Bocksteins de \(H^1(-;\mathbb F_2)\) e \(H^2(-;\mathbb F_2)\) têm imagem \(T_i\), respectivamente em \(H^2(-;\mathbb Z)\) e \(H^3(-;\mathbb Z)\).

A componente torsional de \(x_1\smile x_2\) é detectável pela redução módulo dois, porque \(T_i\) injeta em \(H^2(-;\mathbb F_2)\) pela sequência universal. Entretanto, as dimensões não determinam o produto \(\bar x_1\smile\bar x_2\). É necessária uma computação de cociclos ou de um modelo celular para obter essa multiplicação. Verificador: \`verificadores/ah7473_c15_bockstein_mod2_dimensions.py\`.


## 30.43. Mapa completo \(H^1\otimes H^1\to H^2\) (AH.7.474-C15)

As etapas AH.471–472 determinam que \(x_1^2=x_2^2=0\) e que \(z_i=x_1\smile x_2\) tem projeção livre não nula, logo ordem infinita. Pela comutatividade graduada, \(x_2\smile x_1=-z_i\). A imagem do mapa cup em grau (1,1) é \(\mathbb Z z_i\cong\mathbb Z\), e o núcleo é gerado por \(x_1\otimes x_1\), \(x_1\otimes x_2+x_2\otimes x_1\) e \(x_2\otimes x_2\). A projeção livre tem divisibilidade 1, 2 e 2 em M1, M2 e M3; a componente torsional foi determinada em AH.501–502. Verificador: \`verificadores/ah7474_c15_cup_map_structure.py\`.


## 30.43-A. Representante explícito do produto cup (AH.7.475-C15)

A AH.7.475 explicita os homomorfismos \(\varphi,\psi:\Gamma_i\to\mathbb Z\) que representam os dois geradores livres de \(H^1\). Na extensão cristalográfica \(g^2=T(a_i)\), o valor em \(g\) é forçado a ser \(x(a_i)/2\), e não pode ser arbitrariamente posto igual a zero. Os vetores completos nos geradores \((T_1,T_2,T_3,T_4,g)\) são:
\[
M_1:\ (2,0,2,0,1),\ (0,3,0,1,0);
\quad M_2:\ (3,0,2,0,0),\ (0,2,0,2,1);
\]
\[
M_3:\ (3,0,2,1,1),\ (3,-2,2,-1,1).
\]
O produto é representado pelo cociclo de grupo \(c(u,v)=\varphi(u)\psi(v)\). A etapa verifica exatamente seus valores nos pares de geradores. Ainda falta reduzir esse cociclo por cobordos num complexo finito equivalente para extrair a componente em \(T_i\). Verificador: \`verificadores/ah7475_c15_explicit_cup_cocycle.py\`.


## 30.44. Cociclo cup na lei de grupo completa (AH.7.476-C15)

Na forma normal \((v,\epsilon)=T(v)g^\epsilon\), a multiplicação é
\[
(v,\epsilon)(w,\delta)=
(v+H^\epsilon w+\epsilon\delta a,\epsilon+\delta\bmod2).
\]
Para covetores invariantes \(x,y\), com \(p=x(a)/2\) e \(q=y(a)/2\), os homomorfismos são \(\varphi(v,\epsilon)=x(v)+\epsilon p\) e \(\psi(v,\epsilon)=y(v)+\epsilon q\). O produto cup é representado em todos os pares de elementos por \(c(g,h)=\varphi(g)\psi(h)\). A identidade de cociclo decorre da aditividade dos dois homomorfismos. O verificador audita a lei de grupo e essa identidade em 74.088 triplas de formas normais por modelo. Isso não calcula ainda a classe módulo cobordos nem a componente torsional. Verificador: \`verificadores/ah7476_c15_full_group_cup_cocycle.py\`.


## 30.45. Restrição ao toro e invisibilidade da torção (AH.7.477-C15)

A restrição do cociclo \(c(g,h)=\varphi(g)\psi(h)\) ao subgrupo de translações \(N=\mathbb Z^4\) é \(c(v,w)=x(v)y(w)\). Sua antissimetrização representa \(x\wedge y\in H^2(T^4;\mathbb Z)\cong\mathbb Z^6\), recuperando a parcela livre identificada na AH.471. Como \(H^2(T^4;\mathbb Z)\) é livre, toda classe torsional de \(H^2(M_i;\mathbb Z)\) se anula sob essa restrição. Portanto, a componente torsional exige um cálculo que retenha a extensão afim \(g^2=T(a_i)\); cálculos apenas no toro não podem resolvê-la. Verificador: \`verificadores/ah7477_c15_translation_restriction.py\`.


## 30.46. Filtração de Cartan–Leray em grau dois (AH.7.478-C15)

A filtração da sequência espectral, após as diferenciais homologadas nas AH.457–470, fornece
\[
0\longrightarrow T_i\longrightarrow H^2(M_i;\mathbb Z)
\xrightarrow{\mathrm{res}}\mathbb Z^2\longrightarrow0,
\]
com \(T_1=(\mathbb Z/2)^2\) e \(T_2=T_3=\mathbb Z/2\). A sequência cinde abstratamente porque o quociente é livre, mas não possui cisão canônica determinada pelos dados associados graduados. Portanto, conhecer a projeção livre primitiva de \(x_1\smile x_2\) não determina seu levantamento torsional. A etapa explicita a ambiguidade que o cálculo celular deverá resolver. Verificador: \`verificadores/ah7478_c15_cl_filtration_degree2.py\`.


## 30.47. Restrição ao subgrupo afim cíclico (AH.7.479-C15)

O gerador afim \(g\) satisfaz \(g^2=T(a_i)\), de modo que \(\langle g,T(a_i)\rangle=\langle g\rangle\cong\mathbb Z\), e não \(\mathbb Z^2\). Para os representantes de \(H^1\) usados em AH.476, os valores são \(p=x(a_i)/2,q=y(a_i)/2\): M1 \((1,0)\), M2 e M3 \((0,1)\). Assim, uma das duas homomorfias se anula no subgrupo cíclico e o produto cup restringe-se a zero. Independentemente disso, \(H^2(\mathbb Z;\mathbb Z)=0\). O cálculo confirma que a relação afim isolada não detecta a componente torsional global. Verificador: \`verificadores/ah7479_c15_affine_subgroup_restriction.py\`.


## 30.48. Restrição a subgrupo fixo de posto dois (AH.7.480-C15)

Escolhendo \(b_i\) independente de \(a_i\) na rede fixa de \(H_i\), o subgrupo \(\langle g,T(b_i)\rangle\) é \(\mathbb Z^2\). A avaliação do produto cup na base ordenada \((g,T(b_i))\) é \(p\,y(b_i)-q\,x(b_i)\), com \(p=x(a_i)/2\), \(q=y(a_i)/2\). Os valores exatos são M1: \(1\), M2: \(-2\), M3: \(2\). A etapa corrige também o sinal de \(q\) em M3 na AH.479: \(q=-1\), não \(+1\). As restrições são detectáveis, mas não determinam isoladamente a componente torsional global. Verificador: \`verificadores/ah7480_c15_rank2_subgroup_cup.py\`.


## 30.49. Funcional de restrição na rede fixa completa (AH.7.481-C15)

A rede fixa integral \(\Lambda_i^+=\ker(H_i-I)\cap\mathbb Z^4\) tem bases \(e_3,e_4\) em M1 e \(e_2,e_3\) em M2/M3. O funcional \(\ell_i(b)=p\,y(b)-q\,x(b)\), com \(p=x(a_i)/2,q=y(a_i)/2\), representa a avaliação do cup em \((g,T(b))\). Suas coordenadas são \((0,1),(0,-2),(0,2)\), respectivamente. Assim, sua imagem é \(\mathbb Z\) em M1 e \(2\mathbb Z\) em M2/M3. Isso não determina a componente torsional global. Verificador: \`verificadores/ah7481_c15_full_fixed_lattice_cup.py\`.


## 30.50. Núcleo e conúcleo do funcional de restrição (AH.7.482-C15)

Na base integral \(B_i=(a_i,b_i)\) da rede fixa, o funcional da AH.481 tem coordenadas \((0,1),(0,-2),(0,2)\). Seu núcleo é \(\mathbb Z a_i\) em todos os modelos; as imagens são \(\mathbb Z,2\mathbb Z,2\mathbb Z\), e os conúcleos, respectivamente, \(0,\mathbb Z/2,\mathbb Z/2\). O fator dois é uma obstrução à sobrejetividade do funcional na rede fixa, não uma identificação automática com a torção de \(H^2\). Verificador: \`verificadores/ah7482_c15_restriction_kernel_cokernel.py\`.


## 30.51. Invisibilidade da torção sob restrições a subgrupos de posto dois (AH.7.483-C15)

Toda restrição \(H^2(M_i;\mathbb Z)\to H^2(B\mathbb Z^2;\mathbb Z)\cong\mathbb Z\) anula a torção, pois qualquer homomorfismo de um grupo de torção para \(\mathbb Z\) é nulo. Portanto, os ideais-imagem \(\mathbb Z,2\mathbb Z,2\mathbb Z\) das AH.480–482 informam a parte livre e não identificam a componente torsional do produto cup. Refinar apenas essas restrições não resolve a ambiguidade: será necessário um cálculo global de cochains/cobordos ou um alvo com torção. Verificador: \`verificadores/ah7483_c15_torsion_invisibility_restrictions.py\`.


## 30.52. Avaliação do cociclo em 2-ciclos de relações (AH.7.484-C15)

**Correção de auditoria:** A etapa anterior descrevia indevidamente caminhos de conjugação e quadrado como ciclos. A versão corrigida restringe-se aos seis ciclos bar genuínos de comutadores, com correções explícitas para os termos inversos. Na ordem (12),(13),(14),(23),(24),(34), as avaliações são M1 ((6,0,2,-6,0,2)), M2 ((6,0,6,-4,0,4)), M3 ((-6,0,-6,4,2,-4)). Ainda faltam as relações de 3-cadeias e uma base integral de (H_2).


## 30.53. Coinvariantes de \(H_2(T^4;\mathbb Z)\) (AH.7.485-C15)

A ação linear \(H_i\) induz \(\Lambda^2H_i\) na base dos seis produtos \(e_j\wedge e_k\). O cokernel de \(I-\Lambda^2H_i\), calculado por divisores determinantes, é \(\mathbb Z^2\oplus(\mathbb Z/2)^4\) em M1 e \(\mathbb Z^2\oplus(\mathbb Z/2)^2\) em M2/M3. O funcional \(x\wedge y\), com coordenadas iguais às avaliações da AH.484, anula a rede de relações e desce aos coinvariantes. Esse é o termo \(E^2_{0,2}\), não o \(H_2\) total do quociente; diferenciais e extensões permanecem por calcular. Verificador: \`verificadores/ah7485_c15_h2_torus_coinvariants.py\`.


## 30.54. Termo \(E^2_{2,1}\) da sequência homológica (AH.7.486-C15)

A resolução periódica de \(C_2\) identifica \(E^2_{2,1}=H_2(C_2;\mathbb Z^4)=\ker(I+H_i)/\operatorname{im}(H_i-I)\). O cálculo integral fornece \((\mathbb Z/2)^2\) em M1 e \(\mathbb Z/2\) em M2/M3. O vetor afim \(a_i\) não altera esse termo inicial, mas participa da extensão e pode afetar \(d_2:E^2_{2,1}\to E^2_{0,2}\). A diferencial ainda não foi calculada. Verificador: \`verificadores/ah7486_c15_homological_e2_21.py\`.


## 30.55. Classe da extensão afim em \(H^2(C_2;\mathbb Z^4)\) (AH.7.487-C15)

O grupo classificador é \(\ker(H_i-I)/\operatorname{im}(I+H_i)\). Em bases integrais das redes fixas, as matrizes de relações são \(Q_1=\left(\begin{smallmatrix}2&0&2&0\\0&6&0&2\end{smallmatrix}\right)\), \(Q_2=\left(\begin{smallmatrix}0&2&0&2\\3&0&2&0\end{smallmatrix}\right)\), \(Q_3=\left(\begin{smallmatrix}0&2&0&2\\3&0&2&1\end{smallmatrix}\right)\). Os grupos são \((\mathbb Z/2)^2,\mathbb Z/2,\mathbb Z/2\), respectivamente. Em cada caso, \(a_i\) tem coordenadas \((1,0)\), não pertence à imagem de \(Q_i\), mas o dobro pertence. Logo, a classe afim tem ordem exatamente dois. A fórmula da diferencial homológica \(d_2\) ainda não foi estabelecida. Verificador: \`verificadores/ah7487_c15_affine_extension_class.py\`.


## 30.56. Diferencial \(d_2\) homológica por cap com a classe afim (AH.7.488-C15)

A diferencial \(d_2:H_2(C_2;L)\to H_0(C_2;\Lambda^2L)\) é proposta pela fórmula \([u]\mapsto[a_i\wedge u]\), onde \(a_i\) representa a classe de extensão afim. A identidade de descida tem sinal
\[
a_i\wedge(H_i-I)v=-(I-\Lambda^2H_i)(a_i\wedge v),
\]
pois \(H_i a_i=a_i\). O verificador calcula os cokernels por Smith: \(E^3_{0,2}\cong\mathbb Z^2\oplus(\mathbb Z/2)^2\) em M1 e \(\mathbb Z^2\oplus\mathbb Z/2\) em M2/M3. O invariante completo de Smith em M3 é \((1,1,1,2)\), não apenas \((2)\). A identificação espectral da fórmula ainda requer derivação por cadeias; os cálculos de matriz não substituem essa prova. Verificador: \`verificadores/ah7488_c15_homological_d2_affine_cap.py\`.




## 30.57. Auditoria condicional da linha \(q=0\) (AH.7.489-C15)

A hipótese de que \(d_2:E^2_{3,0}\to E^2_{1,1}\) envia o gerador à classe afim \([a_i]\) produz os quocientes registrados no diário. Contudo, a identificação da diferencial não foi derivada em nível de cadeias e permanece condicional. Em particular, não se declara \(E^3_{3,0}=0\), nem se elimina \(d_3\). A dualidade integral de Poincaré e o teorema dos coeficientes universais impõem as restrições de torção detalhadas na AH.490. Verificador: \`verificadores/ah7489_c15_d2_killing_e3_30.py\`.


## 30.58. Comparação com Poincaré e ressalva sobre extensões (AH.7.490-C15)

Pela dualidade integral, \(H_2(M_i;\mathbb Z)\cong H^2(M_i;\mathbb Z)\), e por UCT, \(\operatorname{Tor}H^2(M_i;\mathbb Z)\cong\operatorname{Tor}H_1(M_i;\mathbb Z)\). Os tipos esperados são \((\mathbb Z/2)^2\) em M1 e \(\mathbb Z/2\) em M2/M3. Eles coincidem numericamente com a torção do termo candidato \(E^3_{0,2}\) de AH.488. Essa coincidência não prova que \(d_3=0\): uma diferencial posterior pode reduzir a torção de \(E^3_{0,2}\), e o quociente \(E^\infty_{1,1}\) pode participar de uma extensão que absorva parte finita na rede livre. Logo, Poincaré/UCT não determinam por si só as diferenciais nem a extensão final. Também não confirmam nem refutam a hipótese condicional de AH.489. Verificador: \`verificadores/ah7490_c15_poincare_spectral_constraints.py\`.

## 30.59. Abelianização independente da apresentação afim (AH.7.491-C15)

A abelianização da apresentação \(\langle T(e_j),g\mid gT(v)g^{-1}=T(H_iv),\,g^2=T(a_i)\rangle\) é o cokernel da matriz \(5\times5\) com bloco superior esquerdo \(H_i-I\), última coluna \(-a_i\) nas quatro primeiras linhas e entrada final \(2\). As formas normais de Smith são \((1,2,2)\) em M1 e \((1,1,2)\) em M2/M3. Portanto \(H_1(M_1)\cong\mathbb Z^2\oplus(\mathbb Z/2)^2\) e \(H_1(M_2)\cong H_1(M_3)\cong\mathbb Z^2\oplus\mathbb Z/2\). O cálculo confirma independentemente a torção usada na auditoria de Poincaré. Verificador: \`verificadores/ah7491_c15_affine_abelianization.py\`.


## 30.60. Classificação algébrica da extensão final de \(H_2\) (AH.7.492-C15)

Se a filtração produzir \(0\to A\to H_2\to\mathbb Z/2\to0\), com \(A=\mathbb Z^2\oplus(\mathbb Z/2)^r\), então \(\operatorname{Ext}^1(\mathbb Z/2,A)=A/2A\). Representando a classe por \(\alpha=(p,q,\epsilon_1,\ldots,\epsilon_r)\), a apresentação do grupo médio inclui \(2z=\alpha\). A enumeração por Smith de todas as \(2^{2+r}\) classes, para \(r=1,2\), mostra que a torção do grupo médio permanece exatamente \((\mathbb Z/2)^r\) se e somente se \((p,q)\neq(0,0)\). Se a projeção livre é nula, surge torção adicional ou um fator \(\mathbb Z/4\). Assim, a dualidade/UCT exige projeção não nula na parte livre sempre que o quociente \(E^\infty_{1,1}\cong\mathbb Z/2\) sobreviver e o subgrupo \(A\) já tiver a torção esperada. Isso classifica possibilidades abstratas, não determina a classe geométrica efetiva. Verificador: \`verificadores/ah7492_c15_h2_extension_classification.py\`.


## 30.61. Órbitas das extensões sob automorfismos (AH.7.493-C15)

Para \(A=\mathbb Z^2\oplus(\mathbb Z/2)^r\), as classes em \(\operatorname{Ext}^1(\mathbb Z/2,A)\cong A/2A\) dividem-se em três órbitas sob \(\operatorname{Aut}(A)\): (i) projeção livre não nula, com tamanho \(3\cdot2^r\), cujo grupo médio é \(\mathbb Z^2\oplus(\mathbb Z/2)^r\); (ii) projeção livre nula e componente torsional não nula, com tamanho \(2^r-1\), cujo grupo médio é \(\mathbb Z^2\oplus\mathbb Z/4\oplus(\mathbb Z/2)^{r-1}\); (iii) classe nula, com tamanho um, cujo grupo médio é \(\mathbb Z^2\oplus(\mathbb Z/2)^{r+1}\). Para \(r=1\), os tamanhos são \(6,1,1\); para \(r=2\), \(12,3,1\). A classificação é abstrata e não identifica a classe geométrica realizada. Verificador: \`verificadores/ah7493_c15_extension_aut_orbits.py\`.


## 30.62. Ação matricial explícita dos automorfismos nas extensões (AH.7.494-C15)

Módulo \(2A\), com \(A=\mathbb Z^2\oplus(\mathbb Z/2)^r\), uma classe é \((x,e)\in\mathbb F_2^2\oplus\mathbb F_2^r\). Os automorfismos induzidos relevantes têm forma em blocos \(\left(\begin{smallmatrix}P&0\\C&Q\end{smallmatrix}\right)\), com \(P\in GL_2(\mathbb F_2)\), \(Q\in GL_r(\mathbb F_2)\) e \(C\in M_{r\times2}(\mathbb F_2)\), agindo por \((x,e)\mapsto(Px,Qe+Cx)\). Se \(x\neq0\), a ação transitiva de \(P\) e a liberdade de \(C\) dão uma órbita de tamanho \(3\cdot2^r\). Se \(x=0\), restam as duas órbitas de \(GL_r\) em \(e\): zero e não zero. Isso prova os tamanhos \(6,1,1\) para \(r=1\) e \(12,3,1\) para \(r=2\). Verificador: \`verificadores/ah7494_c15_explicit_aut_action.py\`. A classe geométrica realizada segue em aberto.


## 30.63. Sobre-rede de índice dois na órbita livre-acoplada (AH.7.495-C15)

Na órbita livre-acoplada, uma mudança unimodular de base leva a classe a \((1,0,0,\ldots,0)\). A extensão pode ser apresentada por \(2z=e_1\). Na parte livre, a inclusão da rede inicial na rede total tem matriz \(J=\left(\begin{smallmatrix}2&0\\0&1\end{smallmatrix}\right)\), determinante \(2\) e forma normal de Smith \((1,2)\). Portanto, a rede inicial tem índice dois na rede total, enquanto a torção \((\mathbb Z/2)^r\) é preservada. Trata-se da forma normal abstrata, não da identificação geométrica da inclusão. Verificador: \`verificadores/ah7495_c15_index_two_overlattice.py\`.


## 30.64. Reconstrução integral de \(H_2\) (AH.7.496–497-C15)

A seção \(s(1)=1,s(h)=g\) da extensão cristalográfica tem cociclo normalizado \(f(h,h)=a\). No complexo bar normalizado, o cap-produto com \(f\) envia o gerador de \(H_3(C_2;\mathbb Z)\) representado por \([h|h|h]\) à classe \(a[h]\in H_1(C_2;L)\). Como \([a]\) tem ordem exatamente dois nos três modelos, \(d_2:E^2_{3,0}\to E^2_{1,1}\) é injetiva. Assim \(E^3_{3,0}=0\), eliminando a possível \(d_3\) para \(E^3_{0,2}\).

A filtração final em grau dois é
\[
0\to E^\infty_{0,2}\to H_2(M_i;\mathbb Z)\to E^\infty_{1,1}\to0,
\]
com \(E^\infty_{0,2}=E^3_{0,2}\), \(E^\infty_{1,1}=\mathbb Z/2\) em M1 e zero em M2/M3. Em M1, dualidade integral e UCT exigem \(\operatorname{Tor}H_2=\operatorname{Tor}H_1=(\mathbb Z/2)^2\). Como \(E^\infty_{0,2}\) já tem essa torção, a extensão deve ser livre-acoplada (AH.492), com inclusão de índice dois na parte livre. Em M2/M3 não há extensão adicional. Portanto:
\[
H_2(M_1;\mathbb Z)\cong\mathbb Z^2\oplus(\mathbb Z/2)^2,\qquad
H_2(M_2;\mathbb Z)\cong H_2(M_3;\mathbb Z)\cong\mathbb Z^2\oplus\mathbb Z/2.
\]
A classe geométrica concreta da sobre-rede de M1 não foi escolhida; o tipo abstrato da extensão está determinado. Verificadores: \`ah7496_c15_chain_level_d2.py\`, \`ah7497_c15_reconstruct_h2.py\`.


## 30.65. Detecção módulo dois da componente torsional do produto cup (AH.7.498-C15)

Como \(H^2(M_i;\mathbb Z)=\mathbb Z^2\oplus T_i\), com \(T_1=(\mathbb Z/2)^2\) e \(T_2=T_3=\mathbb Z/2\), e \(\operatorname{Tor}H^3(M_i;\mathbb Z)\cong T_i\), a sequência de coeficientes fornece
\[
0\to H^2(M_i;\mathbb Z)/2\to H^2(M_i;\mathbb F_2)\xrightarrow{\beta}H^3(M_i;\mathbb Z)[2]\to0.
\]
Assim, \(\dim_{\mathbb F_2}H^2(M_1;\mathbb F_2)=6\) e \(\dim H^2(M_2;\mathbb F_2)=\dim H^2(M_3;\mathbb F_2)=4\). A redução módulo dois é injetiva sobre \(H^2(M_i;\mathbb Z)[2]\), pois seu núcleo é \(2H^2\), que não intersecta a 2-torção não trivial quando não há 4-torção. Portanto a componente torsional de \(x_1\smile x_2\), se não nula, será detectada na redução. Ainda é necessário calcular o produto \(\bar x_1\smile\bar x_2\) para identificá-la. Verificador: \`verificadores/ah7498_c15_mod2_torsion_detection.py\`.


## 30.66. Paridade das avaliações bar e Bockstein do produto (AH.7.499-C15)

Nas seis classes de comutadores que são ciclos bar genuínos (AH.484), as avaliações integrais do cociclo cup são pares em todos os modelos: M1 \((6,0,2,-6,0,2)\), M2 \((6,0,6,-4,0,4)\), M3 \((-6,0,-6,4,2,-4)\). Logo essas seis avaliações reduzem a zero em \(\mathbb F_2\). Isso não prova que a classe global módulo dois seja nula, pois não se demonstrou que os ciclos listados geram \(H_2(M_i;\mathbb F_2)\).

Além disso, para \(x,y\in H^1(M_i;\mathbb Z)\), AH.472 dá \(x^2=y^2=0\). Como \(Sq^1(\rho x)=\rho(x^2)\), \(Sq^1(\rho y)=\rho(y^2)\), a fórmula de Cartan implica
\[
Sq^1(\rho x\smile\rho y)=0.
\]
Assim, o Bockstein mod dois do produto é nulo. Isso é compatível com a existência do levantamento integral \(x\smile y\), mas não determina sua componente torsional. Verificador de paridade: \`verificadores/ah7499_c15_cup_mod2_parity.py\`.


## 30.67. UCT homológica e as classes adicionais módulo dois (AH.7.500-C15)

A sequência universal de coeficientes para homologia é
\[
0\to H_2(M_i;\mathbb Z)\otimes\mathbb F_2
\to H_2(M_i;\mathbb F_2)
\to \operatorname{Tor}_1(H_1(M_i;\mathbb Z),\mathbb F_2)\to0.
\]
As dimensões resultantes são 6 em M1 e 4 em M2/M3. A imagem da redução de ciclos integrais tem dimensão 4 em M1 e 3 em M2/M3; o quociente adicional tem dimensões 2 e 1, respectivamente. Portanto, os seis ciclos bar integrais da AH.484, mesmo se gerassem toda a imagem integral, não cobririam a contribuição \(\operatorname{Tor}(H_1,\mathbb F_2)\). Para determinar o produto cup global, é necessário construir representantes explícitos dessa contribuição adicional e avaliá-los. Verificador: \`verificadores/ah7500_c15_uct_homology_mod2.py\`.


## 30.68. Representantes Tor e componente torsional do produto cup (AH.7.501-C15)

A contribuição \(\operatorname{Tor}(H_1(M_i;\mathbb Z),\mathbb F_2)\) foi representada por cadeias bar explícitas. Para \(q\) com \(Hq\equiv q\pmod2\), toma-se \(z=(q-Hq)/2\). Os representantes são: M1, \(q=e_1,e_2\); M2, \(q=e_4\); M3, \(q=e_1+e_4\). As classes \(z\) formam bases da 2-torção de \(H_1\), e a construção bar fornece cadeias \(B_q\) com \(\partial B_q=2\sum_i z_i[T(e_i)]\). Logo \(\bar B_q\) representa os geradores adicionais da UCT em \(H_2(M_i;\mathbb F_2)\).

A avaliação do cociclo \(c(u,v)=\varphi(u)\psi(v)\) nesses representantes é M1: \(0,3\); M2: \(0\); M3: \(-24\). As paridades são M1 \((0,1)\), M2 \((0)\), M3 \((0)\). Pelo pareamento UCT natural, a componente torsional integral de \(x_1\smile x_2\) é não nula em M1 e nula em M2/M3. Em M1, ela é detectada no segundo gerador Tor da base escolhida. A projeção livre permanece a de AH.471. Verificador: \`verificadores/ah7501_c15_tor_bar_cup.py\`.

**Estado:** componente torsional de \(x_1\smile x_2\) determinada; os demais produtos ainda precisam ser calculados.


## 30.69. Mapa cup integral completo em grau (1,1) (AH.7.502-C15)

Com base \((x_1,x_2)\) de \(H^1(M_i;\mathbb Z)\cong\mathbb Z^2\), os quadrados são nulos e \(x_2x_1=-x_1x_2\). As coordenadas de \(x_1x_2\), combinando a projeção livre de AH.471 e a componente torsional dual de AH.501, são:
- M1: livre \((1,6)\), torção \((0,1)\in(\mathbb Z/2)^2\);
- M2: livre \((-2,6)\), torção \(0\in\mathbb Z/2\);
- M3: livre \((2,-6)\), torção \(0\in\mathbb Z/2\).

Assim, para \(u=ax_1+bx_2\) e \(v=cx_1+dx_2\),
\[
u\smile v=(ad-bc)(x_1\smile x_2).
\]
O mapa \(H^1\otimes H^1\to H^2\) tem imagem infinita cíclica, pois a projeção livre de \(x_1x_2\) é primitiva e não nula. Seu núcleo é gerado por \(x_1\otimes x_1\), \(x_1\otimes x_2+x_2\otimes x_1\) e \(x_2\otimes x_2\). A componente torsional de M1 é expressa na base dual à base Tor de AH.501. Verificador: \`verificadores/ah7502_c15_complete_h1_cup_map.py\`.

**Limite:** estão determinados todos os produtos de dois elementos de \(H^1\); produtos envolvendo graus superiores permanecem em aberto.


## 30.70. Restrições estruturais para \(H^1\times H^2\to H^3\) (AH.7.503-C15)

Nos três modelos, \(H^1\cong\mathbb Z^2\), \(H^2\cong\mathbb Z^2\oplus T_i\) e \(H^3\cong\mathbb Z^2\oplus T_i\), onde \(T_1=(\mathbb Z/2)^2\) e \(T_2=T_3=\mathbb Z/2\). Se \(\tau\in\operatorname{Tor}H^2\), então \(2\tau=0\), e para qualquer \(\alpha\in H^1\):
\[
2(\alpha\smile\tau)=\alpha\smile(2\tau)=0.
\]
Portanto, o produto de \(H^1\) com a torção de \(H^2\) cai na torção de \(H^3\) e é bilinear sobre \(\mathbb F_2\). Para a parte livre, cada gerador de \(H^1\) induz uma matriz inteira \(2\times2\) entre as partes livres de \(H^2\) e \(H^3\), além de possíveis resíduos torsionais quando o segundo argumento é livre.

Os dados aditivos não determinam essas matrizes. A etapa não atribui valores numéricos sem cociclos de grau dois e avaliações em cadeias de grau três. Verificador: \`verificadores/ah7503_c15_h1_h2_structural_constraints.py\`.


## 30.71. Anulação de \(H^1\smile z\) para \(z=x_1\smile x_2\) (AH.7.504-C15)

Defina \(z=x_1\smile x_2\in H^2(M_i;\mathbb Z)\). Como AH.472 prova \(x_1^2=x_2^2=0\), associatividade e anticomutatividade dão
\[
x_1\smile z=(x_1^2)\smile x_2=0,\qquad
x_2\smile z=-x_1\smile(x_2^2)=0.
\]
Isso vale nos três modelos, inclusive para a componente torsional de \(z\) em M1. A conclusão cobre apenas a classe específica \(z\); os produtos com o outro gerador livre de \(H^2\) e com os geradores torsionais independentes permanecem em aberto. Verificador: \`verificadores/ah7504_c15_h1_cup_z_vanish.py\`.


## 30.72. Forma de interseção: normalização unimodular (AH.7.505-C15)

Como \(M_i\) é fechada, conexa e orientável de dimensão quatro, a forma de interseção no reticulado livre \(L_i=H^2(M_i;\mathbb Z)/\operatorname{Tor}\) é simétrica e unimodular. A classe \(\bar z\), projeção livre de \(z=x_1x_2\), é primitiva e isotrópica: \(z^2=0\) por AH.504. Portanto existe \(w\in L_i\) com \(\bar z\cdot w=1\); a dupla \((\bar z,w)\) é base integral, pois sua matriz de Gram tem determinante \(-1\). Assim,
\[
Q_i=\begin{pmatrix}0&1\\1&m_i\end{pmatrix},\quad m_i\in\mathbb Z.
\]
A assinatura é \((1,1)\). A paridade de \(m_i\), que distingue forma par de ímpar, não foi calculada. A torção não participa da forma inteira com valores em \(H^4\cong\mathbb Z\). Verificador: \`verificadores/ah7505_c15_intersection_form_constraints.py\`.


## 30.73. Levantamentos Spin e forma de interseção par (AH.7.506-C15)

A representação de holonomia afim envia \(T(v)\mapsto I\) e \(g\mapsto H_i\in SO(4)\), onde \(H_i^2=I\) e seus autovalores são \((-1,-1,+1,+1)\). Uma elevação \(\widetilde H_i\in\operatorname{Spin}(4)\) satisfaz \(\widetilde H_i^2=-1\). A etapa enumera caracteres \(\lambda:\mathbb Z^4\to\mathbb F_2\) invariantes por \(H_i\) e com \(\lambda(a_i)=1\). Definindo \(T(v)\mapsto(-1)^{\lambda(v)}\), as relações de conjugação e \(g^2=T(a_i)\) são preservadas, pois \(\widetilde H_i^2=-1=(-1)^{\lambda(a_i)}\). Existem 8 caracteres em M1 e 4 em M2/M3; com as duas escolhas de elevação de \(H_i\), obtêm-se 16, 8 e 8 estruturas spin.

Logo \(w_2(M_i)=0\). Pela fórmula de Wu, a forma de interseção é par. Com a normalização AH.505, \(m_i\) é par e a forma par unimodular indefinida de posto dois é equivalente à forma hiperbólica \(\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)\). Verificador: \`verificadores/ah7506_c15_spin_lifts.py\`.


## 30.74. Estruturas spin como torsor de \(H^1(M_i;\mathbb F_2)\) (AH.7.507-C15)

É importante distinguir os caracteres usados para construir levantamentos spin daqueles que descrevem diferenças entre levantamentos. Para um caráter \(\chi:\Gamma_i\to\mathbb F_2\), escrevendo \(\mu(v)=\chi(T(v))\) e \(\epsilon=\chi(g)\), as relações exigem
\[
\mu H_i=\mu,\qquad \mu(a_i)=0,\qquad \epsilon\in\mathbb F_2.
\]
Assim \(H^1(M_i;\mathbb F_2)\) tem dimensão 4 em M1 e 3 em M2/M3. Já os levantamentos spin de AH.506 usam caracteres invariantes \(\lambda\) com \(\lambda(a_i)=1\), mais o sinal da elevação de \(g\). A diferença de dois tais levantamentos é precisamente um caráter \((\mu,\epsilon)\) com \(\mu(a_i)=0\).

A enumeração exata dá 8 caracteres \(\lambda\) e 8 caracteres \(\mu\) em M1; 4 e 4 em M2/M3. Incluindo o sinal de \(g\), há 16, 8 e 8 estruturas spin. A adição de \(H^1(M_i;\mathbb F_2)\) atua livre e transitivamente nesse conjunto. Portanto, o conjunto das estruturas spin é um torsor, sem origem canônica.

Não foram calculados invariantes quadráticos adicionais associados às estruturas spin. Verificador: \`verificadores/ah7507_c15_spin_torsor.py\`.


## 30.75. Postos de \(Sq^1\) determinados pelo Bockstein (AH.7.508-C15)

Para a sequência \(0\to\mathbb Z\xrightarrow{2}\mathbb Z\to\mathbb F_2\to0\), vale \(Sq^1=\rho_2\beta\). Pelos Bocksteins da AH.473, as imagens de \(\beta:H^1(F_2)\to H^2(\mathbb Z)\) e \(\beta:H^2(F_2)\to H^3(\mathbb Z)\) são as 2-torções dos grupos de chegada. A redução módulo dois é injetiva nessas subtorções, logo ambos os \(Sq^1\) têm posto \(r_i\), com \(r_1=2\), \(r_2=r_3=1\).

Assim, \(Sq^1:H^1\to H^2\) tem núcleos de dimensão 2 em todos os modelos; \(Sq^1:H^2\to H^3\) tem núcleos de dimensões 4, 3 e 3. O primeiro núcleo coincide com a imagem de \(H^1(\mathbb Z)\to H^1(\mathbb F_2)\), de dimensão dois. O cálculo não determina matrizes em bases explícitas, \(Sq^2\), nem o anel cup completo módulo dois. Verificador: \`verificadores/ah7508_c15_sq1_bockstein.py\`.


## 30.76. Anulação global de \(Sq^2\) pela fórmula de Wu (AH.7.509-C15)

Pela instabilidade, \(Sq^2\) é zero em graus menores que dois. Em dimensão quatro, os alvos para graus três e quatro são nulos. Resta \(Sq^2:H^2(M_i;\mathbb F_2)\to H^4(M_i;\mathbb F_2)\). A fórmula de Wu dá \(\langle Sq^2(u),[M_i]\rangle=\langle v_2u,[M_i]\rangle\), e \(v_2=w_2+w_1^2=0\), pois os modelos são orientáveis e spin (AH.506). Como \(H^4(M_i;\mathbb F_2)\cong\mathbb F_2\) é detectado pela avaliação na classe fundamental, segue \(Sq^2(u)=0\) para todo \(u\). Portanto \(Sq^2\) é identicamente nula em todos os graus nos três modelos. Isso não determina o anel cup completo nem invariantes quadráticos refinados. Verificador: \`verificadores/ah7509_c15_sq2_wu.py\`.


## 30.77. Relações de Adem e operações restantes (AH.7.510-C15)

As relações de Adem relevantes em característica dois dão
\[
Sq^1Sq^1=0,\qquad Sq^1Sq^2=Sq^3,
\]
com coeficientes binomiais \(\binom01=0\) e \(\binom11=1\). Como AH.509 provou \(Sq^2=0\) em todos os graus, segue \(Sq^3=0\) pela segunda relação. Para \(k\ge4\), \(Sq^k\) anula-se por instabilidade em graus menores que \(k\), e por dimensão nos graus \(n\ge k\), pois \(n+k>4\). Portanto, entre operações positivas, apenas \(Sq^1\) pode ser não nula; seus postos são os de AH.508. Isso não determina o anel cup módulo dois. Verificador: \`verificadores/ah7510_c15_adem_relations.py\`.


## 30.78. Redução módulo dois do produto integral \(x_1x_2\) (AH.7.511-C15)

A redução de coeficientes é multiplicativa:
\[
\rho_2(x_1)\smile\rho_2(x_2)=\rho_2(x_1\smile x_2).
\]
Pela sequência \(0\to H^2(\mathbb Z)/2\to H^2(\mathbb F_2)\xrightarrow{\beta}H^3(\mathbb Z)[2]\to0\), essa redução é injetiva sobre \(H^2(\mathbb Z)/2\). Reduzindo as coordenadas integrais de AH.502:
- M1: coordenadas livres \((1,6)\mapsto(1,0)\), componente torsional \((0,1)\mapsto(0,1)\);
- M2: livres \((-2,6)\mapsto(0,0)\), componente torsional zero;
- M3: livres \((2,-6)\mapsto(0,0)\), componente torsional zero.

Logo \(\bar x_1\bar x_2\) é não nulo em M1, com coordenadas livres \((1,0)\) e torsionais \((0,1)\), e é zero em M2/M3. Isso não determina todos os produtos com as classes adicionais de \(H^1(\mathbb F_2)\) que não levantam integralmente; AH.568 identifica os quadrados das classes adicionais; o produto entre as duas classes adicionais de M1 permanece em aberto. O resultado é compatível com AH.499: \(Sq^1(\bar x_1\bar x_2)=0\) porque a classe é redução de uma classe integral. Verificador: \`verificadores/ah7511_c15_reduce_integral_cup_mod2.py\`.


## 30.79. Quadrados das classes adicionais de \(H^1(\mathbb F_2)\) (AH.7.512-C15)

A imagem da redução \(H^1(M_i;\mathbb Z)\otimes\mathbb F_2\to H^1(M_i;\mathbb F_2)\) tem dimensão dois. AH.508 mostra que o núcleo de \(Sq^1:H^1(F_2)\to H^2(F_2)\) também tem dimensão dois e coincide com essa imagem. Pela identidade instável \(Sq^1(u)=u^2\) para \(u\) de grau um, o mapa
\[
H^1(M_i;\mathbb F_2)/\operatorname{im}H^1(M_i;\mathbb Z)\otimes\mathbb F_2
\longrightarrow H^2(M_i;\mathbb F_2),\quad [u]\mapsto u^2
\]
é bem definido e injetivo. As dimensões do domínio e os postos são 2 em M1 e 1 em M2/M3. Portanto, as classes adicionais não integrais são detectadas por seus quadrados. Isso não determina produtos mistos \(u v\) entre classes adicionais distintas, pois em característica dois \((u+v)^2=u^2+v^2\). Verificador: \`verificadores/ah7512_c15_extra_h1_squares.py\`.


## 30.80. Produtos mistos das classes adicionais: polarização e Cartan (AH.7.513-C15)

Seja \(W_i=H^1(M_i;\mathbb F_2)/\operatorname{im}(H^1(M_i;\mathbb Z)\otimes\mathbb F_2)\). Temos \(\dim W_1=2\) e \(\dim W_2=\dim W_3=1\). Em característica dois, o produto de classes de grau um é simétrico, e \((u+v)^2=u^2+v^2\). A AH.569, usando os representantes explícitos de AH.514 e o pareamento completo de AH.568, calcula o único produto entre os dois representantes adicionais de M1:
\[
u_1u_2=[c_{01}]\ne0.
\]
Também determina todos os produtos entre classes adicionais e reduções integrais, sem afirmar que o produto desce a um mapa canônico no quociente \(W_i\).

A fórmula de Cartan continua impondo \(Sq^1(u_1u_2)=u_1^2u_2+u_1u_2^2\), agora compatível com o representante calculado. Verificador: \`verificadores/ah7569_c15_complete_mod2_h1_cup_table.py\`.


## Correção de escopo — AH.7.513 (31/12/2026)

O quociente \\(W_i=H^1(F_2)/\\operatorname{im}H^1(\\mathbb Z)\\) continua útil para contar direções adicionais, mas o produto cup não desce automaticamente a um mapa canônico no quociente: trocar representantes por classes integrais reduzidas altera os produtos. A AH.569 resolve, contudo, todos os produtos para as bases complementares concretas escolhidas em AH.514, incluindo os produtos entre classes adicionais e reduções integrais. Assim, a tabela é completa para essas bases, sem reivindicar naturalidade no quociente.


## 30.81. Representantes explícitos de \(H^1(M_i;\mathbb F_2)\) e cociclos cup (AH.7.514-C15)

Na forma normal \((v,\epsilon)\), os caracteres são \(\chi(v,\epsilon)=\mu(v)+\epsilon e\), com \(\mu H_i=\mu\) e \(\mu(a_i)=0\). Bases escolhidas, com o último valor sendo \(\chi(g)\):

- M1: \(X=(0,0,0,0;1)\), \(Y=(0,1,0,1;0)\), \(U=(1,0,0,0;0)\), \(V=(0,1,0,0;0)\).
- M2: \(X=(1,0,0,0;0)\), \(Y=(0,0,0,0;1)\), \(U=(0,0,0,1;0)\).
- M3: \(X=(1,0,0,1;0)\), \(Y=(1,0,0,1;1)\), \(U=(0,0,0,1;0)\).

Cada par \(\chi,\psi\) define o cociclo normalizado \(c_{\chi,\psi}(g,h)=\chi(g)\psi(h)\), que representa o produto cup. As identidades de grupo e de cociclo foram verificadas em amostras determinísticas de formas normais; a identidade geral decorre da aditividade dos caracteres. Ainda não foram calculadas avaliações numa base de \(H_2(M_i;\mathbb F_2)\), portanto a tabela de multiplicação completa não está determinada. Verificador: \`verificadores/ah7514_c15_explicit_mod2_cocycles.py\`.


## 30.82. Testemunhas de meia-relação para a 2-torção de \(H_1\) (AH.7.515-C15)

Na matriz de relações abelianizadas \(B_i=[H_i-I\mid -a_i;0\cdots0\ 2]\), foram encontradas testemunhas inteiras \(B_ic=2z\):
- M1: \(c=e_1\), \(z=(-1,0,1,0,0)\); \(c=e_2\), \(z=(0,-1,0,3,0)\).
- M2: \(c=e_4\), \(z=(0,1,0,-1,0)\).
- M3: \(c=e_1+e_4\), \(z=(-1,1,2,-1,0)\).

A forma de Smith de AH.491 identifica essas classes com os geradores das parcelas de 2-torção de \(H_1\). As identidades \(B_ic=2z\) são verificadas exatamente. Em um complexo celular efetivo, \(\partial c=2z\) faria de \(c\bmod2\) um ciclo representando a parcela \(\operatorname{Tor}(H_1,\mathbb F_2)\) da UCT. Contudo, as testemunhas foram produzidas na apresentação abelianizada; falta construir o mapa de comparação para um complexo celular/bar de \(M_i\). Não são ainda ciclos geométricos certificados e nenhum produto cup foi avaliado neles. Verificador: \`verificadores/ah7515_c15_half_relator_torsion.py\`.


## 30.83. Realização bar das classes Tor e avaliação cup (AH.7.516-C15)

No bar normalizado de \(\Gamma_i\), \(\partial[g|h]=[h]-[gh]+[g]\). Para cada elemento \(x=T(v)g^\epsilon\), a cadeia de caminho corrigida \(E(x)\) satisfaz \(\partial E(x)=[x]-\sum v_j[T(e_j)]-\epsilon[g]\). Aplicando-a aos reladores quadrático \(g^2T(-a_i)\) e de conjugação \(gT(e_j)g^{-1}T(-H_ie_j)\), construímos cadeias que realizam as colunas da matriz \(B_i\) da AH.491.

Para cada certificado \(B_ic=2z\) da AH.515, a combinação correspondente de cadeias bar \(C_i(c)\) satisfaz \(\partial C_i(c)=2z\) no subgrupo de 1-cadeias gerado por \([T(e_j)]\) e \([g]\). Portanto \(C_i(c)\bmod2\) é um ciclo bar de grau dois. O verificador avalia os cociclos \(c_{\chi,\psi}(g,h)=\chi(g)\psi(h)\) da AH.514 nesses ciclos, registrando os vetores de avaliação.

A identificação dessas classes com a parcela UCT Tor usa a comparação entre o complexo bar e a apresentação do grupo: a cadeia construída realiza a meia-relação cujo \(H_1\)-ciclo \(z\) é o gerador de 2-torção da forma de Smith. As avaliações Tor são complementares às seis avaliações em ciclos integrais da AH.484/AH.499; não se afirma ainda que a soma desses conjuntos forneça toda a tabela cup sem uma auditoria de independência/geração de \(H_2(F_2)\). Verificador: \`verificadores/ah7516_c15_bar_tor_cycles.py\`.


### 30.83.1. Matrizes das avaliações Tor

Na ordem de bases de \(H^1(F_2)\) da AH.514, as matrizes das avaliações dos produtos cup nos ciclos Tor são:
\[
M1:\quad
\begin{pmatrix}0&0&1&0\\0&0&0&0\\1&0&1&0\\0&0&0&0\end{pmatrix},
\quad
\begin{pmatrix}0&1&0&1\\1&0&0&1\\0&0&0&0\\1&1&0&1\end{pmatrix};
\]
\[
M2:\quad\begin{pmatrix}0&0&0\\0&0&1\\0&1&1\end{pmatrix},
\qquad
M3:\quad\begin{pmatrix}0&0&1\\0&0&0\\1&0&1\end{pmatrix}.
\]
Todas são simétricas. Elas mostram que produtos cup não nulos são detectados na contribuição Tor, mas não determinam sozinhas o anel completo: ainda falta combinar com uma base demonstrada da imagem integral de \(H_2\) e verificar a geração total.


## 30.84. Posto conjunto do emparelhamento cup de grau um (AH.7.517-C15)

Combinando seis ciclos de comutadores bar e os ciclos Tor da AH.516, avaliamos todos os produtos de pares de caracteres da base AH.514. A eliminação gaussiana sobre \(\mathbb F_2\) dá postos 5, 2 e 2 para M1, M2 e M3. As dimensões UCT de \(H_2(F_2)\) são 6, 4 e 4. Logo, os produtos \(H^1\smile H^1\) não separam todas as dimensões: há direções que não são detectadas por esse emparelhamento. Linhas de avaliação nulas não provam que os ciclos correspondentes sejam nulos; podem representar classes não detectadas por produtos de grau um.

**Conclusão:** a AH.517 não fornece uma base completa de \(H_2(F_2)\). É necessário construir cociclos de grau dois independentes ou usar operações adicionais para detectar as dimensões restantes. Verificador: \`verificadores/ah7517_c15_joint_cup_pairing_rank.py\`.


## 30.85. Obstruções explícitas de Bockstein nos reladores (AH.7.518-C15)

Para cada caráter \(\chi=(\mu,e)\in H^1(\Gamma_i;\mathbb F_2)\), levantamos os valores dos geradores para \(0,1\in\mathbb Z\). Nos reladores de conjugação e no relator quadrático, as somas são \(\Delta_j=\mu(e_j)-\mu(H_ie_j)\) e \(\Delta_5=2e-\mu(a_i)\). Todas são pares; \(\Delta_j/2\bmod2\) fornece a obstrução de Bockstein no 2-esqueleto da apresentação.

Na ordem AH.514, as matrizes obtidas são
\[
M1:\begin{pmatrix}0&0&0&0&1\\0&0&0&0&0\\1&0&0&0&0\\0&1&0&0&0\end{pmatrix},\quad
M2:\begin{pmatrix}1&0&0&0&0\\0&0&0&0&1\\0&0&0&1&0\end{pmatrix},
\]
\[
M3:\begin{pmatrix}1&0&0&1&0\\1&0&0&1&1\\0&0&0&1&0\end{pmatrix}.
\]
Essas matrizes são dados cochain-level nos reladores, não coordenadas globais de \(Sq^1\) em uma base de \(H^2\). A identificação global requer um complexo celular/bar completo e o mapa de comparação. Verificador: \`verificadores/ah7518_c15_bockstein_relator_obstruction.py\`.


## 30.86. Identificação global do modelo bar via Bieberbach (AH.7.519-C15)

A AH.457 fornece os quocientes livres afins \(M_i=T^4/\langle f_i\rangle\). O levantamento \(g(x)=H_ix+a_i/2\) gera, com as translações inteiras, o grupo cristalográfico \(\Gamma_i\), com \(g^2=T(a_i)\). A liberdade da ação no toro implica liberdade da ação levantada em \(\mathbb R^4\); a rede \(\mathbb Z^4\) tem índice finito, de modo que a ação é discreta e cocompacta. Portanto \(M_i=\mathbb R^4/\Gamma_i\) é asférico e \(K(\Gamma_i,1)\).

Consequentemente, o complexo bar normalizado calcula a cohomologia global \(H^*(M_i;A)\) e seu cup, para \(A=\mathbb Z,\mathbb F_2\). Isso elimina a necessidade de comparar o bar com um complexo celular separado. Permanece, porém, a necessidade de certificar uma base geradora de \(H_2(\Gamma_i;\mathbb F_2)\): as famílias finitas de ciclos testadas na AH.517 não atingiram os postos dimensionais esperados. Verificador: \`verificadores/ah7519_c15_bieberbach_bar_model.py\`.


## 30.87. Auditoria cruzada independente dos ciclos Tor (AH.7.520-C15)

As construções bar AH.501 e AH.516, desenvolvidas por procedimentos distintos, foram comparadas. Reutilizamos as cadeias AH.501 e avaliamos todos os pares dos caracteres da base AH.514. As 50 entradas (32 em M1, 9 em M2 e 9 em M3) coincidem exatamente com as matrizes AH.516. Isso confirma independentemente as avaliações cup nos ciclos Tor selecionados. Não prova que esses ciclos gerem todo \(H_2(F_2)\); a geração permanece uma questão de homologia, não resolvida pela concordância das avaliações.


## 30.88. Detecção da imagem de Frobenius nos ciclos Tor da UCT (AH.7.521-C15)

Para cada caráter \(\chi\in H^1(M_i;\mathbb F_2)\), o quadrado de Frobenius coincide com \(Sq^1(\chi)\). Avaliamos o cociclo \(c_{\chi,\chi}(g,h)=\chi(g)\chi(h)\) nos ciclos Tor explícitos da AH.516. As matrizes, com linhas indexadas pelos ciclos Tor e colunas pelos caracteres AH.514, são
\[
A_{M_1}=\begin{pmatrix}0&0&1&0\\0&0&0&1\end{pmatrix},\qquad
A_{M_2}=\begin{pmatrix}0&0&1\end{pmatrix},\qquad
A_{M_3}=\begin{pmatrix}0&0&1\end{pmatrix}.
\]
Os postos são 2, 1 e 1, iguais aos postos globais de \(Sq^1\) em AH.508. Seja \(E_i\) o mapa de avaliação nos ciclos Tor. Como \(\ker Sq^1\subseteq\ker E_i\) e os dois mapas têm o mesmo posto, seus núcleos coincidem. Logo as avaliações Tor detectam injetivamente a imagem de \(Sq^1\), identificando as classes quadráticas de grau um que não levantam integralmente.

**Limite:** isso detecta a imagem de \(Sq^1\), mas não gera todo \(H_2(M_i;\mathbb F_2)\), nem completa o anel cup. Não altera a classificação da torção de Whitehead, que permanece aberta. Verificador: \`verificadores/ah7521_c15_frobenius_tor_detection.py\`.


## 30.89. Auditoria do pareamento cup e dimensões UCT (AH.7.522-C15)

Foram avaliados todos os produtos ordenados de caracteres da base de (H^1(M_i;\mathbb F_2)) nos seis ciclos de comutadores e nos ciclos Tor bar explícitos. As matrizes têm dimensões 8×16, 7×9 e 7×9, com postos 5, 2 e 2, respectivamente. A UCT dá dimensões 6, 4 e 4 para (H_2(M_i;\mathbb F_2)). Assim, o subespaço de avaliações obtido a partir de (H^1\smile H^1) não alcança essas dimensões. A deficiência é 1 em M1 e 2 em M2/M3.

**Interpretação restrita:** o posto calculado é o posto da matriz de avaliações dos produtos de grau um nos ciclos listados. Não constitui uma base de (H_2), não identifica representantes globais faltantes e não prova, isoladamente, independência homológica de todos os ciclos. Permanecem em aberto a construção de cociclos globais adicionais de grau dois e a determinação do anel cohomológico completo. A torção de Whitehead em C15 permanece não determinada. Verificador: \`verificadores/ah7522_c15_uct_pairing_rank_audit.py\`.


## 30.90. Núcleos exatos do pareamento cup restrito (AH.7.523-C15)

A redução exata em \(\mathbb F_2\) das matrizes AH.522 deu, para M1, M2 e M3, respectivamente, dimensões dos núcleos à esquerda 3, 5 e 5, e dos núcleos à direita 11, 7 e 7. As bases à esquerda são coordenadas unitárias associadas a linhas de avaliação nula: em M1, ciclos de comutadores (0,2), (1,2), (2,3); em M2/M3, (0,1), (0,2), (1,2), (1,3), (2,3). O núcleo à direita reúne combinações dos produtos ordenados de classes de grau um que se anulam nos ciclos selecionados.

**Ressalva:** são núcleos das matrizes restritas, não identificações com \(H_2\), com o núcleo do produto cup global ou com classes globais de \(H^2\). Sem um teorema de geração dos ciclos, não se pode fazer essa passagem. A construção de cociclos globais adicionais de grau dois permanece em aberto; a classe de Whitehead em C15 continua não determinada. Verificador: \`verificadores/ah7523_c15_cup_pairing_kernels.py\`.


## 30.91. Cociclos globais de Bockstein no complexo bar (AH.7.524-C15)

Para cada caráter \(\\chi:\\Gamma\\to\\mathbb F_2\), tomando o levantamento binário \(\\tilde\\chi:\\Gamma\\to\\{0,1\\}\), define-se
\[
 b_\\chi(g,h)=\\frac{\\tilde\\chi(g)+\\tilde\\chi(h)-\\tilde\\chi(gh)}2.
\]
O numerador é par; a identidade de cobordo implica \(\\delta b_\\chi=0\) em cochains inteiras. Módulo dois, \(b_\\chi(g,h)=\\chi(g)\\chi(h)\), de modo que sua redução é o cociclo \(\\chi\\smile\\chi=Sq^1(\\chi)\). As avaliações nos ciclos UCT-Tor recuperam as matrizes diagonais da AH.521: M1 tem linhas (0,0,1,0) e (0,0,0,1); M2/M3 têm (0,0,1).

**Limite:** são representantes globais da imagem de \(Sq^1\), não cociclos adicionais independentes que completem \(H^2(\\Gamma;\\mathbb F_2)\). A construção não identifica o quociente completo cociclos/cobordos e não determina a classe de Whitehead. Verificador: \`verificadores/ah7524_c15_integral_bockstein_bar_cocycles.py\`.


## 30.92. Não trivialidade e independência das classes de Bockstein (AH.7.525-C15)

Para cada caráter \(\\chi\), o cociclo integral \(b_\\chi\) de AH.524 satisfaz a identidade cochain-level \(2b_\\chi=\\delta\\tilde\\chi\). Sua classe integral é, portanto, anulada por 2. A redução módulo dois é \(\\chi\\smile\\chi\). As avaliações nos ciclos UCT-Tor de AH.516 dão matrizes de posto 2 (M1), 1 (M2) e 1 (M3), com linhas não nulas. Como avaliações de cociclos em ciclos se anulam para cobordos, esses valores certificam não trivialidade e independência das classes detectadas.

**Ressalva:** a conclusão vale para as classes detectadas pelos ciclos construídos; não prova que esses ciclos gerem todo \(H_2(\\Gamma;\\mathbb F_2)\), nem que as classes de Bockstein gerem todo \(H^2\). A identificação dos representantes associados às demais direções de Cartan–Leray permanece em aberto. A classe de Whitehead em C15 continua não determinada. Verificador: \`verificadores/ah7525_c15_bockstein_class_independence.py\`.


## 30.93. UCT cohomológica e saturação do termo Ext (AH.7.526-C15)

A sequência exata curta \(0\\to\\operatorname{Ext}(H_1(X;\\mathbb Z),\\mathbb F_2)\\to H^2(X;\\mathbb F_2)\\to\\operatorname{Hom}(H_2(X;\\mathbb Z),\\mathbb F_2)\\to0\) decompõe as dimensões: M1 tem Ext de dimensão 2 e Hom de dimensão 4; M2/M3 têm Ext de dimensão 1 e Hom de dimensão 3. Os postos de Bockstein certificados em AH.525 (2,1,1) saturam a parcela Ext. Portanto, o quociente restante de \(H^2\) tem dimensões 4,3,3 e corresponde pela UCT à parcela Hom.

**Ressalva:** ainda não foram construídos cociclos bar explícitos para uma base desse quociente Hom, nem identificados representantes de Cartan–Leray com cada funcional. A classe de Whitehead em C15 continua não determinada. Verificador: \`verificadores/ah7526_c15_cohomology_uct_bockstein_exact_sequence.py\`.


## 30.94. Subespaço detectado por produtos cup de caracteres (AH.7.527-C15)

Para caracteres \(\\alpha,\\beta:G\\to\\mathbb F_2\), o produto \((\\alpha\\smile\\beta)(g,h)=\\alpha(g)\\beta(h)\) é um 2-cociclo normalizado. A etapa AH.527 avalia todos os produtos ordenados dos caracteres disponíveis sobre os ciclos bar comutadores e Tor construídos anteriormente e calcula o posto da matriz sobre \(\\mathbb F_2\).

O posto mede apenas o subespaço detectado por essa família de cociclos nos ciclos testados. Não certifica geração do termo Hom da UCT, nem completude dos ciclos. A identificação de representantes gerais exige ampliar os cociclos e provar a suficiência homológica dos ciclos. A classe de Whitehead em C15 permanece não determinada.


## 30.95. Escopo da família de produtos cup (AH.7.528-C15)

A família de cociclos \(c_{\alpha,\beta}(g,h)=\alpha(g)\beta(h)\), para caracteres de grau um, satisfaz a identidade de cociclo pela homomorfia de \(\alpha\) e \(\beta\). A auditoria AH.528 reproduziu os postos 5, 2 e 2 na família inicial de ciclos, mas esses ciclos não eram completos. AH.568 acrescentou ciclos mistos do reticulado invariante e provou geração por pareamento de posto total 6, 4 e 4; AH.569 calculou então a tabela cup completa em grau (1,1).

Portanto, o posto 5 de M1 em AH.528 era um limite inferior da família inicial, não o posto da imagem cup completa. A tabela completa tem postos 6, 2 e 2 nos modelos M1, M2 e M3. A ressalva de escopo de AH.528 é preservada historicamente, mas a lacuna de geração foi fechada por AH.568–569.


## 30.96. Levantamentos centrais de classe dois (AH.7.529-C15)

Na apresentação \(\\Gamma=\\langle t_1,\\ldots,t_4,s\\mid [t_i,t_j]=1,\ s t_j s^{-1}=t^{H e_j},\ s^2=t^a\\rangle\), considera-se o ansatz de núcleo \(C_2=\\langle z\\rangle\) com parâmetros \([t_i,t_j]=z^{c_{ij}}\), \(s t_j s^{-1}=z^{b_j}t^{H e_j}\) e \(s^2=z^q t^a\). A consistência exige \(b_j+b(H e_j)+c(a,e_j)=0\) e a invariância \(c(H e_i,H e_j)=c(e_i,e_j)\). O sistema sobre F2 tem postos 3,4,4 nos modelos M1,M2,M3, deixando dimensões 8,7,7 no espaço bruto de parâmetros.

Esses espaços são apenas soluções de condições necessárias do ansatz: ainda faltam relações completas, equivalência sob mudanças de levantamento e construção de cociclos bar. Não são dimensões de \(H^2\) nem classificações de extensões. A classe de Whitehead em C15 permanece não determinada.


## 30.97. Equivalência dos levantamentos centrais (AH.7.530-C15)

As mudanças \(t_i\mapsto z^{u_i}t_i\) e \(s\mapsto z^rs\) preservam \(c_{ij}\) e transformam \(b_j\mapsto b_j+u_j+(H^Tu)_j\), \(q\mapsto q+a\cdot u\). A matriz dessa ação tem postos 1, 2 e 2 em M1, M2 e M3. O quociente do espaço de parâmetros restrito pelas condições necessárias de AH.529 tem dimensões 7, 5 e 5, respectivamente.

Essas dimensões dizem respeito somente ao ansatz de classe dois implementado; não são dimensões de \(H^2(\Gamma;\mathbb F_2)\) e não estabelecem uma classificação completa de extensões. Permanecem pendentes a verificação de todas as relações, a suficiência do ansatz e a construção de cociclos bar globais. A classe de Whitehead em C15 não foi determinada.


## 30.98. Auditoria exata das relações levantadas (AH.7.531-C15)

A lei de grupo de classe dois foi implementada na forma normal \(t_1^{v_1}\cdots t_4^{v_4}z^k\), com \([t_i,t_j]=z^{c_{ij}}\). Para cada uma das 2.048 tuplas \((c,b,q)\in\mathbb F_2^{11}\), o verificador testa a preservação dos comutadores pela aplicação \(\varphi(t_j)=z^{b_j}t^{He_j}\), a identidade \(\varphi^2(t_j)=t^a t_jt^{-a}\) e a compatibilidade \(\varphi(t^a)=t^a\). Passam 16 tuplas em M1 e 8 em M2 e M3.

A última condição explicita a compatibilidade de \(s\) com \(s^2=z^qt^a\), ausente da auditoria linear anterior. As contagens são de tuplas do ansatz que satisfazem as relações verificadas; não são dimensões de \(H^2\) nem classificações completas de extensões. A classe de Whitehead em C15 permanece não determinada.


## 30.99. Órbitas de equivalência das apresentações sobreviventes (AH.7.532-C15)

Aplicando todas as mudanças \(u\in\mathbb F_2^4\) dos levantamentos das translações às tuplas que passaram pela auditoria AH.531, obtêm-se 8 órbitas de tamanho 2 em M1, e 2 órbitas de tamanho 4 em cada um de M2 e M3. As órbitas permanecem dentro do conjunto de tuplas válidas e particionam-no integralmente.

As contagens são relativas à ação de equivalência específica do ansatz de classe dois. Não são dimensões de \(H^2\), nem classificam todas as extensões centrais possíveis; equivalências mais gerais ainda não foram excluídas. Faltam cociclos bar globais para representantes e comparação rigorosa com a UCT. A classe de Whitehead em C15 permanece não determinada.


## 30.100. Correção da lei de grupo e das restrições do ansatz (AH.7.533-C15)

A auditoria identificou que o termo de multiplicação usado anteriormente não codificava os comutadores: a condição de índice tinha sinal incompatível com a enumeração dos pares \(i<j\). Com a forma normal \(t_1^{v_1}\cdots t_4^{v_4}z^k\) e a convenção \([t_i,t_j]=z^{c_{ij}}\), a forma bilinear correta é \(f_c(v,w)=\sum_{i<j}v_jw_i c_{ij}\pmod2\).

A avaliação direta das relações completas, incluindo a multiplicação ordenada das imagens dos geradores, produziu sistemas afins exatos de posto 4, 5 e 5 em M1, M2 e M3. As dimensões correspondentes são 7, 6 e 6, com 128, 64 e 64 tuplas válidas. A afinidade e a equivalência entre o sistema extraído e a auditoria direta foram verificadas em todas as 2048 tuplas de cada modelo.

Os resultados anteriores de AH.529–532 que dependiam da lei defeituosa ou da equação linear incompleta ficam substituídos. Com a lei corrigida, AH.532 fornece 64, 16 e 16 órbitas, respectivamente. Isso continua sendo uma classificação apenas dentro do ansatz e da ação de mudança dos levantamentos; não são classes de \(H^2\). A classe de Whitehead em C15 permanece não determinada.


## 30.101. Representantes canônicos das órbitas corrigidas (AH.7.534-C15)

A enumeração lexicográfica dos parâmetros \((c_{12},c_{13},c_{14},c_{23},c_{24},c_{34},b_1,b_2,b_3,b_4,q)\) fornece 64 representantes em M1 e 16 em cada um de M2 e M3. Os tamanhos das órbitas são, respectivamente, 2, 4 e 4; os estabilizadores têm ordens 8, 4 e 4. Em todos os casos, \(|\mathcal O|\,|\operatorname{Stab}|=16\), como verificado exaustivamente pelo verificador AH.534.

Esses representantes são canônicos apenas relativamente à ação de mudanças dos levantamentos dos geradores e à ordem lexicográfica escolhida. Não são ainda representantes de classes de \(H^2\), nem se provou que a ação capture todas as equivalências entre extensões centrais. A construção de cociclos bar globais continua sendo o próximo passo.


## 30.103 — AH.7.536-C15: identidade de cociclo por associatividade

A identidade de 2-cociclo do fator de seção decorre da associatividade da extensão de classe dois, desde que a ação \(\varphi\) respeite as relações internas, satisfaça \(\varphi^2=\operatorname{Inn}(t^a)\) e fixe \(t^a\). A etapa registra o argumento estrutural e mantém a conclusão condicional: não há classificação completa de \(H^2\), nem determinação da classe de Whitehead em C15.

Registro detalhado: [AH.7.536-C15](../diario_de_pesquisa/etapa-583cz3ah7-536-c15-identidade-cociclo-associatividade-extensao-2026-12-31.md).


## 30.104 — AH.7.537-C15: automorfismo integral do grupo de classe dois

A matriz \(H\) é unimodular e satisfaz \(H^2=I\); também fixa o vetor \(a\). A preservação dos seis comutadores nos geradores, verificada para os parâmetros do ansatz, estende a atribuição \(t_j\mapsto z^{b_j}t^{He_j}\) a um automorfismo de \(N_c\). Isso fecha a camada de automorfismo, mas não a compatibilidade completa da relação \(s^2=z^qt^a\) nem a classificação de \(H^2\).

Registro detalhado: [AH.7.537-C15](../diario_de_pesquisa/etapa-583cz3ah7-537-c15-automorfismo-integral-extensao-global-2026-12-31.md).


## 30.105 — AH.7.538-C15: ação quadrada e invariância de \(s^2\)

Para cada parâmetro que satisfaz o predicado relacional completo de AH.531, verifica-se \(\varphi^2(t_j)=t^at_jt^{-a}\) nos quatro geradores, além de \(\varphi(z)=z\) e \(\varphi(t^a)=t^a\). Como os dois lados da identidade de ação quadrada são homomorfismos, a igualdade nos geradores estende-se a todo \(N_c\). Em particular, \(\varphi\) fixa \(z^qt^a\), como exige a relação \(s^2=z^qt^a\).

A auditoria AH.537 foi corrigida após o CI mostrar que sua primeira versão testava parâmetros fora do conjunto admissível. Detalhes e limites: [AH.7.538-C15](../diario_de_pesquisa/etapa-583cz3ah7-538-c15-acao-quadrada-invariancia-elemento-quadrado-2026-12-31.md).


## 30.106 — AH.7.539-C15: construção da extensão por sistema de fatores

Com \(u=z^qt^a\), toma-se \(\alpha(1,1)=u\) e \(\alpha(e,d)=1\) nos outros três pares de \(C_2\). A lei \((n,e)(m,d)=(n\varphi^e(m)\alpha(e,d),e+d)\) é associativa quando \(\varphi^2=\operatorname{Inn}(u)\) e \(\varphi(u)=u\). Essas condições foram verificadas para os parâmetros admissíveis de AH.531; a identidade em todos os elementos segue do argumento de homomorfismos e da redução dos oito casos do quociente. A construção permanece condicionada ao ansatz C15 e não conclui a classificação de \(H^2\) ou a classe de Whitehead.

Detalhes: [AH.7.539-C15](../diario_de_pesquisa/etapa-583cz3ah7-539-c15-construcao-sistema-fatores-associatividade-2026-12-31.md).


## 30.107 — AH.7.540-C15: mudança de seção

Para uma nova seção \(s'=xs\), o fator do quadrado transforma-se em \(u'=x\varphi(x)u\), e a ação passa a \(\varphi'=\operatorname{Inn}(x)\circ\varphi\). As identidades \((\varphi')^2=\operatorname{Inn}(u')\) e \(\varphi'(u')=u'\) seguem algebricamente das condições anteriores. Como o núcleo \(N_c\) é não abeliano, essa transformação não deve ser identificada sem argumento adicional com um cobordo de cohomologia ordinária \(H^2(G;A)\).

Detalhes: [AH.7.540-C15](../diario_de_pesquisa/etapa-583cz3ah7-540-c15-mudanca-secao-transformacao-sistema-fatores-2026-12-31.md).


## 30.108 — AH.7.541-C15: estabilizador da seção normalizada

A mudança \(s'=xs\) preserva simultaneamente a ação \(\varphi\) e o fator \(u\) se, e somente se, \(x\in Z(N_c)\) e \(x\varphi(x)=1\). Essa condição caracteriza o estabilizador da seção. Ela é distinta da ação de AH.530, que altera levantamentos dos geradores internos \(t_i\mapsto z^{r_i}t_i\); não se identificam suas órbitas sem uma demonstração de correspondência.

Detalhes: [AH.7.541-C15](../diario_de_pesquisa/etapa-583cz3ah7-541-c15-estabilizador-secao-normalizada-2026-12-31.md).


## 30.109 — AH.7.542-C15: núcleo inteiro de I+H

A condição vetorial (I+H)v=0 tem núcleos inteiros de posto dois. Bases: M1 {(-1,0,1,0),(0,-1,0,3)}; M2 {(2,0,-3,0),(0,-1,0,1)}; M3 {(-2,0,3,0),(-1,-3,0,3)}. Isso restringe a parte vetorial de x no estabilizador, mas ainda não impõe a centralidade em N_c nem a equação da coordenada central.

Detalhes: [AH.7.542-C15](../diario_de_pesquisa/etapa-583cz3ah7-542-c15-nucleo-inteiro-identidade-mais-H-2026-12-31.md).


## 30.110 — AH.7.543-C15: redução exata do estabilizador

Com v=m b_1+n b_2 na base integral de AH.542, centralidade e a coordenada central de x phi(x)=1 dependem apenas de (m,n) módulo 2. Assim, há quatro resíduos por parâmetro admissível a verificar. O resultado permanece restrito ao ansatz de classe dois; não classifica extensões gerais nem identifica automaticamente classes de H².

Detalhes: [AH.7.543-C15](../diario_de_pesquisa/etapa-583cz3ah7-543-c15-reducao-exata-estabilizador-secao-2026-12-31.md).


## 30.111 — AH.7.544-C15: subgrupos do estabilizador

As soluções de x em Z(N_c) com x phi(x)=1 formam um subgrupo do centro. Sua projeção na rede integral de AH.542 depende apenas dos resíduos em F2² e também forma um subgrupo. A ação de mudanças de levantamento AH.530 deve ser interpretada como transporte entre apresentações, não como identificação automática dos estabilizadores ponto a ponto.

Detalhes: [AH.7.544-C15](../diario_de_pesquisa/etapa-583cz3ah7-544-c15-subgrupos-estabilizador-levantamentos-2026-12-31.md).


## 30.112 — AH.7.545-C15: transporte do estabilizador

A mudança t'_i=z^{r_i}t_i induz F_r(v,k)=(v,k+<r,v>) em coordenadas internas, com F_r^{-1}=F_r. Assim, o estabilizador é transportado por F_r^{-1}; sua projeção vetorial é preservada, embora a coordenada central dependa da apresentação. A mudança externa s'=z^e s é trivial em (phi,u), pois z²=1 e phi(z)=z.

Detalhes: [AH.7.545-C15](../diario_de_pesquisa/etapa-583cz3ah7-545-c15-transporte-estabilizador-mudanca-levantamento-2026-12-31.md).


## 30.113 — AH.7.546-C15: órbitas dos estabilizadores

Sob F_r(v,k)=(v,k+<r,v>), as duas coordenadas centrais de cada resíduo vetorial aceito são permutadas. Como ambas pertencem ao estabilizador, o conjunto é invariável sob todas as 16 mudanças r em F2^4. A invariância é do subconjunto, não de cada representante individual, e permanece restrita ao ansatz de classe dois.

Detalhes: [AH.7.546-C15](../diario_de_pesquisa/etapa-583cz3ah7-546-c15-orbitas-estabilizadores-mudancas-levantamento-2026-12-31.md).


## 30.114 — AH.7.547-C15: padrões de subgrupos realizados

O grupo F2² tem cinco subgrupos abstratos: o trivial, três subgrupos de ordem dois e o grupo inteiro. O verificador AH.547 enumera os parâmetros admissíveis do ansatz e identifica quais desses padrões são efetivamente realizados em M1, M2 e M3. Não se extrapola a enumeração para extensões gerais.

Detalhes: [AH.7.547-C15](../diario_de_pesquisa/etapa-583cz3ah7-547-c15-padroes-subgrupos-realizados-2026-12-31.md).


## 30.115 — AH.7.548-C15: auditoria integrada

A enumeração reproduzida de parâmetros admissíveis no ansatz de classe dois encontra os cinco subgrupos de F2² em M1, M2 e M3. As frequências são 88 para o trivial, 12 para cada um dos três subgrupos de ordem dois e 4 para o grupo inteiro em M1; em M2 e M3 são 24, 12 para cada linha e 4 para o grupo inteiro. São contagens de parâmetros do ansatz, não classes de extensões nem classes de cohomologia.

Detalhes e limites: [AH.7.548-C15](../diario_de_pesquisa/etapa-583cz3ah7-548-c15-auditoria-integrada-nucleos-estabilizadores-2026-12-31.md).


## 30.116 — AH.7.549-C15: invariância por mudança de base

Uma mudança unimodular da base do reticulado ker_Z(I+H) transporta os subgrupos projetados por um automorfismo de F2². Assim, cardinalidade e tipo abstrato são invariantes, enquanto os nomes coordenados das três linhas de ordem dois não são. O teste computacional considera seis representantes de GL(2,F2) em cada tupla admissível.

Detalhes: [AH.7.549-C15](../diario_de_pesquisa/etapa-583cz3ah7-549-c15-invariancia-base-nucleo-2026-12-31.md).


## 30.117 — AH.7.550-C15: equivalência integral dos modelos

A comparação de M1, M2 e M3 passa a considerar pares (H,a). Uma equivalência exige P em GL(4,Z), P H1=H2 P e P a1=a2. Polinômios característicos, formas de Smith e espaços de intertwiners fornecem diagnósticos; somente uma testemunha unimodular positiva prova equivalência. Busca limitada negativa não prova distinção.

Detalhes: [AH.7.550-C15](../diario_de_pesquisa/etapa-583cz3ah7-550-c15-equivalencia-integral-modelos-2026-12-31.md).


## 30.118 — AH.7.551-C15: obstrução módulo 2

Qualquer equivalência integral P em GL(4,Z) entre os pares (H,a) induz uma equivalência invertível módulo 2. A enumeração exata sobre F2 não encontra solução invertível para M1–M2 nem M1–M3, excluindo essas equivalências integrais. Para M2–M3 existe solução invertível módulo 2, o que não prova equivalência integral.

Detalhes: [AH.7.551-C15](../diario_de_pesquisa/etapa-583cz3ah7-551-c15-obstrucao-equivalencia-integral-mod2-2026-12-31.md).


## 30.119 — AH.7.552-C15: equivalência integral de M2 e M3

A matriz P=[[1,0,0,1],[-3,1,-2,0],[-3,0,-1,-2],[0,0,0,1]] tem determinante -1 e satisfaz P H_M2=H_M3 P e P a_M2=a_M3. Portanto os pares distinguidos são integralmente equivalentes. Isso não prova equivalência dos dados centrais (c,b,q). AH.550 foi corrigida porque sua busca inicial omitia uma solução particular do sistema afim.

Detalhes: [AH.7.552-C15](../diario_de_pesquisa/etapa-583cz3ah7-552-c15-conjugacao-unimodular-m2-m3-2026-12-31.md).


## 30.120 — AH.7.553-C15: transporte dos parâmetros centrais

A matriz unimodular de AH.552 induz um transporte candidato dos parâmetros \((c,b,q)\): os comutadores são recalculados nas imagens dos geradores, os termos \(b\) são obtidos comparando as imagens de \(\varphi(t_i)\) com a forma normal determinada por \(H_{M3}\), e \(q\) é preservado porque \(Pa_{M2}=a_{M3}\). O verificador testa exaustivamente a correspondência entre os conjuntos de tuplas aceitas por AH.531. A conclusão está pendente da CI e, mesmo aprovada, será limitada ao ansatz implementado.

Detalhes: [AH.7.553-C15](../diario_de_pesquisa/etapa-583cz3ah7-553-c15-transporte-parametros-centrais-m2-m3-2026-12-31.md).


## 30.121 — AH.7.554-C15: naturalidade das mudanças de seção

Se \(F:N_3\to N_2\) é isomorfismo com \(F\varphi_3=\varphi_2F\) e \(F(u_3)=u_2\), então a mudança \(\varphi_3'=\operatorname{Inn}(x)\varphi_3\), \(u_3'=x\varphi_3(x)u_3\) é transportada por \(F\) para a mesma mudança com elemento \(F(x)\). A identidade decorre da propriedade homomórfica e do intertwining. O verificador inclui testes finitos de regressão; a CI ainda precisa confirmar a implementação.

Detalhes: [AH.7.554-C15](../diario_de_pesquisa/etapa-583cz3ah7-554-c15-naturalidade-mudancas-secao-m2-m3-2026-12-31.md).


## 30.122 — AH.7.555-C15: covariância dos levantamentos centrais

Para \(F:N_3\to N_2\) induzida por \(P^{-1}\), o vetor de expoentes transforma-se por \(v_2=P^{-1}v_3\). Logo, o levantamento central \(L_{r_3}(v_3,k)=(v_3,k+r_3^Tv_3)\) corresponde a \(L_{r_2}\), com \(r_2=P^Tr_3\pmod2\). A igualdade \(r_2^Tv_2=r_3^Tv_3\) prova a comutatividade do transporte. A verificação computacional de todos os 16 vetores está pendente.

Detalhes: [AH.7.555-C15](../diario_de_pesquisa/etapa-583cz3ah7-555-c15-covariancia-levantamentos-centrais-m2-m3-2026-12-31.md).


## 30.123 — AH.7.556-C15: correção da base integral de M3

A base M3 anteriormente usada, \((-2,0,3,0),(-1,-3,0,3)\), tinha gcd dos menores máximos igual a 3 e, portanto, gerava sub-reticulado de índice 3. A base integral saturada corrigida é \((2,0,-3,0),(1,-1,-2,1)\), que é exatamente a imagem da base de M2 por \(P\). AH.542 e AH.544 foram atualizadas; as auditorias dependentes precisam ser reexecutadas. Também foi corrigida em AH.553 a comparação de expoentes para usar \(P^{-1}H_3e_i\).

Detalhes: [AH.7.556-C15](../diario_de_pesquisa/etapa-583cz3ah7-556-c15-correcao-base-integral-m3-transporte-estabilizador-2026-12-31.md).


## 30.124 — AH.7.557-C15: recomputação dos estabilizadores

As frequências anteriores de M3 não devem ser reutilizadas porque a base usada era um sub-reticulado de índice 3. AH.557 enumera novamente as tuplas de relações admissíveis e os subgrupos de resíduos em \(\mathbb F_2^2\), usando a base saturada corrigida. Os novos valores serão incorporados após aprovação da CI.

Detalhes: [AH.7.557-C15](../diario_de_pesquisa/etapa-583cz3ah7-557-c15-recomputacao-estabilizadores-base-saturada-m3-2026-12-31.md).


## 30.125 — AH.7.558-C15: covariância dos estabilizadores M2–M3

A base saturada corrigida de M3 é a imagem pela matriz unimodular \(P\) da base de M2. AH.558 testa se o transporte de AH.553 preserva exatamente os subgrupos coordenados de \(\mathbb F_2^2\), e não apenas suas cardinalidades. A conclusão permanece restrita ao ansatz finito de classe dois.

Detalhes: [AH.7.558-C15](../diario_de_pesquisa/etapa-583cz3ah7-558-c15-covariancia-estabilizadores-transporte-m2-m3-2026-12-31.md).


## 30.126 — AH.7.559-C15: auditoria integrada do transporte M2–M3

A falha histórica da CI AH.554 ocorreu em uma revisão anterior à correção de AH.553. AH.559 reexecuta a cadeia de transporte, mudança de seção, levantamento central, base integral e estabilizadores usando as versões atuais dos verificadores. A homologação depende da CI integrada.

Detalhes: [AH.7.559-C15](../diario_de_pesquisa/etapa-583cz3ah7-559-c15-auditoria-integrada-transporte-m2-m3-2026-12-31.md).


## 30.127 — AH.7.560-C15: transporte integral bidirecional

AH.560 verifica separadamente que a matriz \(P\) é unimodular, que suas identidades de entrelaçamento valem nos dois sentidos e que a base saturada corrigida de M3 é a imagem da base de M2. Isso não substitui a validação do transporte dos parâmetros centrais.

Detalhes: [AH.7.560-C15](../diario_de_pesquisa/etapa-583cz3ah7-560-c15-transporte-integral-bidirecional-m2-m3-2026-12-31.md).


## 30.128 — AH.7.561-C15: regressão consolidada da naturalidade

A etapa reúne os verificadores de transporte dos parâmetros centrais, naturalidade da mudança de seção, covariância dos levantamentos centrais e equivalência integral bidirecional. Os testes finitos são regressões computacionais e não ampliam o escopo matemático para uma classificação completa de extensões.

Detalhes: [AH.7.561-C15](../diario_de_pesquisa/etapa-583cz3ah7-561-c15-regressao-consolidada-naturalidade-m2-m3-2026-12-31.md).


## 30.129 — AH.7.562-C15: correção do termo central de ordenação

A falha da regressão AH.561 foi localizada na omissão dos termos centrais produzidos ao multiplicar, na ordem canônica, as imagens dos geradores. AH.553 foi corrigida para calcular esse produto explicitamente; a nova CI AH.562 reexecuta a cadeia de naturalidade. A etapa permanece pendente até a CI.

Detalhes: [AH.7.562-C15](../diario_de_pesquisa/etapa-583cz3ah7-562-c15-correcao-termo-central-ordenacao-transporte-m2-m3-2026-12-31.md).


## 30.130 — AH.7.563-C15: recomputação dos padrões de estabilizadores

AH.563 reexecuta os verificadores AH.547–548 com a base saturada corrigida, remove a exigência prévia de cinco padrões por modelo e registra somente o que for efetivamente encontrado. A CI inclui as regressões AH.557, AH.558 e AH.562.

Detalhes: [AH.7.563-C15](../diario_de_pesquisa/etapa-583cz3ah7-563-c15-recomputacao-padroes-estabilizadores-kernel-corrigido-2026-12-31.md).


## 30.131 — AH.7.564-C15: órbitas de gauge e estabilizadores

A etapa confronta as órbitas de gauge de AH.532 com os estabilizadores recomputados usando kernels saturados, reutilizando as regressões AH.557–558. A CI \`53062857853\` aprovou a regressão integrada das órbitas, dos estabilizadores e do transporte M2–M3. A etapa está homologada computacionalmente apenas no ansatz finito de classe dois; não identifica órbitas com classes de \(H^2\), não classifica todas as extensões centrais e não resolve \(\operatorname{Wh}(C_{15})\).

Detalhes: [AH.7.564-C15](../diario_de_pesquisa/etapa-583cz3ah7-564-c15-orbitas-gauge-estabilizadores-2026-12-31.md).


## 30.132 — AH.7.565-C15: núcleo da ação de mudança de levantamento

A ação finita de mudança dos levantamentos é dada por \(b'=b+(I+H^T)u\) e \(q'=q+a^Tu\), com \(u\in\mathbb F_2^4\). Seu estabilizador em cada tupla é o núcleo do mapa linear \(\Delta_{H,a}(u)=((I+H^T)u,a^Tu)\). O cálculo exato dá dimensão 3 para M1 e dimensão 2 para M2 e M3. Assim, os tamanhos das órbitas são respectivamente 2, 4 e 4; combinados com as 128, 64 e 64 tuplas admissíveis, explicam as 64, 16 e 16 órbitas da AH.564.

Na AH.565, a classificação da ação de mudança de levantamento foi estabelecida no ansatz finito. A ressalva provisória quanto à identificação com cohomologia e à completude do ansatz foi superada pela demonstração de AH.566. A CI `53063154828` aprovou o verificador exato; AH.565 está homologada computacionalmente no escopo finito.

Detalhes: [AH.7.565-C15](../diario_de_pesquisa/etapa-583cz3ah7-565-c15-nucleo-acao-gauge-2026-12-31.md).


## 30.133 — AH.7.566-C15: classificação das extensões centrais por C₂

AH.566 fecha a lacuna entre as apresentações de classe dois e a cohomologia: toda extensão central de \(\Gamma_i\) por \(C_2\) produz os parâmetros \((c,b,q)\), e toda tupla que satisfaz as relações auditadas constrói uma extensão. Isomorfismos de extensões sobre a identidade do núcleo e do quociente são exatamente as mudanças de levantamento já descritas pela ação de gauge. Portanto as órbitas são bijetivas a \(H^2(\Gamma_i;\mathbb F_2)\). Como \(M_i\) é \(K(\Gamma_i,1)\), as dimensões independentes de AH.473 são 6, 4 e 4; os números de classes são 64, 16 e 16, iguais às contagens anteriores.

O resultado vale para extensões centrais por \(C_2\) com ação trivial no núcleo. Não se estende automaticamente a outros núcleos e não determina \(\operatorname{Wh}(C_{15})\). A prova estrutural está registrada e a CI `53063565681` aprovou a enumeração e a concordância independente.

Detalhes: [AH.7.566-C15](../diario_de_pesquisa/etapa-583cz3ah7-566-c15-extensoes-centrais-cohomologia-2026-12-31.md).


## 30.134 — AH.7.567-C15: bases explícitas para a cohomologia das extensões

A AH.567 transforma a classificação de AH.566 em coordenadas lineares. Na ordem \((c_{01},c_{02},c_{03},c_{12},c_{13},c_{23},b_0,b_1,b_2,b_3,q)\), as tuplas válidas são subespaços de dimensões 7, 6 e 6. As imagens de gauge têm postos 1, 2 e 2, logo os quocientes têm dimensões 6, 4 e 4. Uma escolha de bases é: M1 \([b_3],[b_1],[b_0],[c_{13}],[c_{03}],[c_{01}]\); M2 \([b_3],[c_{03}],[c_{02}+b_2],[c_{01}+b_2]\); M3 \([b_3],[c_{03}],[c_{02}+c_{23}+b_2],[c_{01}+c_{13}+b_2]\). Pela AH.566, essas são bases de \(H^2(\Gamma_i;\mathbb F_2)\).

As bases são escolhas de complemento e não são canônicas. A comparação com UCT/Bockstein foi explicitada na AH.568; a identificação com geradores cohomológicos geométricos permanece em aberto. CI `53063813698` aprovada; AH.567 homologada computacionalmente.

Detalhes: [AH.7.567-C15](../diario_de_pesquisa/etapa-583cz3ah7-567-c15-bases-explicitas-h2-2026-12-31.md).


## 30.135. Pareamento global de \(H^2\), bases de extensão e UCT/Bockstein (AH.7.568-C15)

A AH.568 constrói cociclos globais a partir das extensões centrais por \(C_2\) classificadas em AH.566 e os avalia em cadeias bar. As seis cadeias de comutadores de translações e as cadeias de Tor de AH.7516 não bastavam, isoladamente, para M1. Acrescentaram-se ciclos mistos
\[
[s\mid t^u]-[t^u\mid s],\qquad Hu=u,
\]
que são ciclos porque \(s\) e \(t^u\) comutam. O pareamento com a base AH.567 tem postos 6, 4 e 4, iguais às dimensões de \(H^2(M_i;\mathbb F_2)\); portanto, as famílias de ciclos usadas geram \(H_2(M_i;\mathbb F_2)\).

Na base AH.567, a redução do produto dos geradores integrais de \(H^1\) é
\[
M1:\ [b_3]+[b_1],\qquad M2:\ 0,\qquad M3:\ 0.
\]
As avaliações nas cadeias de Tor são \((0,1)\), \((0)\), \((0)\), reproduzindo a componente torsional de AH.501–502. Para as classes adicionais de \(H^1(\mathbb F_2)\), os quadrados \(Sq^1(\alpha)=\alpha^2\), que são as reduções dos Bocksteins integrais de grau um, são \([b_0],[b_1]\) em M1 e \([b_3]\) em M2/M3. Seus postos são 2, 1 e 1, como exige a contribuição \(\operatorname{Ext}(H_1,\mathbb F_2)\) da UCT. Não se deve confundir essa operação com o Bockstein \(H^2(\mathbb F_2)\to H^3(\mathbb Z)\).

A auditoria também encontrou e corrigiu a rede-norma no cálculo de AH.471: o denominador de \(H^2(C_2;M)\) é \((1+H^T)M\), para o módulo inteiro \(M=\mathbb Z^4\), e não \((1+H^T)M^{C_2}\). Isso altera as projeções livres para \((1,6),(-2,6),(2,-6)\). Em M2/M3, o produto integral é divisível por dois e sua redução módulo dois é zero; em M1 a redução é \([b_3]+[b_1]\).

Verificador: \`verificadores/ah7568_c15_h2_bar_pairing.py\`. CI `53065195684` aprovada; AH.568 homologada computacionalmente no escopo declarado.


## 30.136. Tabela completa de \(H^1(\mathbb F_2)\otimes H^1(\mathbb F_2)\to H^2(\mathbb F_2)\) (AH.7.569-C15)

A AH.569 avalia todos os cociclos cup nas famílias bar que AH.568 provou gerarem \(H_2(M_i;\mathbb F_2)\), e resolve cada vetor de avaliação na base AH.567. Em M1, com base \((x_1,x_2,u_1,u_2)\), o produto misto adicional é
\[
u_1\smile u_2=[c_{01}]\ne0.
\]
As demais entradas são:
\[
\begin{array}{c|cccc}
\smile&x_1&x_2&u_1&u_2\\\hline
x_1&0&b_3+b_1&b_0&b_1\\
x_2&b_3+b_1&0&c_{03}+c_{01}&b_1+c_{13}\\
u_1&b_0&c_{03}+c_{01}&b_0&c_{01}\\
u_2&b_1&b_1+c_{13}&c_{01}&b_1
\end{array}
\]
Em M2, na base \((x_1,x_2,u)\), a tabela é
\[
\begin{array}{c|ccc}
\smile&x_1&x_2&u\\\hline
x_1&0&0&c_{03}\\
x_2&0&0&b_3\\
u&c_{03}&b_3&b_3
\end{array}
\]
e em M3:
\[
\begin{array}{c|ccc}
\smile&x_1&x_2&u\\\hline
x_1&0&0&b_3+c_{03}\\
x_2&0&0&c_{03}\\
u&b_3+c_{03}&c_{03}&b_3
\end{array}
\]
Os postos das imagens são 6, 2 e 2. Logo, em M1 o mapa cup de grau (1,1) é sobrejetivo em \(H^2(M_1;\mathbb F_2)\); em M2/M3 sua imagem é \(\langle[b_3],[c_{03}]\rangle\). A tabela é relativa às bases escolhidas e não torna canônica a multiplicação no quociente \(W_i\).

Verificador: \`verificadores/ah7569_c15_complete_mod2_h1_cup_table.py\`. CI `53065582941` aprovada; AH.569 homologada computacionalmente.


## 30.137. Normalização integral da forma de interseção livre (AH.7.570-C15)

AH.505 fornece uma base \((\bar z,w)\) do reticulado livre com matriz \(\left(\begin{smallmatrix}0&1\\1&m_i\end{smallmatrix}\right)\). Como AH.506 demonstra que \(M_i\) é spin, a fórmula de Wu dá \(\langle x^2,[M_i]\rangle=0\pmod2\) para todo \(x\in H^2(M_i;\mathbb F_2)\). Em particular, \(m_i\) é par. Escrevendo \(m_i=2k_i\) e tomando \(w'=w-k_i\bar z\), obtém-se \((w')^2=0\) e \(\bar z\cdot w'=1\). Portanto, a forma integral livre é isométrica à forma hiperbólica
\[
U=\begin{pmatrix}0&1\\1&0\end{pmatrix}
\]
em M1, M2 e M3. O resultado não determina os pareamentos de ligação torsionais nem o anel cohomológico integral completo.

Verificador: \`verificadores/ah7570_c15_hyperbolic_intersection_form.py\`. CI `53065902289` aprovada; AH.570 homologada computacionalmente.


## 30.138. Pareamento de ligação torsional em graus dois e três (AH.7.571-C15)

A dualidade de Poincaré fornece um pareamento de ligação perfeito
\[
\operatorname{Tor}H^2(M_i;\mathbb Z)\times
\operatorname{Tor}H^3(M_i;\mathbb Z)\longrightarrow\mathbb Q/\mathbb Z.
\]
Os grupos são \((\mathbb Z/2)^2\) em M1 e \(\mathbb Z/2\) em M2/M3. Portanto, o pareamento assume valores \(0\) e \(1/2\); após multiplicação por dois, é um pareamento não degenerado sobre \(\mathbb F_2\). Sob mudanças independentes de base, seu tipo abstrato é a matriz identidade de ordem 2 em M1 e de ordem 1 em M2/M3.

AH.568 identifica as reduções dos geradores torsionais de \(H^2\) como \([b_0],[b_1]\) em M1 e \([b_3]\) em M2/M3. A construção explícita dos cociclos que formam a base dual em \(\operatorname{Tor}H^3\), e portanto a matriz do pareamento em bases geométricas fixadas, permanece aberta. O pareamento de ligação não é a torção de Whitehead.

Verificador: \`verificadores/ah7571_c15_torsion_linking_pairing.py\`. CI AH.571 pendente.


## 30.139. Cociclos integrais de Bockstein em grau três (AH.7.572-C15)

Para cada cociclo normalizado \(f:G^2\to\mathbb F_2\) da base AH.567, seja \(\widetilde f:G^2\to\{0,1\}\) seu levantamento inteiro canônico. A cocadeia
\[
B_f(g,h,k)=\frac{\widetilde f(h,k)-\widetilde f(gh,k)+\widetilde f(g,hk)-\widetilde f(g,h)}{2}
\]
é integral porque \(f\) satisfaz a identidade de cociclo módulo dois. Além disso,
\[
\delta B_f=\frac12\delta^2\widetilde f=0,
\]
de modo que \(B_f\) é um cociclo integral normalizado de grau três e representa o Bockstein de \(f\) para a sequência \(0\to\mathbb Z\xrightarrow{2}\mathbb Z\to\mathbb F_2\to0\).

AH.572 constrói seis fórmulas em M1 e quatro em M2/M3, uma para cada vetor da base de \(H^2(-;\mathbb F_2)\). A construção é explícita ao nível de cocadeias globais. Ainda não identifica quais combinações são não nulas ou independentes em \(H^3(-;\mathbb Z)\): isso requer avaliar em ciclos integrais de grau três ou obter um complexo de cadeias com redução Smith/Hermite. Portanto, não se deve confundir a existência de representantes cociclos com uma base da torção de \(H^3\).

Verificador: \`verificadores/ah7572_c15_integral_bockstein_3cocycles.py\`. CI AH.572 pendente.


## 30.140. Postos exatos do Bockstein de grau dois (AH.7.573-C15)

A sequência \(0\to\mathbb Z\xrightarrow{2}\mathbb Z\to\mathbb F_2\to0\) fornece
\[
H^2(M;\mathbb Z)\to H^2(M;\mathbb F_2)
\xrightarrow{\beta_2}H^3(M;\mathbb Z)
\xrightarrow{2}H^3(M;\mathbb Z).
\]
Consequentemente, \(\ker\beta_2\) é exatamente a imagem da redução integral, e \(\operatorname{im}\beta_2=H^3(M;\mathbb Z)[2]\). Usando os grupos aditivos estabelecidos em AH.470, obtêm-se os postos (M1/M2/M3): \(\dim H^2(M;\mathbb F_2)=6/4/4\), \(\dim\ker\beta_2=4/3/3\) e \(\dim\operatorname{im}\beta_2=2/1/1\).

Isso fixa o tamanho do núcleo e da imagem, mas não identifica suas coordenadas na base de cociclos AH.567. Tampouco substitui a avaliação em ciclos integrais explícitos. Verificador: \`verificadores/ah7573_c15_degree2_bockstein_uct_ranks.py\`. CI pendente.


## 30.141. Redução do Bockstein e \(Sq^1\) (AH.7.574-C15)

A redução módulo dois do Bockstein integral coincide com \(Sq^1\) em grau dois:
\[
\rho_2\circ\beta_2=Sq^1:H^2(M;\mathbb F_2)\to H^3(M;\mathbb F_2).
\]
Como \(H^3(M;\mathbb Z)\cong\mathbb Z^2\oplus(\mathbb Z/2)^r\), a redução é injetiva no subgrupo de elementos anulados por 2. Segue que \(\ker\beta_2=\ker Sq^1\). Isso reformula o cálculo das coordenadas do núcleo como o cálculo da matriz de \(Sq^1\) na base AH.567, ainda não realizado. Verificador: \`verificadores/ah7574_c15_bockstein_sq1_identity.py\`. CI pendente.


## 30.142. Posto e núcleo de \(Sq^1\) (AH.7.575-C15)

Da identidade \(\rho_2\beta_2=Sq^1\) e da injetividade da redução em \(H^3(M;\mathbb Z)[2]\), obtêm-se postos 2,1,1 e dimensões de núcleo 4,3,3 em M1/M2/M3. A UCT fornece as dimensões de partida 6,4,4. O resultado é dimensional: a matriz de \(Sq^1\) na base AH.567, as coordenadas do núcleo e representantes explícitos da imagem permanecem por calcular. Verificador: \`verificadores/ah7575_c15_sq1_rank_kernel_dimensions.py\`. CI pendente.


## 30.143. Auditoria do complexo bar para coordenadas de \(Sq^1\) (AH.7.576-C15)

Os verificadores atuais constroem cociclos de grau três por Bockstein e ciclos bar de grau dois, mas não uma base de \(H_3(M;\mathbb F_2)\) nem mapas de comparação de cadeias em grau três. Assim, os postos de AH.575 são conhecidos, porém as entradas da matriz de \(Sq^1\) na base AH.567 não são dedutíveis dos dados atualmente certificados. A próxima construção deve fornecer um modelo finito de cadeias até grau quatro, com diferenciais, bases de ciclos/fronteiras e comparação verificada com o bar normalizado. Não se introduzem coordenadas conjecturais.


## 30.144. Auditoria exata das dimensões de \(Sq^1\) (AH.7.577-C15)

A sequência exata de coeficientes dá \(0\to H^2(M;\mathbb Z)/2\to H^2(M;\mathbb F_2)\xrightarrow{\beta_2}H^3(M;\mathbb Z)[2]\to0\). Como \(\rho_2\beta_2=Sq^1\) e a redução é injetiva em \(H^3(M;\mathbb Z)[2]\), os postos são 2,1,1 e as dimensões dos núcleos são 4,3,3. Trata-se de uma dedução dimensional condicionada aos grupos integrais AH.470, não de um cálculo das entradas da matriz de \(Sq^1\). Verificador: \`verificadores/ah7577_c15_exact_sequence_sq1_audit.py\`. CI pendente.


## 30.145. Auditoria estrutural de um modelo finito (AH.7.578-C15)

Para a extensão (1\to\mathbb Z^4\to\Gamma\to C_2\to1), a sequência espectral LHS começa em (E_2^{p,q}=H^p(C_2;H^q(\mathbb Z^4;\mathbb F_2))), com (H^q(\mathbb Z^4;\mathbb F_2)=\Lambda^q(H^1(\mathbb Z^4;\mathbb F_2))). A extensão não cindida e os diferenciais subsequentes precisam ser tratados. AH.578 é auditoria de estrutura e requisitos, não uma resolução finita concluída. Verificador: `verificadores/ah7578_c15_finite_model_structure.py`. CI pendente.


## 30.146. Grade racional invariante (AH.7.579-C15)

Para (f(x)=Hx+a/2) em (T^4), a grade (G_2=(\frac12\mathbb Z^4)/\mathbb Z^4) é preservada. O verificador confirma a permutação involutiva dos 16 vértices nos modelos M1–M3. O refinamento poliédrico comum de uma decomposição finita e sua imagem por (f), seguido de subdivisão baricêntrica, fornece o caminho para um complexo simplicial finito equivariante. Ainda faltam a enumeração explícita das células, as matrizes de fronteira e a comparação de cadeias com o bar. CI pendente.


## 30.147. Arranjo periódico de hiperplanos (AH.7.580-C15)

No recobrimento (mathbb R^4), a família (x_i=k/2) e sua imagem por (f(x)=Hx+a/2) formam um arranjo racional periódico finito módulo (mathbb Z^4). A involução afim troca as famílias, pois (f^2) é translação integral. As células e faces do arranjo fornecem uma decomposição poliédrica candidata; a enumeração do poset de faces, a regularidade e as matrizes de fronteira ainda não foram produzidas. CI pendente.


## 30.148. Vértices exatos do arranjo (AH.7.581-C15)

A enumeração de interseções de quatro hiperplanos com normais independentes, resolvida sobre ℚ, produz 192 vértices no toro para M1, 96 para M2 e 128 para M3. A involução afim permuta exatamente esses conjuntos. O resultado é somente o 0-esqueleto; incidências de arestas e faces e o complexo de cadeias continuam em aberto. CI pendente.


## 30.149. Estratos unidimensionais no cubo fundamental (AH.7.582-C15)

Foi implementado um enumerador exato dos segmentos consecutivos determinados por retas de interseção de triplas de hiperplanos. A contagem é feita no cubo fechado e deduplicada por extremos racionais. Ainda não há colagem das faces opostas, portanto não se interpreta o resultado como contagem de arestas no toro. CI pendente.


## 30.150. Quociente toroidal dos segmentos (AH.7.583-C15)

Cada segmento levantado é codificado pelos extremos módulo \(\mathbb Z^4\) e pelo vetor de deslocamento, a menos de reversão. O verificador compara os descritores sob a aplicação afim. Esta auditoria ainda não produz o poset completo nem um complexo celular; CI pendente.


## 30.151. Auditoria dos extremos dos segmentos (AH.7.584-C15)

Os extremos dos segmentos no cubo são classificados como vértices genuínos do arranjo ou cortes artificiais na fronteira do domínio fundamental. Estes últimos não devem ser tratados como 0-células do toro antes da colagem. CI pendente.


## 30.152. Classes toroidais dos extremos (AH.7.585-C15)

Os extremos dos segmentos são identificados módulo \(\mathbb Z^4\). O verificador exige cobertura dos vértices exatos e invariância das classes sob a involução afim. A operação cola pontos extremos, não segmentos; não produz ainda contagem de arestas no toro nem complexo celular. CI pendente.


## 30.153. Incidência entre extremos e segmentos (AH.7.586-C15)

Foi construída a relação entre classes de extremos e descritores de segmentos no toro, preservando as duas incidências de um laço. A invariância sob a involução é testada computacionalmente. Ainda não se trata da decomposição celular maximal: segmentos colineares consecutivos podem precisar ser concatenados. CI pendente.


## 30.154. Germes tangentes e continuidade (AH.7.587-C15)

Os germes tangentes exteriores dos segmentos são reduzidos a vetores inteiros primitivos e agrupados por classe de extremo no toro. Germes opostos indicam candidatos a continuidade colinear. A concatenação não é automática: é preciso excluir interseções genuínas do arranjo e sobreposições. CI pendente.


## 30.155. Assinaturas de incidência nos extremos (AH.7.588-C15)

Para cada classe de extremo, registram-se as famílias de hiperplanos incidentes e calcula-se o posto racional das normais. Posto pelo menos quatro identifica candidatos a vértices genuínos, sem equivaler a uma classificação CW completa. A invariância afim das classes de extremos é testada. CI pendente.


## 30.156. Compatibilidade entre incidência e germes tangentes (AH.7.589-C15)

Cruza-se cada germe tangente com as normais dos hiperplanos ativos que o anulam. O posto racional fornece um teste local de compatibilidade, sem demonstrar maximalidade de arestas nem estrutura CW completa. CI pendente.


## 30.157. Alinhamento por translações inteiras (AH.7.590-C15)

Pares de germes opostos na mesma classe toroidal são alinhados por diferenças em \(\mathbb Z^4\). Isso estabelece compatibilidade local de pontos-base no recobrimento, mas não prova adjacência dos intervalos nem maximalidade de arestas. CI pendente.


## 30.158. Auditoria dos intervalos após alinhamento (AH.7.591-C15)

Após alinhar por translação inteira dois germes opostos, os intervalos unilaterais têm parâmetros racionais positivos e interiores disjuntos localmente. Pares na mesma direção são registrados como possíveis sobreposições. Isso não demonstra maximalidade global nem estrutura CW completa. CI pendente.


## 30.159. Auditoria de sobreposição na mesma direção (AH.7.592-C15)

Comparam-se pares de germes com mesma classe-base e mesma direção, após alinhamento por translação inteira. Os intervalos \\(0,L\\) e \\(0,M\\) são classificados por igualdade ou inclusão. Isso identifica candidatos a sobreposição local, mas não prova identidade global de segmentos nem autoriza deduplicação. CI pendente.


## 30.160. Suportes afins e relações entre intervalos (AH.7.593-C15)

Os segmentos no cubo fundamental são agrupados por suporte de reta levantada, descrito por direção inteira primitiva e intercepto racional. Seus intervalos são comparados por igualdade, inclusão, sobreposição parcial, contato ou disjunção. O teste não identifica retas apenas transladadas por \(\mathbb Z^4\), nem classifica globalmente as arestas do toro. CI pendente.


## 30.161. Equivalência de suportes por translações inteiras (AH.7.594-C15)

Para pares de segmentos com a mesma direção primitiva, procura-se uma translação inteira que alinhe os suportes levantados. A busca reduz a ambiguidade paralela módulo a direção primitiva e compara os intervalos após o deslocamento parametrizado correto. O teste ainda é pareado; não consolida classes transitivas nem arestas maximais. CI pendente.


## 30.162. Axiomas da equivalência de suportes (AH.7.595-C15)

A relação de equivalência de suportes de AH.594 é construída sobre o conjunto finito de segmentos enumerados. O verificador testa reflexividade, simetria, transitividade e correspondência das classes com componentes do grafo relacional. As classes representam suportes de retas, não arestas maximais; a cobertura global do arranjo continua em aberto. CI pendente.


## 30.163. Uniões de intervalos nas classes de suporte (AH.7.596-C15)

Em cada classe de suporte levantado módulo translações inteiras, os intervalos são alinhados a um representante e unidos quando se sobrepõem ou se tocam. Registram-se componentes e lacunas usando aritmética racional exata. O resultado vale para a família finita enumerada, não prova completude das arestas do arranjo no toro. CI pendente.


## 30.164. Invariância afim das classes de intervalos (AH.7.597-C15)

A transformação afim é aplicada aos extremos e sua parte linear às direções primitivas. O verificador procura correspondências exatas módulo \(\mathbb Z^4\) na enumeração finita e testa se cada classe de suporte é enviada integralmente a uma classe-alvo, induzindo uma permutação bijetiva. A igualdade das uniões normalizadas de intervalos e a completude CW global não são afirmadas. CI pendente.


## 30.165. Transporte afim das uniões normalizadas de intervalos (AH.7.598-C15)

A ação afim transporta a direção primitiva \(d\) para \(Hd=cD\), com fator racional/integero exato de reparametrização, e alinha o ponto-base à classe-alvo por translação inteira. Comparam-se as uniões de intervalos normalizados usando extremos racionais e verificações de consistência nos dois extremos. A conclusão fica restrita à enumeração finita; não implica completude CW global. CI pendente.


## 30.166. Involutividade nos dados finitos de segmentos (AH.7.599-C15)

A transformação afim é aplicada aos extremos e à direção primitiva dos segmentos enumerados. O verificador procura os registros-alvo módulo \(\mathbb Z^4\), testa bijetividade e involutividade da permutação, e verifica diretamente o retorno dos extremos após duas aplicações. A conclusão é restrita à enumeração finita, sem alegar completude do 1-esqueleto toroidal. CI pendente.


## 30.167. Auditoria da cadeia de dependências (AH.7.600-C15)

Os logs de AH.594 e AH.595 revelaram falha de importação: AH.594 referenciava um caminho inexistente de AH.583 em vez do verificador AH.593. O caminho foi corrigido. Uma auditoria estática com AST verifica sintaxe e existência das dependências locais literais de AH.594–599. Isso não valida os algoritmos matemáticos nem altera as falhas históricas; novas execuções são necessárias. CI pendente.


## 30.168. Independência da ordem de enumeração das classes de suporte (AH.7.601-C15)

A partição dos segmentos finitos em classes de suportes é reconstruída em quatro ordens determinísticas e comparada como conjunto de conjuntos de chaves geométricas canônicas. Também se verifica que a relação binária coincide com a pertença à mesma classe. O teste é restrito aos registros finitos de AH.583 e não demonstra completude global no toro. CI pendente.


## 30.169. Independência da escolha do representante de suporte (AH.7.602-C15)

Para cada classe finita de suportes transladados, cada segmento é usado sucessivamente como âncora. Os intervalos são alinhados e normalizados relativamente à coordenada da âncora; as uniões são comparadas exatamente em \(\mathbb Q\). A igualdade para todas as escolhas verifica independência da representação dentro da família enumerada, sem provar completude global do 1-esqueleto toroidal. CI pendente.


## 30.170. Invariância sob translações inteiras dos levantamentos (AH.7.603-C15)

Para cada classe finita de suportes, o verificador troca a âncora por todos os segmentos e por múltiplas translações inteiras de teste, recalculando o alinhamento e a origem do parâmetro. As uniões normalizadas são comparadas exatamente em \(\mathbb Q\). A identidade de cancelamento explica a invariância geral sob a hipótese de alinhamento correto; os testes finitos não demonstram completude global do 1-esqueleto toroidal. CI pendente.


## 30.171. Reversão de orientação e normalização do levantamento (AH.7.604-C15)

A parametrização (s_d(x)=\langle x,d\rangle/\langle d,d\rangle) satisfaz (s_{-d}=-s_d); intervalos transformam-se por ([a,b]\mapsto[-b,-a]). A troca da âncora por (p+w), (w\in\mathbb Z^4), cancela na normalização entre o deslocamento de alinhamento e a origem do parâmetro. O verificador compara exatamente as uniões racionais para múltiplas translações e âncoras, além da reflexão por reversão. CI pendente; escopo restrito à enumeração finita.


## 30.172. Compatibilidade da equivalência de suportes com reversão (AH.7.605-C15)

Cada segmento orientado é substituído por seu reverso, trocando os extremos, a direção \(d\mapsto-d\) e o intervalo \([a,b]\mapsto[-b,-a]\). O verificador testa que a relação de equivalência módulo translações inteiras permanece inalterada ao reverter qualquer dos dois registros, e compara a relação não orientada com a canônica de AH.595. O escopo é a família finita de AH.583; CI pendente.


## 30.173. Separação entre suportes, segmentos e componentes de intervalos (AH.7.606-C15)

Distingue-se a classe de suporte, a classe de segmento não orientado e a componente conexa da união finita de intervalos. A identidade de segmento preserva extremos módulo \(\mathbb Z^4\), direção primitiva e deslocamento levantado a menos de sinal, evitando colapsar arcos com diferentes voltas. As componentes são uniões dos intervalos enumerados, não células globais certificadas. CI pendente.


## 30.174. Incidência e adjacência sob colagem da fronteira (AH.7.607-C15)

Os pedaços de segmentos são mantidos como registros com deslocamento levantado e direção primitiva. Seus extremos são projetados módulo \(\mathbb Z^4\), preservando duas posições de incidência mesmo para laços. Pares distintos com extremos na mesma classe toroidal, ao menos um representante na fronteira do cubo e direções primitivas não orientadas coincidentes são registrados como candidatos a adjacência colinear. Esses candidatos não são automaticamente concatenados nem certificados como arestas maximais. CI pendente.


## 30.175. Invariância afim da adjacência de fronteira (AH.7.608-C15)

A involução afim é testada sobre os registros finitos de segmentos, identificados por extremos toroidais, direção primitiva e deslocamento levantado a menos de sinal. A orientação induzida determina a permutação dos slots de incidência. A relação de adjacência candidata é comparada como pares não ordenados de incidências e classe do vértice. O teste não certifica concatenação maximal nem completude CW. CI pendente.


## 30.176. Continuidade do registro técnico: AH.7.609–AH.7.638-C15

As etapas AH.7.609–638 estendem a análise da representação finita de segmentos e germes no quociente toroidal. O trabalho distingue compatibilidade direcional local, classes de suportes por translações inteiras, uniões finitas de intervalos, identidade de segmentos não orientados e incidências de extremidade. A sequência também testa reversão de orientação, escolha de âncora, mudanças de levantamento e invariância sob a involução afim. Esses testes permanecem relativos aos registros finitos enumerados: não certificam, por si, a completude do 1-esqueleto toroidal, um complexo CW global, links locais completos ou concatenações maximais.

As auditorias de AH.609 e AH.610 têm homologação condicionada/CI pendente; AH.612 não foi homologada, pois sua CI falhou. AH.611 e AH.613–631 possuem resultados finitos registrados, com ressalvas próprias. AH.619 foi corrigida após contraexemplo: componentes antigas não se dividem sob o refinamento considerado, mas novas componentes disjuntas podem surgir. AH.632–633 impõem condições de descida à estrutura toroidal (rede, holonomia e translação); na família testada, apenas a identidade passa por todos os filtros. AH.634–638 mostram que a enumeração recortada no cubo padrão não é automaticamente equivariante sob a conjugação afim; a discrepância de segmentos não implica não-equivalência topológica.

## 30.177. Comparação de scaffolds, incidências e auditoria geométrica: AH.7.639–AH.7.659-C15

As etapas AH.639–657 comparam direções normais, hiperplanos afins, vértices de posto quatro, incidências, germes e grafos finitos em domínios adaptados. Os resultados incluem 126 vértices no scaffold transportado e 155 no padrão, com 67 comuns; após deduplicação, 56 hiperplanos distintos transportados e 36 padrão. A comparação é combinatória e geométrica no domínio finito especificado, não uma classificação do complemento topológico.

**Correção obrigatória de interpretação (AH.658–659):** equações proporcionais representam o mesmo hiperplano geométrico e devem ser deduplicadas antes da contagem de incidências. A deduplicação reduz 64/38 registros a 56/36 hiperplanos distintos. O histograma correto de Δ=m_transportado−m_padrão nos 67 vértices comuns é {−3:5, −2:13, −1:23, 0:23, 1:3}. Esse resultado substitui a interpretação geométrica anterior das AH.641–649 baseada em registros brutos. As assinaturas AH.653–655 continuam sendo fingerprints da representação finita e não provam trivialidade do grupo de automorfismos. Ver [AH.658](../diario_de_pesquisa/etapa-583cz3ah7-658-c15-auditoria-deduplicacao-geometrica-2027-01-01.md) e [AH.659](../diario_de_pesquisa/etapa-583cz3ah7-659-c15-multiplicidades-incidencia-deduplicadas-2027-01-01.md).

## 30.178. Isometrias, invariância afim e distinção métrico-projetiva: AH.7.660–AH.7.670-C15

As AH.660–667 investigam transformações e isometrias no cubo adaptado. A enumeração das 384 isometrias assinadas preserva os dados de separação e margens nas condições registradas; a AH.650, em questão anterior, encontrou apenas a identidade estabilizando o conjunto dos 67 vértices comuns. Esses resultados não devem ser extrapolados para qualquer grafo, para outros domínios ou para equivalência topológica global. As AH.668–669 separam invariância projetiva de variação métrica: cisalhamentos racionais preservam a disjunção de direções, mas alteram ângulos. A AH.670 verifica incidências exatas sob 12 transformações racionais invertíveis, transformando simultaneamente domínio, pontos e hiperplanos; recortar novamente em domínio fixo é uma operação distinta.

## 30.179. Componentes e perfis dos grafos bipartidos de incidência: AH.7.671–AH.7.674-C15

A AH.671 compara os grafos bipartidos finitos de incidência: 182 nós e 581 arestas na família transportada, contra 191 nós e 768 arestas na padrão; o refinamento conjunto 1-WL estabiliza em seis rodadas e distingue os grafos. A AH.672 detalha componentes e vizinhanças; a componente não trivial transportada tem 18 hiperplanos, 126 vértices e 581 arestas, enquanto a padrão tem 28 hiperplanos, 155 vértices e 768 arestas. A AH.673 identifica, na componente principal, um bloco biconexo transportado e, no padrão, uma articulação de grau 7, uma ponte e dois blocos. A AH.674 refina o perfil local: a articulação padrão é um nó-vértice adjacente a hiperplanos de graus 1, 5, 13, 35, 50, 51 e 76; o hiperplano de grau 1 forma a ponte. A componente transportada permanece em um único bloco biconexo.

**Limite de interpretação:** todos esses invariantes pertencem aos grafos finitos de incidência definidos pelo modelo. Não são invariantes do complemento topológico do arranjo e não demonstram, isoladamente, equivalência ou não-equivalência de espaços, nem determinam uma classe de torção de Whitehead.

## 30.180. Estado editorial e próxima verificação

O estado técnico publicado deve acompanhar o [índice-mestre](../indice-mestre.md), que contém os registros individuais e seus certificados. A sequência AH.609–674 não substitui os arquivos de etapa, verificadores e resultados de CI; cada afirmação deve ser lida com o estado específico de homologação indicado no registro correspondente. A próxima etapa indicada é **AH.7.675-C15**: recalcular independentemente os invariantes das duas componentes do grafo de adjacência e determinar suas imagens sob as 384 isometrias. A enumeração de 384 transformações deve ser feita no espaço e na representação exatos definidos pelo modelo, sem inferir equivalência topológica a partir de órbitas combinatórias.

A torção de Whitehead em C15 permanece explicitamente **não encerrada nesta linha de investigação** até que a classe pertinente esteja determinada no grupo de Whitehead com as identificações e hipóteses geométricas necessárias. Resultados algébricos anteriores sobre representantes específicos de autoaplicações de espaços lens não são automaticamente uma resolução desta questão distinta.


## 30.181. Grafos de adjacência e ação das isometrias do cubo (AH.7.675-C15)

A AH.7.675 recalcula os grafos de interseção por pares dos hiperplanos distintos nas duas famílias, transportada e padrão, e enumera as imagens sob as 384 isometrias assinadas do cubo parâmetro. A auditoria encontrou uma falha na AH.657: a contagem de arestas usava metade do número de vértices, pois aplicava `sum(deg.values())//2` a um histograma de frequências. Além disso, os registros antigos de fronteira transformavam-se em níveis (y_i=0,1/2), e não nas faces (y_i=0,1). A fronteira herdada tem órbita 16 e estabilizador 24; a fronteira correta do cubo é preservada por todo o grupo.

Com as faces verdadeiras do cubo, o grafo transportado tem 48 nós e 30 arestas, com uma componente de 10 nós e 38 isolados; o padrão tem 31 nós e 156 arestas, com uma componente de 23 nós e 8 isolados. Ambos têm um bloco biconexo na componente não trivial, sem articulações ou pontes. Cada grafo tem 384 imagens geométricas distintas e estabilizador trivial. A reprodução da fronteira herdada, com a contagem de arestas corrigida, produz 48/27 e 28/110 nós/arestas; esses dados são apenas históricos e não substituem a definição geométrica correta.

Os invariantes são dos grafos finitos de interseção no cubo adaptado. Não provam equivalência ou não-equivalência topológica global e não determinam a classe de Whitehead pertinente a C15. Ver [registro AH.7.675-C15](../diario_de_pesquisa/etapa-583cz3ah7-675-c15-invariantes-grafo-adjacencia-isometrias-2027-01-01.md).


## 30.182. Auditoria independente por determinantes de Cramer (AH.7.676-C15)

A AH.7.676 reconstrói os grafos de adjacência da seção 30.181 com um solucionador independente baseado na regra de Cramer e aritmética racional exata. A CI [53094927376](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53094927376) foi aprovada. Foram reproduzidos os 48 nós/30 arestas da família transportada e os 31 nós/156 arestas da padrão, assim como os histogramas de graus completos e as multiplicidades dos testemunhos de interseção. A auditoria também reproduziu os 126 e 155 vértices de posto quatro e os 67 vértices comuns após deduplicação geométrica.

A primeira execução do novo verificador revelou uma conversão incorreta do lado direito duplicado dos hiperplanos; após a correção, a execução passou. Isso reforça a reprodutibilidade dos invariantes finitos da AH.675, sem ampliar seu alcance matemático. Os resultados não implicam equivalência ou não-equivalência topológica global e não resolvem a classe pertinente de torção de Whitehead em C15. Ver [registro AH.7.676-C15](../diario_de_pesquisa/etapa-583cz3ah7-676-c15-auditoria-independente-cramer-2027-01-01.md).


## 30.183. Triângulos e mistura de graus nos grafos (AH.7.677-C15)

A AH.7.677 calcula invariantes locais adicionais dos grafos certificados nas seções 30.181–30.182. O grafo transportado possui 34 triângulos, 165 wedges e 102 wedges fechados, com transitividade global 0,618181818182. O grafo padrão possui 465 triângulos, 2.122 wedges e 1.395 wedges fechados, com transitividade 0,65739868049. Os tamanhos das componentes são 10 mais 38 isolados no transportado e 23 mais 8 isolados no padrão. As distribuições de incidência triangular por vértice e os histogramas de pares de graus nas arestas são calculados pelo verificador.

A CI [53095673426](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53095673426) passou após correção de uma asserção de controle: a identidade de incidência triangular exige ponderar cada frequência pelo número de triângulos incidentes. Os invariantes distinguem os grafos finitos analisados, mas não implicam conclusão sobre equivalência topológica global nem resolvem a classe de Whitehead de C15. Ver [registro AH.7.677-C15](../diario_de_pesquisa/etapa-583cz3ah7-677-c15-triangulos-mistura-graus-grafos-2027-01-01.md).


## 30.184. Estrutura de cliques dos grafos (AH.7.678-C15)

A AH.7.678 enumera exatamente os cliques maximais dos grafos de adjacência auditados. O grafo transportado tem 48 cliques maximais, número de clique 5 e três cliques máximos; o histograma por tamanho é {1:38, 2:1, 3:2, 4:4, 5:3}. O grafo padrão tem 130 cliques maximais, número de clique 7 e 46 cliques máximos; o histograma é {1:8, 4:9, 5:32, 6:35, 7:46}. A CI [53095979546](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53095979546) passou. A diferença distingue os grafos finitos nesta representação, sem implicar equivalência ou não-equivalência topológica global e sem resolver a classe de Whitehead pertinente a C15. Ver [registro AH.7.678-C15](../diario_de_pesquisa/etapa-583cz3ah7-678-c15-estrutura-cliques-2027-01-01.md).


## 30.185. Número cromático exato dos grafos de adjacência (AH.7.679-C15)

A AH.7.679 determina os números cromáticos exatos dos grafos finitos de adjacência. Para a família transportada, o limite inferior por clique máxima é 5 e a coloração gulosa fornece limite superior 5; logo, `χ(G_t)=5`. Para a família padrão, os limites coincidem em 7, logo, `χ(G_s)=7`. As colorações construídas foram validadas pelo verificador DSATUR, e as cliques máximas fornecem os limites inferiores correspondentes. A CI [53096680174](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53096680174) passou. A distinção é estritamente dos grafos finitos nesta representação: não implica equivalência ou não-equivalência topológica global e não resolve a classe de Whitehead pertinente a C15. Ver [registro AH.7.679-C15](../diario_de_pesquisa/etapa-583cz3ah7-679-c15-numero-cromatico-exato-2027-01-01.md).


## 30.186. Número de independência e unicidade dos conjuntos máximos (AH.7.680-C15)

A AH.7.680 calcula exatamente os conjuntos independentes máximos por decomposição em componentes e programação dinâmica com memoização. No grafo transportado, a componente não trivial de 10 vértices tem número de independência 5 e um único conjunto máximo; somados os 38 vértices isolados, obtém-se `α(G_t)=43`, com exatamente um conjunto independente máximo. No grafo padrão, a componente de 23 vértices tem número de independência 7 e um único conjunto máximo; somados os 8 isolados, obtém-se `α(G_s)=15`, também com exatamente um conjunto máximo. As testemunhas foram verificadas como conjuntos sem arestas internas. A CI [53097100171](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53097100171) passou. São propriedades dos grafos finitos desta representação; não implicam equivalência ou não-equivalência topológica global nem determinam a classe de Whitehead pertinente a C15. Ver [registro AH.7.680-C15](../diario_de_pesquisa/etapa-583cz3ah7-680-c15-numero-independencia-conjuntos-maximos-2027-01-01.md).


## 30.187. Número de dominação dos grafos de adjacência (AH.7.681-C15)

A enumeração exata por cardinalidade, aplicada separadamente às componentes conexas, certifica `γ(G_t)=40` para o grafo transportado e `γ(G_s)=10` para o padrão. A componente não trivial exige dois vértices dominantes em ambos os casos: há 24 conjuntos dominantes mínimos na componente de 10 vértices transportada e 21 na componente de 23 vértices padrão. Os vértices isolados acrescentam 38 e 8, respectivamente; assim, os números globais são 40 e 10, com as mesmas contagens 24 e 21 de conjuntos mínimos. As testemunhas globais foram verificadas. A CI [53097455561](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53097455561) passou. Estes são invariantes combinatórios dos grafos finitos definidos na construção; não estabelecem equivalência ou não-equivalência topológica e não resolvem a classe de Whitehead pertinente a C15. Ver [registro AH.7.681-C15](../diario_de_pesquisa/etapa-583cz3ah7-681-c15-invariantes-dominacao-grafos-2027-01-01.md).


## 30.188. Conectividade por vértices das componentes não triviais (AH.7.682-C15)

A enumeração exata de conjuntos separadores certifica conectividade por vértices igual a 3 para ambas as componentes não triviais: a transportada, com 10 vértices, e a padrão, com 23. Em cada caso existe exatamente um corte mínimo de três vértices, cuja remoção foi verificada como desconectante. A reconstrução independente reproduziu os grafos completos de 48 vértices/30 arestas e 31 vértices/156 arestas. A CI [53097936512](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53097936512) passou. O resultado é restrito às componentes dos grafos finitos; não mede a conectividade do espaço topológico de colagem nem do nó e não resolve a classe de Whitehead pertinente a C15. Ver [registro AH.7.682-C15](../diario_de_pesquisa/etapa-583cz3ah7-682-c15-conectividade-vertices-grafos-2027-01-01.md).

## 30.189 — AH.7.683-C15: estrutura dos separadores mínimos

A auditoria exaustiva identificou separador mínimo único de três vértices em cada componente não trivial. No grafo transportado, o separador induz uma aresta e a remoção produz componentes residuais de tamanhos 1 e 6; cada vértice do separador conecta-se a ambas, com contagens [1,6]. No grafo padrão, o separador induz um triângulo e a remoção produz componentes de tamanhos 1 e 19; as contagens de incidência são [1,10], [1,12] e [1,16]. A execução CI 53098534025 foi aprovada.

A conclusão é estritamente combinatória: a estrutura dos separadores distingue os grafos finitos considerados, mas não estabelece equivalência nem não equivalência topológica e não determina a torção de Whitehead.

## 30.190 — AH.7.684-C15: conectividade por arestas

A busca exata sobre as componentes não triviais encontrou conectividade por arestas igual a 3 em ambos os grafos, com exatamente um corte mínimo em cada. No grafo transportado, a componente analisada tem 10 vértices e 30 arestas, e o corte produz componentes de tamanhos 1 e 9. No grafo padrão, são 23 vértices e 156 arestas, com componentes residuais de tamanhos 1 e 22. A CI [53098751375](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53098751375) passou.

A coincidência do valor 3 com a conectividade por vértices não identifica os grafos nem estabelece equivalência topológica. Os cortes são propriedades combinatórias das componentes finitas analisadas; a questão topológica de C15 e a classe de Whitehead pertinente continuam abertas. Ver [registro AH.7.684-C15](../diario_de_pesquisa/etapa-583cz3ah7-684-c15-conectividade-arestas-2027-01-01.md).

## 30.191 — AH.7.685-C15: vizinhança do vértice isolado

A auditoria confirmou que o único corte mínimo de três arestas em cada componente não trivial é exatamente a estrela de um vértice de grau 3. No grafo transportado, a remoção isola o vértice de chave `((0,1,0,2),0)), deixando os outros 9 vértices conectados. No padrão, isola `((1,-1/3,2/3,-2/3),-2)), deixando os outros 22 conectados. As três chaves de vizinhos e as arestas exatas constam no log da CI [53099422558](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53099422558), aprovada.

Assim, a conectividade por arestas 3 é realizada por uma estrela local em ambos os grafos. O achado permanece combinatório e não resolve equivalência topológica nem a classe de Whitehead. Ver [registro AH.7.685-C15](../diario_de_pesquisa/etapa-583cz3ah7-685-c15-vizinhanca-vertice-isolado-2027-01-01.md).

## 30.192 — AH.7.686-C15: relação entre cortes mínimos

A CI [53100070476](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53100070476) certificou conectividade mínima 3 por vértices e por arestas, com um único corte de cada tipo em ambos os grafos. O vértice isolado pelo corte de arestas não pertence ao separador mínimo por vértices; entretanto, o separador coincide exatamente com os três vizinhos desse vértice. A igualdade decorre da inclusão certificada e da cardinalidade 3 de ambos os conjuntos.

O resultado é uma relação combinatória entre cortes dos grafos finitos, sem implicação topológica global. Ver [registro AH.7.686-C15](../diario_de_pesquisa/etapa-583cz3ah7-686-c15-relacao-cortes-vertices-arestas-2027-01-01.md).

## 30.193 — AH.7.687-C15: decomposição induzida pela vizinhança do isolado

A CI [53100415493](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53100415493) certificou que a remoção do separador (a vizinhança do vértice isolado) produz componentes de tamanhos 1+6 no grafo transportado e 1+19 no padrão. O separador induz uma aresta no primeiro e um triângulo no segundo. As incidências de cada vértice do separador com a componente maior são [6,6,6] no transportado e [10,12,16] no padrão.

Esses dados refinam a estrutura combinatória dos grafos finitos e não constituem conclusão topológica sobre C15. Ver [registro AH.7.687-C15](../diario_de_pesquisa/etapa-583cz3ah7-687-c15-decomposicao-vizinhanca-isolado-2027-01-01.md).

## 30.194 — AH.7.688-C15: perfil de graus e interface do separador

A CI [53101150870](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53101150870) verificou individualmente a identidade (d_G(v)=d_L(v)+d_S(v)+1) para os três vértices do separador mínimo. No grafo transportado, os graus totais são [7,8,8], as incidências com a componente maior [6,6,6] e o separador induz uma aresta; os perfis por vértice ((d_G,d_L,d_S)) são [(8,6,1),(8,6,1),(7,6,0)]. No grafo padrão, os graus são [13,15,19], as incidências [10,12,16] e o separador induz um triângulo; os perfis são [(13,10,2),(15,12,2),(19,16,2)].

O termo adicional 1 representa a adjacência ao vértice isolado. O resultado é uma decomposição exata dos graus nos grafos finitos, sem conclusão sobre equivalência topológica ou a classe de Whitehead. Ver [registro AH.7.688-C15](../diario_de_pesquisa/etapa-583cz3ah7-688-c15-perfil-interface-separador-2027-01-01.md).

## 30.195 — AH.7.689-C15: incidência rotulada do separador

A CI [53101959265](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53101959265) verificou as listas rotuladas de vizinhos da componente maior para cada vértice do separador. As incidências são [6,6,6] no grafo transportado (18 no total), com graus internos do separador [1,1,0], e [10,12,16] no padrão (38 no total), com graus internos [2,2,2]. Os rótulos exatos constam dos logs da CI e do verificador. Resultado combinatório; nenhuma conclusão topológica é inferida. Ver [registro AH.7.689-C15](../diario_de_pesquisa/etapa-583cz3ah7-689-c15-incidencia-rotulada-separador-2027-01-01.md).

## 30.196 — AH.7.690-C15: sobreposição par a par das vizinhanças

A CI [53102843821](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53102843821) verificou as interseções entre os conjuntos de vizinhos na componente maior. No grafo transportado, os três conjuntos têm tamanho 6 e coincidem integralmente: interseções [6,6,6], uniões [6,6,6] e união global de 6 vértices. No padrão, os tamanhos são [10,12,16], as interseções [4,10,9], as uniões [18,16,19] e a união global contém 19 vértices. A diferença é estritamente combinatória; não determina equivalência topológica. Ver [registro AH.7.690-C15](../diario_de_pesquisa/etapa-583cz3ah7-690-c15-sobreposicao-vizinhancas-separador-2027-01-01.md).

## 30.197 — AH.7.691-C15: multiplicidade de incidência

A CI [53103177338](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53103177338) certificou os perfis de multiplicidade dos vértices da componente maior em relação aos três vértices do separador. No grafo transportado, o perfil (multiplicidades 0,1,2,3) é [0,0,0,6]: todos os seis vértices são vizinhos dos três vértices do separador, e a interseção tripla tem tamanho 6. No padrão, o perfil é [0,4,11,4], com interseção tripla de tamanho 4 e união de tamanho 19. As somas ponderadas são 18 e 38 incidências, respectivamente. Resultado combinatório sem inferência topológica. Ver [registro AH.7.691-C15](../diario_de_pesquisa/etapa-583cz3ah7-691-c15-multiplicidade-incidencia-separador-2027-01-01.md).

## 30.198 — AH.7.692-C15: grafo bipartido de incidência

A CI [53103507727](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53103507727) certificou a conectividade dos grafos bipartidos de incidência. O transportado tem 9 vértices e 18 arestas, graus [6,6,6] no lado do separador e [3,3,3,3,3,3] no lado maior; é conexo e não possui pontes. O padrão tem 22 vértices e 38 arestas, graus [10,12,16] no lado do separador e multiplicidades [1,1,1,1,2,...,2,3,3,3,3] no lado maior (11 ocorrências de 2); é conexo e possui quatro pontes. Resultado combinatório, sem conclusão topológica. Ver [registro AH.7.692-C15](../diario_de_pesquisa/etapa-583cz3ah7-692-c15-grafo-bipartido-incidencia-2027-01-01.md).

## 30.199 — AH.7.693-C15: classificação das pontes de incidência

A CI [53103810808](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53103810808) classificou as quatro pontes do grafo bipartido padrão. Todas ligam um vértice do separador a um vértice de grau 1 do lado da componente maior: três incidem em S1 (grau original 12) e uma em S2 (grau original 16). A remoção das quatro pontes produz componentes de tamanhos [1,1,1,1,18]. O grafo transportado não possui pontes e permanece conexo, com 9 vértices. Resultado estritamente combinatório. Ver [registro AH.7.693-C15](../diario_de_pesquisa/etapa-583cz3ah7-693-c15-classificacao-pontes-incidencia-2027-01-01.md).


## 30.200 — AH.7.694-C15: núcleo de incidência sem pontes

A CI [53104453207](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53104453207) confirmou os núcleos obtidos após remover as quatro pontes do grafo bipartido padrão. O núcleo transportado tem 9 vértices, 18 arestas, perfil de graus [3,3,3,3,3,3,6,6,6] e nenhuma ponte. O núcleo padrão tem 18 vértices, 34 arestas, perfil [2 (11 vezes), 3 (4 vezes), 9,10,15] e nenhuma ponte. Os perfis permanecem distintos. A conclusão é restrita aos grafos finitos de incidência; não estabelece equivalência topológica nem resolve a torção de Whitehead. Ver [registro AH.7.694-C15](../diario_de_pesquisa/etapa-583cz3ah7-694-c15-nucleo-incidencia-sem-pontes-2027-01-01.md).


## 30.201 — AH.7.695-C15: pontos de articulação dos núcleos

A CI [53104832955](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53104832955) confirmou zero pontos de articulação em ambos os núcleos de incidência sem pontes. Portanto, os dois grafos são biconexos: a remoção de qualquer vértice individual não os desconecta. Isso, somado à ausência de pontes já certificada, descreve robustez combinatória sob remoção única de vértice ou aresta; não informa a conectividade por remoções múltiplas nem estabelece equivalência topológica. Ver [registro AH.7.695-C15](../diario_de_pesquisa/etapa-583cz3ah7-695-c15-pontos-articulacao-nucleos-incidencia-2027-01-01.md).


## 30.202 — AH.7.696-C15: conectividade por vértices

A CI [53105789289](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53105789289) confirmou conectividade por vértices 3 no núcleo transportado e 2 no núcleo padrão. No transportado, foi encontrado um corte mínimo de três vértices (o lado separador), cuja remoção deixa seis componentes unitárias. No padrão, foram encontrados dois cortes mínimos de tamanho 2; a testemunha S0,S2 deixa componentes de tamanhos [1,1,1,1,1,1,10]. A diferença é combinatória e não determina equivalência topológica. Ver [registro AH.7.696-C15](../diario_de_pesquisa/etapa-583cz3ah7-696-c15-conectividade-vertices-nucleos-2027-01-01.md).


## 30.203 — AH.7.697-C15: classificação dos cortes mínimos de vértices

A CI [53106120451](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53106120451) enumerou exatamente dois cortes mínimos de tamanho 2 no núcleo padrão. O corte {S0,S2} deixa sete componentes de tamanhos [1,1,1,1,1,1,10]; o corte {S1,S2} deixa seis componentes de tamanhos [1,1,1,1,1,11]. Os dois cortes compartilham S2. A decomposição é uma propriedade do grafo finito de incidência, sem conclusão topológica. Ver [registro AH.7.697-C15](../diario_de_pesquisa/etapa-583cz3ah7-697-c15-classificacao-cortes-minimos-vertices-2027-01-01.md).


## 30.204 — AH.7.698-C15: perfis de folhas dos cortes mínimos

A CI [53106444989](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53106444989) confirmou os perfis residuais dos dois cortes mínimos do núcleo padrão sem pontes. O corte {S0,S2}, com graus removidos [10,15], deixa seis componentes unitárias e uma componente de tamanho 10. O corte {S1,S2}, com graus [9,15], deixa cinco componentes unitárias e uma componente de tamanho 11. Os rótulos exatos dos vértices isolados também foram verificados. A diferença é uma classificação combinatória do grafo de incidência, sem conclusão topológica. Ver [registro AH.7.698-C15](../diario_de_pesquisa/etapa-583cz3ah7-698-c15-perfis-folhas-cortes-minimos-2027-01-01.md).


## 30.205 — AH.7.699-C15: sobreposição dos conjuntos de folhas

A CI [53107101645](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53107101645) confirmou que os conjuntos de vértices isolados pelos cortes {S0,S2} e {S1,S2} são disjuntos: suas cardinalidades são 6 e 5, a interseção é vazia e a união contém 11 vértices. Assim, apesar de os cortes partilharem S2, nenhum vértice isolado por um deles é isolado pelo outro. Resultado restrito ao grafo finito de incidência padrão sem pontes; sem conclusão topológica. Ver [registro AH.7.699-C15](../diario_de_pesquisa/etapa-583cz3ah7-699-c15-sobreposicao-conjuntos-folhas-cortes-2027-01-01.md).


## 30.206 — AH.7.700-C15: complemento da união de folhas

A CI [53107865091](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53107865091) classificou o complemento da união dos conjuntos isolados pelos dois cortes mínimos do núcleo padrão sem pontes. Dos 15 vértices do lado L, 11 pertencem à união e quatro permanecem no complemento. Esses quatro têm grau 3 e vizinhança idêntica {S0,S1,S2}. Os rótulos exatos foram reproduzidos pela CI. Trata-se de estrutura combinatória do grafo finito; sem conclusão topológica. Ver [registro AH.7.700-C15](../diario_de_pesquisa/etapa-583cz3ah7-700-c15-complemento-uniao-folhas-2027-01-01.md).


## 30.207 — AH.7.701-C15: classes de gêmeos verdadeiros

A CI [53108840111](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53108840111) identificou exatamente três classes de vértices do lado L com vizinhanças idênticas: tamanho 4 com vizinhança {S0,S1,S2}; tamanho 5 com {S1,S2}; e tamanho 6 com {S0,S2}. As classes particionam os 15 vértices do lado L. A classe de tamanho 4 é a única adjacente aos três vértices separadores. Resultado combinatório, sem conclusão topológica. Ver [registro AH.7.701-C15](../diario_de_pesquisa/etapa-583cz3ah7-701-c15-classes-gemeos-verdadeiros-2027-01-01.md).


### 30.208 — AH.7.702-C15: quociente pelas classes de gêmeos verdadeiros

A contração das três classes L com vizinhanças idênticas (tamanhos 4, 5 e 6) produz um quociente bipartido com 6 vértices e 7 arestas. As classes C0, C1 e C2 têm vizinhanças {S0,S1,S2}, {S1,S2} e {S0,S2}, respectivamente. O perfil de graus é [2,2,2,2,3,3], com graus [2,2,3] no separador e [3,2,2] nas classes. CI 53109740797 aprovada. Trata-se de resultado combinatório finito, sem conclusão topológica.



### 30.209 — AH.7.703-C15: automorfismos do quociente

A enumeração exata dos automorfismos que preservam a bipartição do quociente AH.702 encontrou grupo de ordem 2. As órbitas de vértices são {C0}, {S2}, {C1,C2} e {S0,S1}; as órbitas de arestas são {C0-S2}, {C0-S0,C0-S1}, {C1-S1,C2-S0} e {C1-S2,C2-S2}. A simetria não trivial troca S0↔S1 e C1↔C2, fixando C0 e S2. CI 53110078548 aprovada. Resultado estritamente combinatório.



### 30.210 — AH.7.704-C15: árvores geradoras do quociente

Aplicando o Teorema da Árvore de Kirchhoff ao grafo quociente AH.702, o determinante de um cofator da matriz laplaciana foi calculado por eliminação de Bareiss, com aritmética inteira exata. O resultado é **15 árvores geradoras** para o quociente de 6 vértices e 7 arestas. CI 53110837351 aprovada. É um invariante combinatório do quociente finito, não uma conclusão topológica.



### 30.211 — AH.7.705-C15: órbitas de árvores geradoras

As 15 árvores geradoras do quociente foram enumeradas e submetidas à ação do grupo de automorfismos de ordem 2 de AH.703. A simetria fixa exatamente 3 árvores e permuta as outras 12 em 6 pares. Portanto, existem 9 órbitas no total, com tamanhos 1,1,1,2,2,2,2,2,2. Burnside confirma (15+3)/2=9. CI 53111589944 aprovada. Resultado combinatório finito.



### 30.212 — AH.7.706-C15: participação das arestas em árvores geradoras

Na enumeração das 15 árvores geradoras do quociente, as 75 incidências totais distribuem-se assim: C0-S2 aparece em 9 árvores; cada uma das outras seis arestas aparece em 11. Os valores são preservados pela simetria de AH.703. CI 53111673253 aprovada. Trata-se de estatística combinatória do quociente finito.



### 30.213 — AH.7.707-C15: perfis de graus das árvores geradoras

As 15 árvores geradoras distribuem-se em três perfis de graus globais: (2,2,2,2,1,1), 8 ocorrências; (3,2,2,1,1,1), 6; e (3,3,1,1,1,1), 1. A classificação refinada pela bipartição fornece quatro perfis com multiplicidades 1,3,3,8. Todos são preservados pelo automorfismo de AH.703. CI 53112305866 aprovada. Resultado combinatório finito.



### 30.214 — AH.7.708-C15: diâmetro e centro das árvores geradoras

Nas 15 árvores geradoras do quociente, os diâmetros distribuem-se como 1 árvore de diâmetro 3, 6 de diâmetro 4 e 8 de diâmetro 5. Os centros têm cardinalidade 1 em 6 árvores e cardinalidade 2 em 9. A classificação diâmetro-centro é compatível com a ação do automorfismo de AH.703. CI 53112416491 aprovada. São propriedades métricas do grafo finito.

### 30.215 — AH.7.709-C15: distribuição das distâncias entre pares nas árvores geradoras

Nas 15 árvores geradoras do quociente, os 225 pares não ordenados de vértices produzem o histograma agregado de distâncias: 75 a distância 1, 68 a distância 2, 52 a distância 3, 22 a distância 4 e 8 a distância 5. Os histogramas por árvore dividem-se em três classes, com multiplicidades 8, 6 e 1. A distribuição é equivarante sob o automorfismo de AH.703. CI 53113081738 aprovada. São dados métricos combinatórios do quociente finito.

### 30.216 — AH.7.710-C15: perfis de distância por órbitas de pares

A involução de AH.703 divide os 15 pares não ordenados em nove órbitas (três unitárias e seis de tamanho dois). Em cada órbita, os pares têm o mesmo histograma de distância ao longo das 15 árvores geradoras. Os perfis distintos são: (2:13,4:2); (1:11,3:3,5:1); (1:9,3:6); (2:8,4:7); e (3:14,5:1), distribuídos pelas nove órbitas conforme o diário AH.7.710. As 225 observações são cobertas integralmente. CI 53113860011 aprovada. Resultado métrico-combinatório do quociente finito.

### 30.217 — AH.7.711-C15: índice de Wiener das árvores geradoras

O índice de Wiener, soma das distâncias dos 15 pares em cada árvore geradora, assume os valores 29 (uma árvore), 31 (seis) e 35 (oito). A soma dos 15 índices é 495 e a média é 33; 495 coincide com o total agregado de distâncias de AH.709. O automorfismo de AH.703 preserva o índice. CI 53114227339 aprovada. Invariante métrico-combinatório das árvores do quociente finito.

### 30.218 — AH.7.712-C15: transmissões dos vértices nas árvores geradoras

A transmissão de um vértice é a soma das distâncias aos outros cinco vértices em cada árvore. C0 e S2 têm o mesmo perfil: valores 7, 9, 11 e 15 com frequências 4, 6, 3 e 2 (média 29/3). C1, C2, S0 e S1 têm perfil 9, 11, 13 e 15 com frequências 4, 5, 3 e 3 (média 35/3). As igualdades entre vértices trocados pela involução foram verificadas. CI 53114880063 aprovada. Resultado métrico-combinatório finito.

### 30.219 — AH.7.713-C15: excentricidades, raio e centros

Nas 15 árvores geradoras, o raio é 2 em sete árvores e 3 em oito. Os perfis não ordenados de excentricidades são (2,2,3,3,3,3), uma ocorrência; (2,3,3,3,4,4), seis; e (3,3,4,4,5,5), oito. Os centros e as frequências foram enumerados, e a ação de AH.703 preserva raio e transporta centros e excentricidades equivariantemente. CI 53114969674 aprovada. São propriedades métricas do grafo finito.

### 30.220 — AH.7.714-C15: unicidade dos caminhos geodésicos

Nas 15 árvores geradoras, cada um dos 15 pares de vértices tem exatamente um caminho geodésico. Assim, as 225 observações par-árvore têm contagem 1; o perfil de cada árvore é (1:15). O resultado decorre da propriedade de unicidade do caminho simples em árvores e foi verificado computacionalmente, incluindo a equivariância sob a involução. CI 53115648792 aprovada.

### 30.221 — AH.7.715-C15: carga geodésica das arestas

Nas 75 observações aresta-árvore, a carga geodésica (produto dos tamanhos das duas componentes após remover a aresta) vale 5 em 38 casos, 8 em 28 e 9 em 9. A soma é 495, coincidente com a soma dos índices de Wiener e das 225 distâncias de AH.709. Os perfis por aresta foram verificados e respeitam a involução. CI 53116008437 aprovada.

### 30.222 — AH.7.716-C15: carga geodésica dos vértices

A carga de um vértice conta pares cujos caminhos geodésicos passam por ele. Nas 15 árvores, C0 e S2 têm perfil (0:3, 4:4, 6:4, 7:1, 8:3), soma 71 por vértice; C1, C2, S0 e S1 têm (0:8, 4:5, 6:2), soma 32 por vértice. A soma global é 270. Os perfis respeitam a involução. CI 53116076663 aprovada.

### 30.223 — AH.7.717-C15: identidade entre cargas geodésicas de arestas e vértices

Em cada árvore geradora, a soma das cargas das arestas é o índice de Wiener W; a soma das cargas dos vértices internos é W−15, pois cada um dos 15 pares contribui com d−1 vértices internos. Portanto, a diferença é exatamente 15 em todas as 15 árvores. As distribuições são W=(29:1, 31:6, 35:8) e soma de cargas de vértices=(14:1, 16:6, 20:8). Totais globais 495, 270 e diferença 225. CI 53116687271 aprovada.

### 30.224 — AH.7.718-C15: carga geodésica máxima das arestas

Em seis árvores, a carga máxima é 8 e é atingida por duas arestas; nas outras nove, a carga máxima é 9 e é atingida por uma aresta. Os multiconjuntos de cargas por árvore são (5:2,8:2,9:1), oito ocorrências; (5:3,8:2), seis; e (5:4,9:1), uma. A involução preserva esses perfis. CI 53116764382 aprovada.

### 30.225 — AH.7.719-C15: carga geodésica máxima dos vértices

A carga máxima dos vértices é 6 em oito árvores (dois vértices máximos), 7 em uma árvore (dois vértices máximos) e 8 em seis árvores (um vértice máximo). Os multiconjuntos de cargas são (0:2,4:2,6:2), oito ocorrências; (0:3,4:2,8:1), seis; e (0:4,7:2), uma. A involução preserva os perfis. CI 53116845783 aprovada.

### 30.226 — AH.7.720-C15: incidência entre maximizadores de carga geodésica

A classificação conjunta (máximo de carga de aresta, máximo de carga de vértice, número de arestas maximizadoras, número de vértices maximizadores) é (8,8,2,1) em seis árvores, (9,6,1,2) em oito e (9,7,1,2) em uma. Em todas as 15 árvores há exatamente duas incidências entre arestas e vértices maximizadores: as duas arestas máximas incidem no único vértice máximo, ou a única aresta máxima incide nos dois vértices máximos. CI 53117435588 aprovada.

### 30.227 — AH.7.721-C15: órbitas e estabilizadores das árvores com maximizadores

A involução atua nas 15 árvores geradoras com nove órbitas: três unitárias e seis de tamanho dois. Assim, três árvores têm estabilizador de ordem 2 e doze têm estabilizador trivial. As assinaturas (tamanho da órbita, carga máxima de aresta, carga máxima de vértice, número de arestas máximas, número de vértices máximos, incidências máximas) ocorrem com multiplicidades: (1,8,8,2,1,2):2; (1,9,7,1,2,2):1; (2,8,8,2,1,2):2; (2,9,6,1,2,2):4. CI 53117678410 aprovada.

### 30.228 — AH.7.722-C15: subgrafo das arestas de carga máxima

O subgrafo formado pelas arestas de carga geodésica máxima tem duas formas nas 15 árvores: uma aresta isolada (2 vértices, 1 aresta, graus (1,1)) em nove árvores; ou um caminho de comprimento 2 (3 vértices, 2 arestas, graus (1,1,2)) em seis. Ambos são conexos e acíclicos. No primeiro caso, os dois extremos são vértices maximizadores; no segundo, o vértice central é o único maximizador. A soma das incidências máximas é sempre 2. CI 53117893364 aprovada.

### 30.229 — AH.7.723-C15: simetrias internas dos subgrafos maximizadores

Em todas as nove órbitas globais, o subgrafo de arestas máximas, com vértices máximos marcados, tem grupo de automorfismos de ordem 2. Quatro órbitas duplas correspondem a K2 com cargas máximas (9,6); uma órbita unitária a K2 com (9,7); e quatro órbitas (duas unitárias e duas duplas) a P3 com (8,8). Em K2, a involução interna troca os extremos marcados; em P3, troca as folhas e fixa o centro marcado. Em termos de árvores: oito K2 (9,6), uma K2 (9,7) e seis P3 (8,8). CI 53118134417 aprovada.

### 30.230 — AH.7.724-C15: composição da simetria local com a involução global

A involução global fixa 3 árvores e forma 6 pares com as outras 12. O suporte do subgrafo maximizador é preservado em 5 árvores; a simetria local coincide com a global no suporte em 2. A ordem da composição das permutações (extensão local por identidade fora do suporte, seguida da involução global) é 2 em 5 árvores, 4 em 2 e 6 em 8. A classificação conjunta distingue 2 árvores fixas com simetrias coincidentes, 1 fixa com simetrias distintas, 2 pareadas com suporte preservado e 10 pareadas com suporte movido. CI 53118370626 aprovada.

### 30.231 — AH.7.725-C15: invariantes e órbitas das componentes dos grafos de adjacência

Sob a convenção corrigida das faces do cubo unitário, a componente não trivial do grafo transportado tem 10 vértices e 30 arestas, posto do ciclo 21, nenhum ponto de articulação e nenhuma ponte; seu único bloco biconexo contém os 10 vértices e as 30 arestas. A componente não trivial do grafo padrão tem 23 vértices e 156 arestas, posto do ciclo 134, nenhum ponto de articulação e nenhuma ponte; seu único bloco biconexo contém os 23 vértices e as 156 arestas. Os histogramas de graus são, respectivamente, {3:1, 4:1, 5:3, 7:2, 8:3} e {3:1, 6:1, 9:1, 10:1, 11:1, 13:4, 14:4, 15:3, 16:4, 17:1, 19:1, 20:1}. As 38 e 8 componentes isoladas dos grafos completos não entram nessa comparação.

Sob as 384 isometrias assinadas do cubo (24 permutações de coordenadas e 16 escolhas de sinais), cada componente produz 384 imagens distintas e tem estabilizador trivial. A verificação exaustiva confirma (384\cdot1=384) em ambos os casos e preservação dos invariantes em todas as transformações. CI 53119847704 aprovada. Trata-se de um resultado combinatório finito; não decide equivalência topológica nem a classe de Whitehead de C15. Diário: `diario_de_pesquisa/etapa-583cz3ah7-725-c15-orbitas-componentes-grafo-384-isometrias-2027-01-01.md`.

### 30.232 — AH.7.726-C15: conjugação afim explícita entre os modelos M2 e M3

Para os geradores afins \(g_i(x)=H_i x+a_i/2\), com \(a_2=a_3=(0,1,0,0)^T\), a matriz inteira
\[
P=\begin{pmatrix}1&0&0&1\\-3&1&-2&0\\-3&0&-1&-2\\0&0&0&1\end{pmatrix}
\]
tem determinante \(-1\), inversa inteira e satisfaz \(PH_2=H_3P\) e \(Pa_2=a_3\). Portanto \(P g_2=g_3P\) e P transporta bijetivamente a rede \(\mathbb Z^4\). A aplicação \(t_z\mapsto t_{Pz}\), \(g_2\mapsto g_3\) preserva as relações cristalográficas e, com a inversa induzida por \(P^{-1}\), fornece isomorfismo explícito \(\Gamma_2\cong\Gamma_3\). Assim, os quocientes afins \(\mathbb R^4/\Gamma_2\) e \(\mathbb R^4/\Gamma_3\) são homeomorfos por transformação afim.

A CI dedicada foi aprovada nas execuções 53120392596 e 53120415614 (jobs `verify` concluídos com sucesso). Etapa homologada por CI. O resultado diz respeito somente aos modelos M2 e M3 codificados; não identifica a colagem original C15 com esses modelos e não calcula \(Wh(C_{15})\). Diário: `diario_de_pesquisa/etapa-583cz3ah7-726-c15-conjugacao-afim-bieberbach-m2-m3-2027-01-01.md`.


### 30.233 — AH.7.727-C15: obstrução à conjugação integral com origem fixa entre M1 e M2

Para os modelos afins codificados por \(H_1,a_1\) e \(H_2,a_2\), o sistema linear \(PH_1=H_2P\), \(Pa_1=a_2\), resolvido sobre \(\mathbb Q\), tem a família completa
\[
P=\begin{pmatrix}
-2v&2r-2w&0&0\\
1-s&-t+3u&1&u\\
3v&3w&0&r\\
s&t&0&0
\end{pmatrix}.
\]
A integridade exige os parâmetros indicados como \(u,v,w,r,s,t\) inteiros, e o determinante é
\[
\det(P)=-2r(rs-sw+tv),
\]
sempre par. Portanto não existe \(P\in GL(4,\mathbb Z)\) satisfazendo essas equações: M1 e M2 não são conjugados por uma transformação linear integral que preserve a origem e os levantamentos escolhidos.

O escopo é restrito: não exclui conjugação afim com translação não nula no toro, conjugação M1–M3, nem isomorfismo abstrato dos grupos. A CI dedicada 53120896972 foi concluída com sucesso (job `verify` aprovado). Etapa homologada por CI. Diário: `diario_de_pesquisa/etapa-583cz3ah7-727-c15-obstrucao-conjugacao-integral-m1-m2-origem-fixa-2027-01-01.md`.


### 30.234 — AH.7.728-C15: obstrução à conjugação afim completa M1–M2

A conjugação afim \(F(x)=Px+\beta\) no toro exige \(P\in GL(4,\mathbb Z)\) e, independentemente de \(\beta\), a condição linear \(PH_1=H_2P\). A família inteira completa dos intertwiners é
\[
P=\begin{pmatrix}
2u&2t-2w&0&0\\
b-s&-q+3c&b&c\\
A&3w&A+3u&t\\
s&q&0&0
\end{pmatrix},
\quad A,b,c,u,w,t,s,q\in\mathbb Z.
\]
Seu determinante é
\[
\det P=2(-Ac+bt-3cu)(qu-st+sw),
\]
sempre par. Assim, nenhum intertwiner é unimodular e não há conjugação afim entre as ações de toro M1 e M2, mesmo permitindo translação \(\beta\). Isso não classifica isomorfismos abstratos dos grupos nem identifica C15 com esses modelos. A CI dedicada 53121520432 foi concluída com sucesso (job `verify` aprovado); etapa homologada por CI. Diário: `diario_de_pesquisa/etapa-583cz3ah7-728-c15-obstrucao-conjugacao-afim-completa-m1-m2-2027-01-01.md`.

### 30.235 — AH.7.729-C15: obstrução à conjugação afim completa M1–M3

Para \(F(x)=Px+\beta\) conjugando as ações de toro dos modelos M1 e M3, a parte linear deve satisfazer \(PH_1=H_3P\), com \(P\in GL(4,\mathbb Z)\). A solução inteira completa do sistema pode ser parametrizada por \(a,b,c,d,r,s,g,h\in\mathbb Z\), definindo \(e=2c-2a-3r\) e \(f=6d-2b-3s\):
\[
P=\begin{pmatrix}
r&s&0&0\\
g-e&3h-f&g&h\\
a&b&c&d\\
e&f&0&0
\end{pmatrix}.
\]
A fatoração exata é
\[
\det P=2(ch-dg)(-as+br+cs-3dr).
\]
Todo intertwiner inteiro tem, portanto, determinante par; não existe parte linear em \(GL(4,\mathbb Z)\), independentemente da translação \(\beta\). Conclui-se que não há conjugação afim entre as ações de toro M1 e M3.

O resultado é restrito aos modelos M1/M3 codificados: não identifica a colagem original C15 com esses modelos, não classifica isomorfismos abstratos e não determina \(Wh(C_{15})\). A CI dedicada 53122250879 foi concluída com sucesso (job `verify` aprovado); etapa homologada por CI. Verificador: `verificadores/ah7729_c15_full_affine_intertwiner_obstruction_m1_m3.py`. Diário: `diario_de_pesquisa/etapa-583cz3ah7-729-c15-obstrucao-conjugacao-afim-completa-m1-m3-2027-01-01.md`.

### 30.236 — AH.7.730-C15: não isomorfismo abstrato dos grupos M1 e M3

Considere \(\Gamma_i=\langle T_z,g_i\rangle\), com \(z\in\mathbb Z^4\), \(g_i(x)=H_ix+a_i/2\), relações \(g_iT_zg_i^{-1}=T_{H_i z}\) e \(g_i^2=T_{a_i}\). Os dados satisfazem \(H_i^2=I\), \(H_i a_i=a_i\), e o quociente pelo reticulado de translações é \(C_2\). Pelo teorema estrutural de Bieberbach, o reticulado de translações é característico. Um isomorfismo abstrato \(\Gamma_1\to\Gamma_3\) teria, portanto, de induzir \(P\in GL(4,\mathbb Z)\) no reticulado e preservar a ação de holonomia. Como o gerador não trivial de \(C_2\) deve ir para a classe não trivial, a conjugação induzida exige \(PH_1=H_3P\) (o inverso de \(H_3\) é o próprio \(H_3\)).

AH.729 demonstrou que todo intertwiner inteiro dessa equação tem determinante par. Logo, não há tal \(P\) unimodular e os grupos cristalográficos codificados \(\Gamma_1\) e \(\Gamma_3\) **não são isomorfos abstratamente**. A conclusão depende da identificação desses grupos como grupos de Bieberbach com o reticulado de translações característico; a enumeração computacional do verificador é apenas uma checagem auxiliar, enquanto a obstrução universal vem da fatoração exata de AH.729 e do teorema estrutural.

Escopo: somente os modelos M1/M3; não identifica a colagem C15 com esses quocientes e não calcula \(Wh(C_{15})\). Verificador: `verificadores/ah7730_c15_abstract_nonisomorphism_m1_m3.py`. Diário: `diario_de_pesquisa/etapa-583cz3ah7-730-c15-nao-isomorfismo-abstrato-m1-m3-2027-01-01.md`.


### 30.237 — AH.7.731-C15: centro, derivado, abelianização e subgrupos característicos de M1–M3

Para cada grupo \(\Gamma_i=\langle\mathbb Z^4,g_i\rangle\), valem
\[
Z(\Gamma_i)=\ker(H_i-I)\cap\mathbb Z^4,\qquad
[\Gamma_i,\Gamma_i]=(H_i-I)\mathbb Z^4.
\]
Os centros são \(Z(\Gamma_1)=\langle e_3,e_4\rangle\cong\mathbb Z^2\) e
\(Z(\Gamma_2)=Z(\Gamma_3)=\langle e_2,e_3\rangle\cong\mathbb Z^2\).
Os subgrupos derivados são, respectivamente,
\[
[\Gamma_1,\Gamma_1]=\langle-2e_1+2e_3,-2e_2+6e_4\rangle,
\]
\[
[\Gamma_2,\Gamma_2]=\langle-2e_1+3e_3,2e_2-2e_4\rangle,
\quad
[\Gamma_3,\Gamma_3]=\langle-2e_1+3e_3,2e_2+e_3-2e_4\rangle.
\]
Todos têm posto 2. A forma normal de Smith das relações de abelianização fornece
\[
\Gamma_1^{ab}\cong\mathbb Z^2\oplus C_2\oplus C_2,\qquad
\Gamma_2^{ab}\cong\Gamma_3^{ab}\cong\mathbb Z^2\oplus C_2.
\]
Logo M1 não é isomorfo abstratamente a M2 nem a M3. A coincidência dos invariantes de M2 e M3 é compatível com a conjugação explícita de AH.726, mas não seria, isoladamente, prova de isomorfismo. O reticulado de translações, o centro e o subgrupo derivado são característicos; centro e derivado têm interseção trivial e sua soma tem índice 4 no reticulado em cada modelo.

CI dedicada 53122700068 concluída com sucesso (job `verify` aprovado); AH.731 homologada por CI. Os resultados são apenas dos grupos-modelo M1–M3: não identificam a colagem original C15 e não resolvem \(Wh(C_{15})\). Verificador: `verificadores/ah7731_c15_algebraic_invariants_m1_m2_m3.py`. Diário: `diario_de_pesquisa/etapa-583cz3ah7-731-c15-invariantes-algebricos-m1-m2-m3-2027-01-01.md`.

### 30.238 — AH.7.732-C15: inclusões de \(D=[\Gamma,\Gamma]\) e \(Z=Z(\Gamma)\) no reticulado

Seja \(\Lambda=\mathbb Z^4\). A forma normal de Smith da inclusão
\(D_i=(H_i-I)\Lambda\hookrightarrow\Lambda\) tem fatores:
\[
M1:(2,2),\qquad M2:(1,2),\qquad M3:(1,2).
\]
Consequentemente,
\[
\Lambda/D_1\cong\mathbb Z^2\oplus C_2\oplus C_2,
\quad
\Lambda/D_2\cong\Lambda/D_3\cong\mathbb Z^2\oplus C_2.
\]
Os centros \(Z_i\) são primitivos em \(\Lambda\), portanto
\(\Lambda/Z_i\cong\mathbb Z^2\). Em cada modelo, a matriz de colunas
\([D_i\mid Z_i]\) tem posto 4 e fatores de Smith \((1,1,2,2)\).
Assim,
\[
D_i\cap Z_i=0,\qquad
\Lambda/(D_i+Z_i)\cong C_2\oplus C_2,qquad
[\Lambda:D_i+Z_i]=4.
\]
O tipo de torsão de \(\Lambda/D_i\) separa M1 de M2/M3; M2 e M3
apresentam o mesmo perfil, coerente com AH.726. Isso não constitui, por
si só, uma classificação de pares de reticulados.

A CI dedicada 53123270413 foi concluída com sucesso (job `verify` aprovado); AH.732 homologada por CI.
Escopo: somente os modelos de Bieberbach M1–M3; não identifica a colagem
original C15 e não determina \(Wh(C_{15})\). Verificador:
`verificadores/ah7732_c15_lattice_inclusion_invariants.py`. Diário:
`diario_de_pesquisa/etapa-583cz3ah7-732-c15-inclusoes-reticulado-centro-derivado-2027-01-01.md`.



### 30.239 — AH.7.733-C15: série central inferior dos modelos M1–M3

Para \(D_i=[\Gamma_i,\Gamma_i,]=(H_i-I)\Lambda\), a identidade
\[
H_i(H_i-I)=-(H_i-I)
\]
mostra que a holonomia age por inversão sobre \(D_i\). Como
\(D_i\cong\mathbb Z^2\), segue que
\[
\gamma_2(\Gamma_i)=D_i,\qquad
\gamma_3(\Gamma_i)=2D_i,\qquad
\gamma_n(\Gamma_i)=2^{n-2}D_i\quad(n\ge2).
\]
Assim, \(\gamma_n/\gamma_{n+1}\cong C_2\oplus C_2\) para todo
\(n\ge2\), a série central inferior não termina e os grupos não são
nilpotentes. Sua interseção é trivial, pois \(D_i\) é livre de posto 2;
portanto os grupos são residualmente nilpotentes. A série derivada termina
em \(\Gamma_i''=1\), logo são metabelianos. O perfil da série central
inferior é igual nos três modelos e não os distingue.

CI run `53123440552` concluído com sucesso (job `verify`, etapa de verificação da série central inferior). Escopo: apenas os grupos-modelo M1–M3; não
identifica a colagem original C15 e não resolve \(Wh(C_{15})\).
Verificador: `verificadores/ah7733_c15_lower_central_series.py`. Diário:
`diario_de_pesquisa/etapa-583cz3ah7-733-c15-serie-central-inferior-m1-m2-m3-2027-01-01.md`.



### 30.240 — AH.7.734-C15: quocientes nilpotentes \(Q_k=\Gamma/2^kD\)

Para \(D=[\Gamma,\Gamma]\cong\mathbb Z^2\) e \(k\ge1\), AH.733
implica
\[
\gamma_n(Q_k)=2^{n-2}D/2^kD\ (2\le n\le k+1),\qquad
\gamma_{k+2}(Q_k)=1.
\]
Logo \(Q_k\) tem classe nilpotente exatamente \(k+1\), com cada
fator sucessivo não trivial da série central inferior isomorfo a
\(C_2\oplus C_2\). Além disso,
\[
D/2^kD\cong C_{2^k}\oplus C_{2^k},\qquad |D/2^kD|=2^{2k}.
\]
A inclusão \(2^kD\hookrightarrow\Lambda\) tem fatores de Smith
\[
M1:(2^{k+1},2^{k+1}),\qquad
M2,M3:(2^k,2^{k+1}).
\]
A parte de torsão de \(\Lambda/2^kD\) distingue M1 de M2/M3 para
todo \(k\ge1\); seu posto livre é 2. A abelianização de \(Q_k\)
é \(\Gamma/D\), inalterada por \(k\), pois \(2^kD\subset D\).

CI run `53132800493` concluído com sucesso (job `verify`, etapa `Verify quotient lattice layers`). O verificador testa os fatores de Smith para
\(1\le k\le8\); a fórmula geral segue da escala da inclusão por
\(2^k\). Escopo: apenas M1–M3; não identifica a colagem C15 nem resolve
\(Wh(C_{15})\). Verificador: `verificadores/ah7734_c15_nilpotent_quotient_layers.py`.
Diário: `diario_de_pesquisa/etapa-583cz3ah7-734-c15-quocientes-nilpotentes-camadas-2027-01-01.md`.



### 30.241 — AH.7.735-C15: centros dos quocientes nilpotentes

Para \(Q_k=\Gamma/(2^kD)\), um representante de translação \(t_v\)
é central se, e somente se, \((H-I)v\in2^kD\). A pré-imagem
\(L_k=\{v\in\Lambda:(H-I)v\in2^kD\}\) é gerada pelo reticulado
central e pelas coordenadas ativas divisíveis por \(2^k\). A inclusão
\(2^kD\hookrightarrow L_k\), na base adaptada, tem fatores de Smith
\((2,2)\) em M1, M2 e M3. Logo,
\[
Z(Q_k)=L_k/(2^kD)\cong\mathbb Z^2\oplus C_2\oplus C_2
\quad(k\ge1).
\]
Nenhuma classe com componente de holonomia é central, pois isso exigiria
\(D\subseteq2^kD\), o que é falso. O centro dos quocientes, portanto,
tem o mesmo tipo abstrato nos três modelos.

CI run `53123638652` concluído com sucesso (job `verify`, etapa de verificação dos centros dos quocientes nilpotentes). O verificador testa \(1\le k\le8\); a
fórmula geral segue da inclusão em base adaptada. Escopo: somente M1–M3;
não identifica a colagem original C15 nem resolve \(Wh(C_{15})\).
Verificador: `verificadores/ah7735_c15_nilpotent_quotient_centers.py`.
Diário: `diario_de_pesquisa/etapa-583cz3ah7-735-c15-centros-quocientes-nilpotentes-2027-01-01.md`.



### 30.242 — AH.7.736-C15: centralizadores em \(Q_k\)

Seja \(Q_k=\Gamma/(2^kD)\), \(A_k=\Lambda/(2^kD)\) e
\(L_k=\{w\in\Lambda:(H-I)w\in2^kD\}\). Para translações,
\[
C_{Q_k}(t_v)=
\begin{cases}
Q_k,&v\in L_k,\\
A_k,&v\notin L_k.
\end{cases}
\]
Para qualquer elemento na classe de holonomia, \(x=t_vg\), a lei
de multiplicação fornece
\[
\boxed{C_{Q_k}(x)=L_k\sqcup(v+L_k)g
=\langle L_k,x\rangle.}
\]
Esse centralizador é abeliano, pois cada elemento de \(L_k\) comuta
com \(x\), e as translações comutam entre si. Assim, a análise
identifica explicitamente os centralizadores de todos os elementos
dos dois tipos de classe. Não fornece ainda uma classificação completa
dos subgrupos abelianos maximais.

CI run `53123843965` concluído com sucesso (job `verify`, etapa `Verify centralizers`). Escopo: apenas M1–M3; não identifica a colagem
original C15 nem resolve \(Wh(C_{15})\). Verificador:
`verificadores/ah7736_c15_nilpotent_quotient_centralizers.py`.
Diário: `diario_de_pesquisa/etapa-583cz3ah7-736-c15-centralizadores-quocientes-nilpotentes-2027-01-01.md`.



### 30.243 — AH.7.737-C15: classes de conjugação em \(Q_k\)

Para \(Q_k=\Gamma/(2^kD)\), \(D=(H-I)\Lambda\), a classe de
uma translação é \(\{t_v,t_{Hv}\}\), com tamanho 1 quando
\((H-I)v\in2^kD\), e 2 caso contrário. Para \(x=t_vg\),
\[
\operatorname{Cl}(x)=\{t_{v+d}g:d\in D/2^kD\},
\qquad |\operatorname{Cl}(x)|=2^{2k},
\]
pois a conjugação por translações percorre exatamente \(D\), e
\(D\) tem posto 2. A conjugação por \(g\) não amplia essa órbita,
já que \((H-I)v\in D\). Resultado para os três modelos codificados;
não constitui identificação topológica da colagem C15 nem resolve
\(Wh(C_{15})\).

Verificador: `verificadores/ah7737_c15_nilpotent_quotient_conjugacy_classes.py`.
Diário: `diario_de_pesquisa/etapa-583cz3ah7-737-c15-classes-conjugacao-quocientes-nilpotentes-2027-01-01.md`.



### 30.244 — AH.7.738-C15: subgrupos abelianos maximais (versão corrigida)

Com \(N=2^kD\), \(A_k=\Lambda/N\) e
\(L_k=\{w:(H-I)w\in N\}\), temos
\([\Lambda:L_k]=2^{2k}\). Os subgrupos abelianos maximais são
exatamente \(A_k\) e
\[
B_v=(L_k/N)\sqcup((v+L_k)g/N),\qquad v\in\Lambda/L_k.
\]
Cada \(B_v\) é o centralizador de \(t_vg\), logo é abeliano e
auto-centralizador. O próprio \(A_k\) também é auto-centralizador.
Todo subgrupo abeliano com elemento de holonomia está contido em
algum \(B_v\). Portanto o número exato é
\[
\boxed{1+2^{2k}}.
\]
**Normalidade corrigida:** \((H-I)D=-2D\), de modo que
\(D\subseteq L_k\) somente para \(k=1\). Assim \(A_k\) é normal
para todo k, enquanto \(B_v\) é normal somente para k=1; para
k≥2 os \(B_v\) não são normais. A maximalidade e a contagem não
dependem da normalidade. Resultado para M1–M3, sem identificação da
colagem original C15 nem conclusão sobre \(Wh(C_{15})\).

Verificador: `verificadores/ah7738_c15_maximal_abelian_subgroups.py`.
Diário: `diario_de_pesquisa/etapa-583cz3ah7-738-c15-subgrupos-abelianos-maximais-2027-01-01.md`.


### 30.245 — AH.7.739-C15: interseções e quociente central (versão corrigida)

Seja \(Z=Z(Q_k)=L_k/(2^kD)\). A ação induzida de holonomia
em \(\Lambda/L_k\cong C_{2^k}^2\) é inversão. Portanto
\[
Q_k/Z\cong (C_{2^k}\times C_{2^k})\rtimes_{-I} C_2
=\operatorname{Dih}(C_{2^k}^2).
\]
Esse quociente é abeliano somente para k=1. As imagens dos
subgrupos maximais são
\[
A_k/Z\cong C_{2^k}^2,\qquad B_v/Z\cong C_2.
\]
Os subgrupos \(B_v/Z\) são distintos e correspondem às classes
do coset de holonomia. Consequentemente,
\[
A_k\cap B_v=Z,\qquad B_v\cap B_w=Z
\quad(v+L_k\ne w+L_k).
\]
Os \(B_v\) são normais somente para k=1. Resultado para M1–M3;
não identifica a colagem original C15 nem resolve \(Wh(C_{15})\).

Verificador: `verificadores/ah7739_c15_maximal_abelian_intersections.py`.
Diário: `diario_de_pesquisa/etapa-583cz3ah7-739-c15-intersecoes-quociente-centro-2027-01-01.md`.


**Errata AH.738–739 (2027-01-01):** a inclusão \(D\subseteq L_k\) vale somente para \(k=1\), pois \((H-I)D=-2D\). Para todo k, a ação induzida de holonomia em \(\Lambda/L_k\cong C_{2^k}^2\) é inversão. Assim, \(Q_k/Z(Q_k)\cong\operatorname{Dih}(C_{2^k}^2)\), que é abeliano apenas em k=1. Os subgrupos \(B_v\) são normais apenas em k=1; para k≥2 não são normais. As fórmulas de maximalidade, contagem \(1+2^{2k}\) e interseções iguais a Z permanecem válidas. Verificadores e diários corrigidos; nova CI pendente.



### 30.246 — AH.7.740-C15: órbitas de conjugação dos maximais

Sob \(\Lambda/L_k\cong D/2^kD\), a conjugação sobre os parâmetros
\(v+L_k\) desloca por \(2D/2^kD\), pois
\((H-I)D=-2D\). Esse subgrupo tem ordem \(2^{2k-2}\) e índice 4.
Logo os \(2^{2k}\) subgrupos \(B_v\) dividem-se em exatamente
quatro órbitas de conjugação, cada uma de tamanho \(2^{2k-2}\).
Para k=1, cada órbita é singleton; para k≥2, cada órbita tem mais
de um membro. \(A_k\) é normal e forma uma órbita separada singleton.
Resultado para M1–M3; não identifica a colagem original C15 nem resolve
\(Wh(C_{15})\).

Verificador: `verificadores/ah7740_c15_maximal_abelian_conjugacy_orbits.py`.
Diário: `diario_de_pesquisa/etapa-583cz3ah7-740-c15-orbitas-conjugacao-maximais-abelianos-2027-01-01.md`.



### 30.247 — AH.7.741-C15: normalizadores e estabilizadores

Para \(B_v=C_{Q_k}(t_vg)\), defina
\[
W_k=\{w\in\Lambda:(H-I)w\in L_k\}.
\]
Como \((H-I)^2=-2(H-I)\), equivale a
\((H-I)w\in2^{k-1}D\). Segue
\[
[\Lambda:W_k]=2^{2k-2},\qquad [W_k:L_k]=4,
\]
e
\[
N_{Q_k}(B_v)=
(W_k/N)\sqcup((v+W_k)g/N).
\]
O quociente \(N_{Q_k}(B_v)/B_v\) identifica-se com
\(W_k/L_k\cong C_2\times C_2\). O índice do normalizador em
\(Q_k\) é \(2^{2k-2}\), exatamente o tamanho da órbita da AH.740.
Para k=1, \(W_1=\Lambda\) e \(B_v\) é normal; para k≥2,
\(W_k\) é próprio e \(B_v\) não é normal. Resultado nos modelos
M1–M3; não identifica a colagem original C15 nem resolve \(Wh(C_{15})\).

Verificador: `verificadores/ah7741_c15_maximal_abelian_normalizers.py`.
Diário: `diario_de_pesquisa/etapa-583cz3ah7-741-c15-normalizadores-maximais-abelianos-2027-01-01.md`.



### 30.248 — AH.7.742-C15: ação do normalizador e comutadores

Para \(N_v=N_{Q_k}(B_v)\) e \(W_k=K^{-1}(L_k)\), com
\(K=H-I\), as identidades \(K^2=-2K\) dão
\[
K(W_k)=2^{k-1}D,\qquad K(L_k)=2^kD.
\]
Logo \(W_k/L_k\cong C_2^2\), e a ação de conjugação do normalizador
sobre \(B_v\) tem imagem exatamente \(2^{k-1}D/2^kD\).
Em particular,
\[
[N_v,N_v]\cong C_2^2,quad
Z(N_v)=Z(Q_k)=L_k/N,quad
N_v/Z(N_v)\cong C_2^3.
\]
Assim \(N_v\) é não abeliano e nilpotente de classe 2 para todo
k≥1, enquanto \(N_v/B_v\cong C_2^2\). A etapa refina a AH.741:
o quociente de ordem quatro representa precisamente o derivado central
do normalizador. Resultado para M1–M3; sem identificação da colagem
original C15 nem conclusão sobre \(Wh(C_{15})\).

Verificador: `verificadores/ah7742_c15_normalizer_action_commutators.py`.
Diário: `diario_de_pesquisa/etapa-583cz3ah7-742-c15-acao-normalizador-comutadores-2027-01-01.md`.



### 30.249 — AH.7.743-C15: automorfismos internos do normalizador

Para \(N_v=N_{Q_k}(B_v)\), as etapas anteriores fornecem
\(Z(N_v)=Z(Q_k)\) e \(N_v/Z(N_v)\cong C_2^3\). Como
\(\operatorname{Inn}(N_v)\cong N_v/Z(N_v)\), segue que
\[
\boxed{\operatorname{Inn}(N_v)\cong C_2^3.}
\]
O grupo de automorfismos internos tem ordem oito, é abeliano e tem
expoente dois. Isso determina apenas \(\operatorname{Inn}(N_v)\);
não determina \(\operatorname{Aut}(N_v)\) nem
\(\operatorname{Out}(N_v)\). Escopo: modelos M1–M3, sem identificação
da colagem original C15 e sem conclusão sobre \(Wh(C_{15})\).

Verificador: `verificadores/ah7743_c15_inner_automorphism_quotient.py`.
Diário: `diario_de_pesquisa/etapa-583cz3ah7-743-c15-automorfismos-internos-normalizador-2027-01-01.md`.



### 30.250 — AH.7.744-C15: centro característico e automorfismos induzidos

Como \(Z(N_v)\cong\mathbb Z^2\oplus C_2^2\), seu subgrupo de
torção \(T\cong C_2^2\) é característico. Também é característico
o quociente livre \(Z(N_v)/T\cong\mathbb Z^2\). Em uma decomposição
escolhida, os automorfismos do centro têm forma
\[
(z,t)\mapsto(Uz,Fz+Vt),
\]
com \(U\in GL(2,\mathbb Z)\), \(V\in GL(2,\mathbb F_2)\) e
\(F\in M_2(\mathbb F_2)\). Assim \(|GL(2,\mathbb F_2)|=6\)
e existem 16 escolhas para F. São restrições/descrição de
\(Aut(Z(N_v))\); não se afirma que todos esses automorfismos
se estendam ao normalizador. \(Aut(N_v)\) e \(Out(N_v)\)
permanecem por determinar.

Verificador: `verificadores/ah7744_c15_characteristic_center_automorphisms.py`.
Diário: `diario_de_pesquisa/etapa-583cz3ah7-744-c15-centro-caracteristico-automorfismos-2027-01-01.md`.


### 30.250-A — AH.7.745-C15: auditoria de consistência dos subgrupos abelianos maximais

A AH.745 revisa as seções 30.244–30.245 e substitui as afirmações incorretas sobre a inclusão do subgrupo derivado no estabilizador. Para \(D=(H-I)\mathbb Z^4\), \(N=2^kD\) e \(L_k=\{v:(H-I)v\in N\}\), vale \(D\subseteq L_k\) somente para \(k=1\). Assim, os subgrupos \(B_v\) são normais somente em \(k=1\), e não em geral.

O quociente pelo centro é
\[
Q_k/Z(Q_k)\cong (C_{2^k}\times C_{2^k})\rtimes_{-I}C_2,
\]
abeliano apenas em \(k=1\). Permanecem válidos a contagem \(1+2^{2k}\) dos subgrupos abelianos maximais, suas interseções iguais ao centro e as quatro órbitas de conjugação dos \(B_v\), cada uma de tamanho \(2^{2k-2}\).

A auditoria regressiva e as correções estão documentadas na AH.745; CI dedicada 53124640496 foi aprovada. Esta seção registra a etapa que faltava na sequência editorial entre AH.744 e AH.746. Não altera a ressalva de que os modelos auxiliares não foram identificados com a colagem original C15.

Diário: diario_de_pesquisa/etapa-583cz3ah7-745-c15-auditoria-consistencia-maximais-abelianos-2027-01-01.md.

### 30.251 — AH.7.746-C15: forma de comutadores do normalizador

Para \(V=N_v/Z(N_v)\cong\mathbb F_2^3\) e
\(T=[N_v,N_v]\cong\mathbb F_2^2\), o comutador define uma forma
bilinear alternada \(\beta:V\times V\to T\). Em bases adequadas,
\[
\beta(e_1,e_3)=c_1,\quad \beta(e_2,e_3)=c_2,\quad
\beta(e_1,e_2)=0.
\]
A forma é sobrejetiva e tem radical zero. Logo detecta o centro
exatamente no quociente: nenhum vetor não nulo comuta com todos os
vetores de V. A forma, contudo, não determina os quadrados dos
levantamentos dos geradores; esses dados de extensão são necessários
para decidir quais isometrias de \(\beta\) se levantam a
automorfismos do normalizador. Portanto \(Aut(N_v)\) e \(Out(N_v)\)
permanecem em aberto.

Verificador: `verificadores/ah7746_c15_normalizer_commutator_pairing.py`.
Diário: `diario_de_pesquisa/etapa-583cz3ah7-746-c15-forma-comutadores-normalizador-2027-01-01.md`.


### 30.252 — AH.7.747-C15: auditoria dos quadrados dos levantamentos

**Ressalva estrutural:** a ordem oito e a comutatividade de
\(N_v/Z(N_v)\), por si sós, não implicam que esse quociente seja
\(C_2^3\). As possibilidades abelianas de ordem oito são
\(C_8\), \(C_4\times C_2\) e \(C_2^3\). A classificação exige
calcular os quadrados dos levantamentos em
\(Z(N_v)/2Z(N_v)\), com representantes integrais explícitos.
Consequentemente, as identificações anteriores
\(N_v/Z(N_v)\cong C_2^3\), \(\operatorname{Inn}(N_v)\cong C_2^3\)
e a tabela explícita de \(\beta\) ficam provisórias até essa
verificação. Permanece válida a identidade geral
\(\operatorname{Inn}(N_v)\cong N_v/Z(N_v)\).
A forma de comutadores precisa ser recalculada após determinar os
quadrados. Não há alteração nos resultados independentes sobre
maximais abelianos, órbitas e índices já corrigidos.

Verificador de auditoria: `verificadores/ah7747_c15_lift_square_audit.py`.
Diário: `diario_de_pesquisa/etapa-583cz3ah7-747-c15-auditoria-quadrados-levantamentos-2027-01-01.md`.

### 30.253 — AH.7.748-C15: expoente dois do quociente normalizador-centro

A lacuna metodológica da AH.747 é fechada sem supor que ordem oito
e abelianidade bastam. Para \(Z=L_k/N\), temos
\(N_v/Z=(W_k/L_k)\sqcup xZ\), com \(B_v/Z=\{Z,xZ\}\).
Como \(K(W_k)=2^{k-1}D\) e \(K(L_k)=2^kD\),
\(2W_k\subseteq L_k\); logo \(W_k/L_k\cong C_2^2\).
Também \((xZ)^2=Z\), pois \(xZ\) é o único coset não trivial
de \(B_v/Z\), que tem ordem dois. Como \(N_v/Z\) é abeliano,
é gerado por três involuções e tem ordem oito. Portanto
\[
N_v/Z(N_v)\cong C_2^3.
\]
A identificação anterior de \(\operatorname{Inn}(N_v)\) com
\(C_2^3\) fica assim justificada. Escopo: modelos M1–M3;
não identifica a colagem original C15 nem resolve \(Wh(C_{15})\).

Verificador: `verificadores/ah7748_c15_normalizer_quotient_exponent_two.py`.
Diário: `diario_de_pesquisa/etapa-583cz3ah7-748-c15-expoente-quociente-normalizador-2027-01-01.md`.

### 30.254 — AH.7.749-C15: grupo de isometrias da forma de comutadores

Para \(V=\mathbb F_2^3\), \(T=\mathbb F_2^2\) e
\(\beta(u,v)=(u_1v_3+u_3v_1,u_2v_3+u_3v_2)\), o núcleo da
aplicação \(\Lambda^2V\to T\) é
\(\langle e_1\wedge e_2\rangle\). Toda isometria preserva,
portanto, \(U=\langle e_1,e_2\rangle\), e tem forma
\[
A=\begin{pmatrix}P&q\\0&1\end{pmatrix},
\quad P\in GL(2,\mathbb F_2),\ q\in\mathbb F_2^2,
\qquad B=P.
\]
Reciprocamente, todas essas matrizes preservam \(\beta\).
Logo \(\mathrm{Isom}(\beta)\cong
\mathbb F_2^2\rtimes GL(2,\mathbb F_2)
=AGL(2,2)\cong S_4\), de ordem 24.

A enumeração exata dos 168 elementos de \(GL(3,2)\) e dos seis
elementos de \(GL(2,2)\) confirma os 24 pares de isometrias.
Isto classifica apenas a forma de comutadores: não prova que todas
as isometrias levantem a automorfismos de \(N_v\). Os dados
centrais de levantamento continuam necessários.

Verificador: `verificadores/ah7749_c15_pairing_isometry_group.py`.
Diário: `diario_de_pesquisa/etapa-583cz3ah7-749-c15-isometrias-forma-comutadores-2027-01-01.md`.

### 30.255 — AH.7.750-C15: realização integral da forma de comutadores

A forma \(\beta\) usada em AH.746 é realizada diretamente pelas
matrizes integrais dos três modelos. Para \(K=H-I\), a imagem
\(D=K\mathbb Z^4\) tem base nas colunas ativas: índices (0,1)
em M1 e (0,3) em M2/M3. A aplicação \(\phi\) tal que
\(Kv=D\phi(v)\) é \((v_1,v_2)\) em M1 e \((v_1,v_4)\)
em M2/M3.

Escolhendo \(u_1=e_1\) e \(u_2=e_2\) em M1, ou
\(u_1=e_1\) e \(u_2=e_4\) em M2/M3, e tomando
\(y_i=t_{2^{k-1}u_i}\), \(x=t_vg\), obtemos
\[
[y_1,x]=2^{k-1}D_1,\quad
[y_2,x]=2^{k-1}D_2,\quad [y_1,y_2]=1
\]
módulo \(2^kD\). Portanto a forma efetiva é
\[
\beta((a,b,c),(a',b',c'))=(ac'+ca',bc'+cb').
\]
Isto confirma que a classificação AH.749, de ordem 24 e tipo
\(AGL(2,2)\cong S_4\), aplica-se aos três modelos codificados.

A conclusão não afirma que todas as 24 isometrias se levantem a
automorfismos de \(N_v\); esse problema depende dos dados centrais
da extensão.

Verificador: `verificadores/ah7750_c15_integral_pairing_realization.py`.
Diário: `diario_de_pesquisa/etapa-583cz3ah7-750-c15-realizacao-integral-forma-comutadores-2027-01-01.md`.

### 30.256 — AH.7.751-C15: isometrias levantáveis da forma de comutadores

Para o normalizador canônico \(N_0=N_{Q_k}(B_0)\), a extensão
central é controlada pela forma de comutadores
\(\beta:\Lambda^2V\to T\) e pela aplicação de quadrados
\(q:V\to Z/2Z\). Uma isometria \((A,B)\) de \(\beta\)
levanta precisamente quando existe uma automorfia do centro que
induz \(B\) em \(T\) e satisfaz \(q(Au)=Cq(u)\).

Na decomposição \(Z/2Z=T\oplus\mathbb F_2^2\), a ação induzida
por uma automorfia do centro tem forma
\[
(t,f)\longmapsto (Bt+Ff,Uf),
\quad U,B\in GL(2,\mathbb F_2),\quad
F\in M_2(\mathbb F_2).
\]
A enumeração dos 24 pares de isometrias de \(\beta\), com os
dados integrais de quadrados, fornece:
\[
\begin{array}{c|c|c}
\text{Modelo}&k&\text{imagem levantável em }\operatorname{Isom}(\beta)\\
M1&k\ge1&S_4\ (24)\\
M2,M3&k=1&D_8\ (8)\\
M2,M3&k\ge2&S_4\ (24)
\end{array}
\]
Nos casos de ordem oito, a distribuição dos elementos é
1 de ordem 1, 5 de ordem 2 e 2 de ordem 4, identificando \(D_8\).

A mudança em M2/M3 entre \(k=1\) e \(k\ge2\) é causada pela
paridade dos vetores \(2^{k-1}D_i\) nas coordenadas integrais
do centro. A conclusão classifica a imagem de \(\operatorname{Aut}(N_0)\)
na isometria de \(\beta\), não o grupo completo de automorfismos,
que também contém automorfismos centrais triviais no quociente.

Verificador: `verificadores/ah7751_c15_liftable_pairing_isometries.py`.
Diário: `diario_de_pesquisa/etapa-583cz3ah7-751-c15-isometrias-levantaveis-normalizador-2027-01-01.md`.

### 30.257 — AH.7.752-C15: núcleo da ação de automorfismos

O núcleo de \(\operatorname{Aut}(N_v)\to\operatorname{Isom}(\beta)\)
age trivialmente em \(V=N_v/Z(N_v)\) e em \(T=[N_v,N_v]\).
Na decomposição \(Z/2Z=T\oplus\mathbb F_2^2\), a ação central
tem forma \(C(t,f)=(t+Ff,Uf)\), com \(U\in GL(2,\mathbb Z)\)
e \(F\in M_2(\mathbb F_2)\). A compatibilidade exige fixar as
três classes de quadrados: \(Uf_i=f_i\), \(Ff_i=0\), onde
\(f_i\) é a componente livre de \(q(e_i)\).

A enumeração exata módulo 2 fornece imagem residual de ordem 8
para M1 em todo \(k\), e para M2/M3 quando \(k\ge2\).
Para M2/M3 em \(k=1\), a imagem residual é trivial, pois duas
componentes livres independentes obrigam \(U=I\) e \(F=0\).
O núcleo integral é infinito em todos os casos, contendo \(\Gamma(2)\).

Verificador: `verificadores/ah7752_c15_automorphism_kernel.py`.
Diário: `diario_de_pesquisa/etapa-583cz3ah7-752-c15-nucleo-automorfismos-2027-01-01.md`.

### 30.258 — AH.7.753-C15: módulo das torções centrais

Para \(V=N_v/Z(N_v)\) e \(T=[N_v,N_v]\cong C_2^2\),
os deslocamentos dos levantamentos por elementos de \(T\)
fornecem \(H=\operatorname{Hom}(V,T)\cong C_2^6\).
Se \((A,B)\) é a ação induzida em \((V,T)\), a conjugação
em \(H\) é \((g\cdot\varphi)(u)=B\varphi(A^{-1}u)\).

A enumeração de 64 mapas verifica a ação e fornece:
- para \(G\cong S_4\): órbitas de tamanhos 1, 3, 4, 6 (duas),
  8 e 12 (três); somente o mapa zero é fixo;
- para \(G\cong D_8\): tamanhos 1 (duas), 2 (três), 4 (dez)
  e 8 (duas); dois mapas são fixos.

As extensões corretas são
\(1\to H\to K\to C_0\to1\) e
\(1\to K\to\operatorname{Aut}(N_v)\to G\to1\),
onde \(C_0\) é a imagem integral do núcleo em \(\operatorname{Aut}(Z)\).
Sua redução módulo 2 tem ordem 8 para M1 em todo \(k\) e
para M2/M3 em \(k\ge2\), e ordem 1 para M2/M3 em \(k=1\).
Não se afirma cisão de nenhuma extensão.

Verificador: `verificadores/ah7753_c15_automorphism_extension_module.py`.
CI: `53125665519` (job `verify` e etapa de verificação aprovados).
Diário: `diario_de_pesquisa/etapa-583cz3ah7-753-c15-extensao-modulo-automorfismos-2027-01-01.md`.

### 30.259 — AH.7.754-C15: núcleo integral e cisão central

Seja \(W\leq\mathbb F_2^2\) o espaço gerado pelas componentes
livres das três classes de quadrados. A condição de extensão
para \(C(t,f)=(t+Ff,Uf)\) é \(U|_W=I\) e \(F|_W=0\).

A verificação para \(k=1,\ldots,8\) dá:
- M1: \(\dim W=1\) para todo \(k\);
- M2/M3: \(\dim W=2\) em \(k=1\), e \(\dim W=1\) para \(k\ge2\).

Se \(\dim W=1\), com gerador \(w\neq0\), então
\(C_0\cong C_2^2\times\Gamma_w\), onde
\(\Gamma_w=\{U\in GL(2,\mathbb Z):Uw\equiv w\pmod2\}\)
tem índice 3 em \(GL(2,\mathbb Z)\).
Se \(\dim W=2\), então \(C_0=\Gamma(2)\), o subgrupo principal
de congruência de nível 2, de índice 6.

A escolha de levantamentos por
\(z_i(C)=(C(q_i)-q_i)/2\) satisfaz a identidade de cociclo
\(z_i(CD)=z_i(C)+C(z_i(D))\), dando uma seção explícita para
a extensão central. Como \(C_0\) fixa \(T\), sua ação em
\(H=\operatorname{Hom}(V,T)\cong C_2^6\) é trivial. Assim,
para as apresentações codificadas,
\(K=\ker(\operatorname{Aut}(N_v)\to G)\cong C_2^6\times C_0\).

Portanto:
- M1, todo \(k\), e M2/M3, \(k\ge2\):
  \(K\cong C_2^8\times\Gamma_w\);
- M2/M3, \(k=1\): \(K\cong C_2^6\times\Gamma(2)\).

A sequência \(1\to K\to\operatorname{Aut}(N_v)\to G\to1\)
permanece sem cisão demonstrada.

Verificador: `verificadores/ah7754_c15_integral_automorphism_kernel.py`.
CI corrigida: `53125836411` (job e verificador aprovados).
Diário: `diario_de_pesquisa/etapa-583cz3ah7-754-c15-nucleo-integral-automorfismos-2027-01-01.md`.

### 30.260 — AH.7.755-C15: auditoria da cisão da extensão final

A imagem finita \(G\) da AH.751 é fechada por composição
para M1–M3 e \(k=1,\ldots,8\). Isso não implica que a sequência
\(1\to K\to\operatorname{Aut}(N_v)\to G\to1\) cinda.

Para uma seção set-theoretic \(s:G\to\operatorname{Aut}(N_v)\),
o defeito
\(c(g,h)=s(g)s(h)s(gh)^{-1}\in K\)
é trivial para todos \(g,h\) exatamente quando \(s\) é
homomórfica. A cisão da extensão central do subproblema \(C_0\)
não resolve essa obstrução final.

Resultado AH.755: estrutura de grupo de \(G\) auditada;
cisão da extensão final permanece **não decidida**. O próximo
passo é obter apresentações por geradores e relações para \(G\),
escolher levantamentos integrais e calcular seus defeitos.

Verificador: `verificadores/ah7755_c15_extension_factor_set_audit.py`.
CI: pendente no momento do registro.
Diário: `diario_de_pesquisa/etapa-583cz3ah7-755-c15-obstrucao-cisao-extensao-2027-01-01.md`.

### 30.261 — AH.7.756-C15: apresentações do quociente finito

Para cada modelo e \(k=1,\ldots,8\), a enumeração da imagem
\(G\) da AH.751 permite escolher geradores e verificar as relações:

- Se \(|G|=24\), existem \(s,t\) de ordens 2 e 3, com
  \((st)^4=1\), que geram todo \(G\). Logo
  \(G\cong S_4=\langle s,t\mid s^2=t^3=(st)^4=1\rangle\).
- Se \(|G|=8\), existem \(r,s\) com \(r^4=s^2=1\),
  \(srs=r^{-1}\), gerando todo \(G\); logo \(G\cong D_8\).

O verificador realiza busca finita exaustiva e confirma as relações
e o fecho gerado. Isso classifica apresentações do quociente \(G\),
mas não constrói levantamentos em \(\operatorname{Aut}(N_v)\).
A cisão da extensão final permanece **não decidida**.

Verificador: `verificadores/ah7756_c15_quotient_presentations.py`.
CI: run 53126081781 pendente no momento do registro.
Diário: `diario_de_pesquisa/etapa-583cz3ah7-756-c15-apresentacoes-quociente-finito-2027-01-01.md`.

### 30.262 — AH.7.757-C15: fator de extensão em quociente finito de classe 2

Constrói-se o grupo finito \(V\times Z\), com
\(V=\mathbb F_2^3\), \(Z=\mathbb F_2^4\), e lei
\((u,z)(v,w)=(u+v,z+w+f(u,v))\), escolhendo \(f\) de modo
que os quadrados e comutadores reproduzam os dados \(q\) e
\(\beta\). Para cada elemento \((A,B)\in G\), o verificador
procura uma ação central \(C\) compatível e constrói uma correção
quadrática \(h\), testando a preservação da multiplicação em todos
os elementos do grupo finito.

Depois, compara os levantamentos canônicos de \(g,h\) com o de
\(gh\), obtendo o fator de extensão da seção escolhida. Defeitos
não triviais não provam não cisão, pois outra seção pode alterar o
fator. O modelo finito tampouco decide a extensão integral de
\(\operatorname{Aut}(N_v)\).

Verificador: `verificadores/ah7757_c15_finite_extension_factor_set.py`.
CI: run `53126284709` ainda em execução; a primeira execução `53126211141` falhou.
Diário: `diario_de_pesquisa/etapa-583cz3ah7-757-c15-fator-extensao-finito-classe2-2027-01-01.md`.

### 30.263 — AH.7.758-C15: critério de cociclo para levantamentos individuais

Para um automorfismo candidato \((A,B)\) e uma transformação central
compatível \(C\), define-se
\[
\Delta(u,v)=f(Au,Av)+C f(u,v).
\]
O levantamento \(\Phi(u,z)=(Au,Cz+h(u))\) preserva a lei se
\[
h(u+v)+h(u)+h(v)=\Delta(u,v).
\]
Quando \(\Delta(e_i,e_i)=0\) e
\(\Delta(e_i,e_j)=\Delta(e_j,e_i)\), uma solução explícita é
\(h(u)=\sum_{i<j}u_i u_j\Delta(e_i,e_j)\). O verificador testa
essas condições e a identidade para todos os pares de \(V^2\).

Esta etapa trata da existência de levantamentos individuais; não
produz uma seção homomórfica simultânea e não decide a cisão da
extensão final.

Verificador: `verificadores/ah7758_c15_lift_cochain_criterion.py`.
CI: run `53126441268` concluído com sucesso (job `verify` e etapa `Verify cochain criterion`).
Diário: `diario_de_pesquisa/etapa-583cz3ah7-758-c15-criterio-cociclo-levantamentos-2027-01-01.md`.

### 30.264 — AH.7.759-C15: equações de composição para uma seção global

Para candidatos de levantamento \(s(g)=(A_g,C_g,h_g)\), a condição
de homomorfismo é
\[
C_{gh}=C_gC_h,\qquad
h_{gh}(u)=C_gh_h(u)+h_g(A_hu).
\]
O verificador enumera as escolhas centrais compatíveis e testa
compatibilidade par a par. Essa condição é necessária, mas não
suficiente: é preciso uma escolha simultânea e consistente de
levantamento para cada elemento de \(G\). A cisão da extensão
permanece não decidida.

Verificador: `verificadores/ah7759_c15_pairwise_section_equations.py`.
CI: run `53126693609` concluído com sucesso (job `verify` e etapa `Verify pairwise section equations`).
Diário: `diario_de_pesquisa/etapa-583cz3ah7-759-c15-equacoes-composicao-secao-global-2027-01-01.md`.

### 30.265 — AH.7.760-C15: decomposição em duas obstruções de cisão

No escopo dos normalizadores canônicos dos modelos codificados M1–M3,
as AH.753–AH.754 descrevem o núcleo como \(K\cong H\times C_0\),
com \(H=\operatorname{Hom}(V,T)\cong C_2^6\) e ação trivial de
\(C_0\) sobre \(H\). O quociente por \(H\) produz a extensão
\[
1\to C_0\to E/H\to G\to1.
\]
Uma seção da extensão original induz necessariamente uma seção desta
extensão quociente. A recíproca exige ainda levantar uma seção do
quociente através do núcleo abeliano \(H\), o que conduz a uma
obstrução de 2-cociclo com a ação induzida.

A cisão permanece não decidida. A descrição não classifica toda a
extensão integral de \(\operatorname{Aut}(N_v)\), nem permite
transferir automaticamente resultados de quocientes finitos.

Diário: `diario_de_pesquisa/etapa-583cz3ah7-760-c15-decomposicao-obstrucao-cisao-2027-01-01.md`.

**Auditoria de homologação:** AH.7.760 é uma formulação/redução estrutural. Não foi localizado workflow nem execução de CI própria; portanto, não está homologada por CI.

### 30.266 — AH.7.761-C15: quociente residual módulo 2

Para \(C_0=\{(F,U):U|_W=I,\ F|_W=0\}\), a redução módulo 2
tem imagem \(C_2^3\) quando \(\dim W=1\), com núcleo \(\Gamma(2)\);
quando \(\dim W=2\), \(C_0=\Gamma(2)\) e a imagem é trivial.
Assim, a redução finita não elimina o subgrupo de congruência infinito
nos casos de dimensão um. A extensão integral com núcleo \(C_0\)
permanece não decidida.

Verificador: `verificadores/ah7761_c15_residual_kernel_mod2_quotient.py`.
Diário: `diario_de_pesquisa/etapa-583cz3ah7-761-c15-quociente-residual-mod2-2027-01-01.md`.
CI: run `53127058557` concluído com sucesso (job `verify` e etapa `Verify residual kernel mod-2 quotient`).

### 30.267 — AH.7.762-C15: ação por conjugação no quociente residual

Para \(\dim W=1\), o quociente residual é \(C_0/\Gamma(2)\cong C_2^3\).
A etapa calcula a conjugação induzida pelos levantamentos centrais
admissíveis, verifica que a ação no quociente independe da escolha do
levantamento e que preserva o conjunto de oito elementos. Para
\(\dim W=2\), o quociente residual é trivial. Isso não determina
a ação sobre \(\Gamma(2)\), nem decide a extensão integral.

Para todos os casos não triviais examinados, a imagem da ação tem ordem 6 e distribuição de ordens 1:1, 2:3, 3:2, identificando-a com S3. A ação é independente da escolha do levantamento central. O subgrupo infinito Gamma(2) continua sem classificação de sua ação.

Verificador: `verificadores/ah7762_c15_residue_conjugation_action.py`.
Diário: `diario_de_pesquisa/etapa-583cz3ah7-762-c15-acao-conjugacao-quociente-residual-2027-01-01.md`.
CI: run `53127179729` concluído com sucesso (job `verify` e etapa `Verify residual conjugation action`).

### 30.268 — AH.7.763-C15: núcleo da ação residual

Nos casos não triviais, AH.756 e AH.762 identificam \(G\cong S_4\)
e a imagem da ação em \(C_0/\Gamma(2)\) com \(S_3\). O núcleo tem
ordem quatro e, sendo normal em \(S_4\), é o subgrupo de Klein
\(V_4\). Assim, a ação residual fatoriza por \(S_4/V_4\cong S_3\).
O verificador reforçado testa diretamente a ordem, o expoente, a
comutatividade e a normalidade do núcleo. Para M2/M3 com k=1, o
quociente residual é trivial.

Isso não determina a ação sobre o subgrupo infinito \(\Gamma(2)\)
e não decide a cisão da extensão integral.

Diário: `diario_de_pesquisa/etapa-583cz3ah7-763-c15-nucleo-acao-residual-v4-2027-01-01.md`.
CI: run `53127275346` concluído com sucesso (job `verify` e etapa `Verify residual conjugation action`).

### 30.269 — AH.7.764-C15: decomposição do módulo residual

Nos casos não triviais, a ação de \(S_3\) sobre
\(R=C_0/\Gamma(2)\cong(\mathbb F_2)^3\) tem órbitas de tamanhos
\(1,1,3,3\) e subespaço fixo de dimensão um. A auditoria ampliada
procura um complemento invariante de dimensão dois e verifica que a
ação nele tem imagem de ordem seis. Se confirmada pela CI, isso dá
\[
R\cong\mathbf 1\oplus V_{\mathrm{nat}},
\]
com \(V_{\mathrm{nat}}\cong\mathbb F_2^2\) a representação natural
de \(S_3\cong GL(2,\mathbb F_2)\). O resultado é sobre o quociente
residual finito; não classifica a ação em \(\Gamma(2)\).

Diário: `diario_de_pesquisa/etapa-583cz3ah7-764-c15-decomposicao-modulo-residual-2027-01-01.md`.
CI: run `53127696699` concluído com sucesso (job `verify` e etapa `Verify residual module decomposition`).

### 30.270 — AH.7.765-C15: reticulado de submódulos invariantes

A auditoria enumera os subgrupos aditivos invariantes sob a ação
residual de \(S_3\). Nos casos não triviais, há exatamente um
submódulo próprio de dimensão um (a reta fixa) e um de dimensão dois
(o complemento natural), com interseção trivial e soma igual a R.
O reticulado de submódulos invariantes tem, portanto, quatro elementos:
0, a reta fixa, o plano natural e R. Isso confirma a decomposição
\(R\cong\mathbf1\oplus V_{nat}\) e exclui submódulos próprios
invariantes adicionais.

Diário: `diario_de_pesquisa/etapa-583cz3ah7-765-c15-reticulado-submodulos-residuais-2027-01-01.md`.
CI: run `53127794025` concluído com sucesso (job `verify` e etapa `Verify residual module decomposition`).

### 30.271 — AH.7.766-C15: centralizador da ação residual

Para \(R\cong\mathbf1\oplus V_{nat}\), com a ação natural de
\(S_3\cong GL(2,\mathbb F_2)\) no segundo fator,
\[
\operatorname{End}_{S_3}(R)\cong\mathbb F_2\times\mathbb F_2,
\qquad C_{GL(R)}(S_3)=\{I\}.
\]
Os termos cruzados desaparecem porque o módulo natural não tem
vetores nem funcionais invariantes não nulos; o centralizador de
GL(2,2) em M2(F2) é escalar. Como F2 tem apenas uma unidade, o
centralizador em GL(R) é trivial.

O verificador enumera os 168 automorfismos aditivos de R e testa
diretamente o centralizador da imagem residual. O resultado se refere
apenas ao quociente finito R, não à ação sobre Γ(2) ou C0.

Diário: `diario_de_pesquisa/etapa-583cz3ah7-766-c15-centralizador-acao-residual-2027-01-01.md`.
CI: run `53127938713` concluído com sucesso (job `verify`, etapa `Verify residual conjugation action`).

### 30.272 — AH.7.767-C15: normalizador da ação residual

Nos casos não triviais, \(R=\mathbf1\oplus V_{nat}\) e a imagem
residual de \(S_3\) é todo \(GL(2,\mathbb F_2)\) no plano natural.
Como a reta fixa e o plano são os únicos submódulos próprios
invariantes, qualquer elemento do normalizador preserva ambos.
Assim,
\[
N_{GL(R)}(S_3)=\{1\}\times GL(2,\mathbb F_2)
\cong S_3,
\qquad |N_{GL(R)}(S_3)|=6.
\]
A verificação enumera os 168 automorfismos de \(R\), calcula o
normalizador por conjugação e testa a igualdade com a imagem residual.
O resultado é apenas sobre o módulo finito R.

Diário: `diario_de_pesquisa/etapa-583cz3ah7-767-c15-normalizador-acao-residual-2027-01-01.md`.
CI: run `53128168444` concluído com sucesso (job `verify`, etapa `Verify residual action normalizer`).

### 30.273 — AH.7.768-C15: anel de endomorfismos equivariantes

Para \(R=\mathbf1\oplus V_{nat}\), os dois fatores são simples e
não isomorfos como módulos de \(S_3\). Portanto os homomorfismos
cruzados são nulos e
\[
\operatorname{End}_{S_3}(R)\cong\mathbb F_2\times\mathbb F_2.
\]
Há exatamente quatro idempotentes, correspondentes a zero, identidade
e às duas projeções canônicas sobre a reta trivial e o plano natural.
A decomposição em componentes isótipas é, assim, intrinsecamente
determinada pela ação residual. O verificador enumera todos os
endomorfismos lineares de R e testa a equivariança e a idempotência.

Diário: `diario_de_pesquisa/etapa-583cz3ah7-768-c15-endomorfismos-projetores-residuais-2027-01-01.md`.
CI: run `53128336351` concluído com sucesso (job `verify`, etapa `Verify equivariant endomorphism ring`).

### 30.274 — AH.7.769-C15: automorfismos que preservam os fatores

Para a decomposição residual \(R=L\oplus P\), com L trivial
unidimensional e P natural bidimensional, o estabilizador que
preserva ambos os fatores é
\[
\operatorname{Stab}_{GL(R)}(L,P)
\cong GL(1,2)\times GL(2,2)
\cong S_3,
\]
de ordem seis. Ele coincide com o normalizador da imagem residual
identificado na AH.767. Por outro lado,
\[
\operatorname{Aut}_{S_3}(R)
=\operatorname{End}_{S_3}(R)^\times
\cong(F_2\times F_2)^\times
=\{I\}.
\]
A conjugação pelo normalizador induz todos os automorfismos de S3,
de modo que o mapa para \(\operatorname{Aut}(S_3)\) é isomorfismo.
A CI testa diretamente essas afirmações por enumeração finita.

Diário: `diario_de_pesquisa/etapa-583cz3ah7-769-c15-automorfismos-preservam-fatores-residuais-2027-01-01.md`.
CI: run `53128590367` concluído com sucesso (job `verify`, etapa `Verify factor-preserving residual automorphisms`).

### 30.275 — AH.7.770-C15: fatoração da representação residual

Nos casos não triviais, a ação residual de \(G\cong S_4\) tem
núcleo \(V_4\) e imagem \(S_3\). O verificador agora compara cada
fibra da aplicação de ação com o coset correspondente do núcleo:
são seis fibras, cada uma com quatro elementos. Isso certifica
\[
S_4/V_4\cong S_3
\]
e mostra que a representação em R é inflada da representação natural
de S3 ao longo desse quociente. Assim, V4 age trivialmente em R.
O resultado permanece restrito ao módulo residual finito.

Diário: `diario_de_pesquisa/etapa-583cz3ah7-770-c15-fatoracao-representacao-s4-v4-2027-01-01.md`.
CI: run `53128818032` concluído com sucesso (job `verify`, etapa `Verify residual representation factorization`).

### 30.276 — AH.7.771-C15: homomorfismos equivariantes de V4 em R

Considera-se V4 como módulo pela conjugação de S4 e
\(R=\mathbf1\oplus V_{nat}\) como módulo residual. A previsão
teórica é
\[
\operatorname{Hom}_{S_3}(V_4,R)\cong\mathbb F_2.
\]
Assim, existem dois homomorfismos equivariantes: o nulo e um único
não nulo, que identifica V4 com o plano natural de R. O verificador
enumera as 64 aplicações lineares, testa equivariância para todos
os elementos de G e verifica a injetividade da aplicação não nula.
A conclusão diz respeito somente aos módulos residuais finitos.

Diário: `diario_de_pesquisa/etapa-583cz3ah7-771-c15-hom-equivariantes-v4-r-2027-01-01.md`.
CI: run `53128966689` concluído com sucesso (job `verify`, etapa `Verify equivariant maps V4 to R`).

### 30.277 — AH.7.772-C15: complementos da extensão finita S4 por V4

Para a extensão auxiliar \(1\to V_4\to S_4\to S_3\to1\),
a enumeração procura todos os subgrupos de ordem seis que intersectam
V4 trivialmente e projetam isomorficamente sobre S3. A previsão é
que existam exatamente quatro complementos, conjugados transitivamente
por V4, com estabilizador trivial. Isso demonstra que a extensão
finita é cindida e corresponde à classe nula em
\(H^2(S_3,V_4)\) para a ação natural.

O resultado não se transfere automaticamente à extensão integral
\(1\to C_0\to E\to S_4\to1\), nem à ação em \(\Gamma(2)\).

Diário: `diario_de_pesquisa/etapa-583cz3ah7-772-c15-complementos-extensao-s4-v4-2027-01-01.md`.
CI: run `53129378325` concluído com sucesso (job `verify`, etapa `Verify complements of V4`).

### 30.278 — AH.7.773-C15: cohomologia de S3 no módulo natural

Para \(V\cong\mathbb F_2^2\) natural de
\(S_3\cong GL(2,\mathbb F_2)\), um subgrupo normal C3 age sem
vetores fixos não nulos. Como 3 é invertível em F2,
\(H^q(C_3,V)=0\) para q>0 e \(V^{C_3}=0\). A sequência espectral
de Lyndon–Hochschild–Serre para C3 ⋊ C2 dá
\[
H^n(S_3,V)=0\quad(n\ge0).
\]
Em particular, H1 e H2 se anulam. Isso explica a cisão da extensão
finita auxiliar por V4 e a conjugação única dos complementos; não
implica cisão da extensão integral original.

Diário: `diario_de_pesquisa/etapa-583cz3ah7-773-c15-cohomologia-s3-modulo-natural-2027-01-01.md`.
CI: run `53129404788` concluído com sucesso (job `verify`, etapa `Verify cohomology hypotheses`).

### 30.279 — AH.7.774-C15: cohomologia do módulo residual completo

Para \(R=L\oplus V_{nat}\), a AH.773 dá
\(H^n(S_3,V_{nat})=0\). O fator trivial L≅F2 satisfaz
\(H^n(S_3,F_2)\cong H^n(C_2,F_2)\cong F_2\), usando
\(S_3=C_3\rtimes C_2\) e a invertibilidade de 3 em F2.
Logo
\[
H^n(S_3,R)\cong F_2\quad(n\ge0).
\]
Em particular, H1 e H2 são unidimensionais e provêm exclusivamente
da reta trivial; o plano natural é cohomologicamente acíclico.
O cálculo continua restrito ao módulo residual finito.

Diário: `diario_de_pesquisa/etapa-583cz3ah7-774-c15-cohomologia-modulo-residual-completo-2027-01-01.md`.
CI: run `53129547762` concluído com sucesso (job `verify`, etapa `Verify full residual module cohomology hypotheses`).

### 30.280 — AH.7.775-C15: extensões centrais de S3 por C2

Como \(H^2(S_3,\mathbb F_2)\cong\mathbb F_2\), há duas classes
de extensões centrais com ação trivial. A classe nula é
\(C_2\times S_3\). A classe não nula é o pullback
\[
E=\{(g,t)\in S_3\times C_4:
t\bmod2=\operatorname{sgn}(g)\},
\]
uma extensão de ordem 12, com núcleo central C2 e sem seção.
Ela admite a apresentação \(C_3\rtimes C_4\), com C4 agindo
por inversão em C3. O verificador testa as duas extensões, suas
projeções, o núcleo e a obstrução explícita à seção.

Esta classificação é do coeficiente trivial C2; não classifica a
extensão integral original.

Diário: `diario_de_pesquisa/etapa-583cz3ah7-775-c15-extensoes-centrais-s3-c2-2027-01-01.md`.
CI: run `53129788297` concluído com sucesso (job `verify`, etapa `Verify central extensions of S3 by C2`).

### 30.281 — AH.7.776-C15: extensões de S3 pelo módulo residual R

Como \(R=\mathbb F_2\oplus V_{nat}\) e
\(H^2(S_3,V_{nat})=0\), resulta
\[
H^2(S_3,R)\cong H^2(S_3,\mathbb F_2)\cong\mathbb F_2.
\]
Há duas classes de extensões com a ação residual: a cindida
\(R\rtimes S_3\), de ordem 24, e a não cindida obtida de
\(V_{nat}\rtimes E_c\), onde E_c é a extensão central não cindida
de AH.775 e age em V_nat pela projeção em S3. A segunda tem ordem
48 e núcleo R. Não admite seção, pois uma seção induziria uma seção
para E_c→S3 após quocientar V_nat.

O verificador testa as duas construções, a ação no núcleo e a
obstrução à seção. O resultado permanece no nível finito residual.

Diário: `diario_de_pesquisa/etapa-583cz3ah7-776-c15-extensoes-s3-modulo-residual-2027-01-01.md`.
CI: run `53130068484` concluído com sucesso (job `verify`, etapa `Verify extensions by residual module`).

### 30.282 — AH.7.777-C15: restrição da classe a C2 e C3

A classe não nula de \(H^2(S_3,R)\) é detectada pelos subgrupos
de reflexão C2 e se anula no subgrupo de rotações C3. Na extensão
explícita da AH.776, a rotação possui levantamento de ordem três,
enquanto todo levantamento de uma reflexão tem quadrado não trivial
na coordenada central C2. Logo a restrição a C3 cinde e a restrição
a cada C2 de reflexão não cinde.

Diário: `diario_de_pesquisa/etapa-583cz3ah7-777-c15-restricao-cohomologica-c2-c3-2027-01-01.md`.
CI: run `53130168252` concluído com sucesso (job `verify`, etapa `Verify restriction to C2 and C3`).

### 30.283 — AH.7.778-C15: detecção por restrição a subgrupo de índice ímpar

Cada subgrupo de reflexão \(C_2\le S_3\) tem índice 3. Pela
identidade transferência-restrição,
\[
\operatorname{cor}\circ\operatorname{res}
=3\,\mathrm{id}=\mathrm{id}
\]
em cohomologia com coeficientes F2. Portanto a restrição é injetiva,
e a classe não nula de H²(S3,F2) é detectada em cada C2 de reflexão.
A restrição a C3 se anula, pois H²(C3,F2)=0.

O resultado fornece um critério local de detecção para esta
classe 2-primária específica; não se transfere sem hipóteses
à extensão integral original.

Diário: `diario_de_pesquisa/etapa-583cz3ah7-778-c15-deteccao-restricao-indice-impar-2027-01-01.md`.
CI: run `53130314016` concluído com sucesso (job `verify`, etapa `Verify odd-index restriction detection`).

### 30.284 — AH.7.779-C15: critério local-global de cisão residual

Como \(H^2(S_3,R)\cong F_2\) e a restrição a cada subgrupo
de reflexão C2 é injetiva (índice 3), a classe da extensão residual
é nula se e somente se a restrição a um único subgrupo de reflexão
é cindida. Para a classe nula, todas as restrições cindem; para a
classe não nula, nenhuma delas cinde. A restrição a C3 não detecta
a classe.

O critério é completo para a família finita com quociente S3 e
módulo R já classificada. Não se aplica diretamente à extensão
integral de C0 por S4.

Diário: `diario_de_pesquisa/etapa-583cz3ah7-779-c15-criterio-local-global-cisao-residual-2027-01-01.md`.
CI: run `53130443639` concluído com sucesso (job `verify`, etapa `Verify local-global splitting criterion`).

### 30.285 — AH.7.780-C15: Sylow 2 e limites da restrição integral

S4 possui três subgrupos de Sylow 2, todos isomorfos a D8,
conjugados e de índice 3. Para coeficientes abelianos em uma
situação de módulo, transferência-restrição dá
\(\mathrm{cor}\circ\mathrm{res}=3\,id\); assim, a restrição
é injetiva na parte 2-primária. A conclusão não vale para torsão
arbitrária, e C0 não é em geral um módulo abeliano, pois contém
Gamma(2). A extensão integral requer análise não abeliana própria.

Diário: `diario_de_pesquisa/etapa-583cz3ah7-780-c15-sylow2-restricao-integral-limites-2027-01-01.md`.
CI: run `53130649026` concluído com sucesso (job `verify`, etapa `Verify Sylow-2 restriction framework`).

### 30.286 — AH.7.781-C15: imagem dos Sylow 2 no quociente residual

Para o quociente \(S_4\to S_3\) de núcleo V4, cada Sylow
\(D_8\) contém V4 e sua imagem é um C2 de reflexão. Os três
Sylow distintos produzem os três C2 distintos de S3. Assim, a
classe residual não nula continua detectada na restrição a cada
Sylow D8, por meio do quociente C2.

Isso permanece uma conclusão da extensão finita residual; não
classifica a restrição da extensão integral com núcleo C0.

Diário: `diario_de_pesquisa/etapa-583cz3ah7-781-c15-sylow2-imagem-quociente-residual-2027-01-01.md`.
CI: run `53131275927` concluído com sucesso (job `verify`, etapa `Verify shared V4 conjugation compatibility`).

### 30.287 — AH.7.782-C15: interseções dos Sylow 2 e geração de S4

Os três Sylow D8 de S4 têm interseção par a par exatamente V4;
quaisquer dois distintos geram S4. No quociente S4/V4≅S3,
as duas imagens são reflexões distintas e geram S3. A união dos
três Sylow tem 16 elementos e não é subgrupo. Uma futura colagem
de dados locais deve controlar compatibilidade nos V4 comuns;
a enumeração finita não decide a cisão integral.

Diário: `diario_de_pesquisa/etapa-583cz3ah7-782-c15-intersecoes-sylow2-geracao-s4-2027-01-01.md`.
CI: run `53131378709` concluído com sucesso (job `verify`, etapa `Verify preimage and amalgam lemma`).

### 30.288 — AH.7.783-C15: compatibilidade das ações locais sobre V4

A ação de conjugação de S4 sobre V4 tem núcleo V4 e imagem
\(GL(2,2)\cong S3\). Cada Sylow D8 induz uma das três involuções
não triviais da imagem; quaisquer duas geram GL(2,2). Portanto
as ações locais sobre o V4 compartilhado são restrições compatíveis
de uma ação global única. Isso não determina os cociclos da
extensão não abeliana com núcleo C0.

Diário: `diario_de_pesquisa/etapa-583cz3ah7-783-c15-compatibilidade-conjugacao-v4-comum-2027-01-01.md`.
CI: run `53131631733` concluído com sucesso (job `verify`, etapa `Verify Bass-Serre six-cycle`).

### 30.289 — AH.7.784-C15: pré-imagens e obstrução de colagem amalgamada

Para uma extensão \(\pi:E\twoheadrightarrow S_4\), e dois
Sylow distintos P,Q, temos
\[
\pi^{-1}(P)\cap\pi^{-1}(Q)=\pi^{-1}(V_4),\qquad
\langle\pi^{-1}(P),\pi^{-1}(Q)\rangle=E.
\]
Seções locais coincidentes em V4 induzem um homomorfismo do
produto amalgamado \(P*_{V_4}Q\), mas só descem a S4 se anularem
o núcleo da projeção do amalgamado para S4. Portanto a
compatibilidade em V4 não basta: as relações adicionais de S4
são uma obstrução independente a verificar.

Diário: `diario_de_pesquisa/etapa-583cz3ah7-784-c15-preimagens-amalgam-colagem-local-2027-01-01.md`.
CI: run `53131677995` concluído com sucesso (job `verify`, etapa `Verify cyclic amalgam kernel`).

### 30.290 — AH.7.785-C15: núcleo cíclico do amalgamado D8 *_V4 D8

Para dois Sylow distintos A,B de S4, com interseção C=V4,
o mapa natural \(A*_C B\twoheadrightarrow S4\) é sobrejetivo.
Seu núcleo N é livre de torção por Bass–Serre, pois intersecta
trivialmente os conjugados dos fatores finitos. A característica
de Euler é \(1/8+1/8-1/4=0\); como o índice de N é 24,
\(\chi(N)=0\), e o posto livre é 1. Portanto \(N\cong Z\).

Seções locais coincidentes em V4 descem a uma seção global
exatamente quando a imagem do gerador de N é a identidade.
A colagem global tem, assim, uma única relação adicional a
verificar. Seu valor na extensão integral permanece desconhecido.

Diário: `diario_de_pesquisa/etapa-583cz3ah7-785-c15-nucleo-amalgamado-ciclico-2027-01-01.md`.
CI: run `53131956988` concluído com sucesso (job `verify`, etapa `Verify spanning tree cycle generator`).

### 30.291 — AH.7.786-C15: ciclo de seis arestas no quociente de Bass–Serre

O quociente da árvore de Bass–Serre pelo núcleo N de
\(D_8*_{V_4}D_8\twoheadrightarrow S_4\) tem três vértices
de cada tipo e seis arestas, indexadas por S4/V4. Cada vértice
tem grau dois e o grafo é conexo; portanto é um ciclo de seis
arestas. Seu primeiro Betti é 1, correspondendo ao gerador de
N≅Z. O ciclo descreve o gerador até inversão/conjugação, mas
sua imagem na extensão integral ainda não foi calculada.

Diário: `diario_de_pesquisa/etapa-583cz3ah7-786-c15-grafo-bass-serre-ciclo-seis-arestas-2027-01-01.md`.
CI: run `53132176981` concluído com sucesso (job `verify`, etapa `Verify explicit amalgam kernel word`).

### 30.292 — AH.7.787-C15: árvore geradora e gerador do ciclo

No grafo quociente de Bass–Serre com seis vértices e seis arestas,
uma árvore geradora contém cinco arestas e deixa exatamente uma
corda. Essa aresta não arbórea fecha o ciclo único e determina o
gerador de \(N\cong\mathbb Z\), até inversão (orientação) e
conjugação (basepoint). A etapa fixa a estrutura combinatória;
a palavra reduzida em representantes de A e B e sua imagem em E
permanecem por calcular.

Diário: `diario_de_pesquisa/etapa-583cz3ah7-787-c15-arvore-geradora-gerador-ciclo-2027-01-01.md`.
CI: pendente.

### 30.293 — AH.7.788-C15: palavra explícita do gerador do núcleo

Com representantes lexicograficamente mínimos dos cosets e
orientação fixada do ciclo, as transições alternadas são
\(b=(1\ 2)\in B\setminus V_4\) e
\(a=(2\ 3)\in A\setminus V_4\). A palavra fundamental é
\[
w=(ba)^3.
\]
Em S4, ba é um 3-ciclo e w=1. Em \(A*_{V_4}B\), w é uma
palavra reduzida de seis sílabos alternados, nenhum no grupo
amalgamado; pelo teorema da forma normal, w não é trivial.
Como o núcleo é cíclico e w representa o ciclo fundamental,
w é seu gerador até inversão/conjugação.

A obstrução concreta na extensão integral passa a ser
\((\widetilde b\widetilde a)^3\in C_0\), para levantamentos
escolhidos. Seu valor ainda não foi calculado.

Diário: `diario_de_pesquisa/etapa-583cz3ah7-788-c15-palavra-explicita-gerador-amalgamado-2027-01-01.md`.
CI: pendente.

### 30.294 — AH.7.789-C15: levantamentos integrais e defeito de (ba)^3

Nos modelos auxiliares M1–M3, construímos uma base integral
do centro T⊕Z², T≅C2². Para m=2^k, os vetores quadrados
dos três geradores não centrais são:
\[
\begin{array}{c|ccc}
 &q_1&q_2&q_3\\
M1&(-1,0,m,0)&(0,-1,0,3m)&(0,0,1,0)\\
M2&(-1,0,0,3m/2)&(0,-1,m,0)&(0,0,1,0)\\
M3&(-1,0,0,3m/2)&(0,-1,m,m/2)&(0,0,1,0).
\end{array}
\]
As duas primeiras coordenadas são torsão módulo 2; as duas
últimas são livres inteiras. Os comutadores não triviais são
c1=(1,0,0,0) para [x1,x3] e c2=(0,1,0,0) para [x2,x3].

Identificamos S4 com AGL(2,F2), associando a=(2 3) e b=(1 2)
a pares de isometrias da forma de comutadores. Para cada par,
escolhemos mapas centrais integrais
\[
C(t,f)=(Bt+Ff\pmod2,\ Uf),\qquad U\in GL(2,\mathbb Z),
\]
levantando as oito possibilidades compatíveis módulo 2. As
imagens x_i↦X(Ae_i)z_i são construídas com a parte livre de
z_i igual à metade da diferença C(q_i)-q(Ae_i); a parte de
torsão é o twist em H=Hom(V,T). As relações de quadrados e
comutadores foram verificadas exatamente.

Para os levantamentos canônicos, em todos os casos representativos
(M1,k=1; M1,k=2; M2,k=2; M3,k=2), temos b~²=1 e a~² dado pelo
twist x2↦x2c1. O cubo w=(b~a~)³ fixa o centro integral e age por
\[
x_1\mapsto x_1c_2,\qquad
x_2\mapsto x_2c_1c_2,\qquad
x_3\mapsto x_3.
\]
Logo o defeito canônico é um elemento não trivial de H, não uma
ação não trivial na parte C0 do centro.

A variação dos levantamentos foi auditada:
- Entre as 64 combinações dos oito resíduos de mapas centrais
  compatíveis para a e b, as contagens (a~²=b~²=1; w=1; ambas)
  são: M1,k=1 (0,4,0); M1,k=2 (0,0,0);
  M2,k=2 (1,4,0); M3,k=2 (2,4,1).
- Para um par fixo de mapas centrais integrais, os 4096 pares
  de twists H fornecem 64 com a~²=b~²=1, 1024 com w=1 e
  32 que satisfazem simultaneamente as duas condições.
- Uma amostra de 20 elementos integrais de C0 por gerador
  (cinco U unimodulares estabilizando W módulo 2 e quatro F
  anulando W) produz 400 pares. As contagens (local; w=1; ambas;
  defeitos distintos) são: M1,k=1 (0,4,0,180);
  M1,k=2 (0,0,0,45); M2,k=2 (1,4,1,180);
  M3,k=2 (2,4,1,72).

A amostra mostra que o defeito varia sob modificações integrais
de C0, mas não esgota o grupo infinito C0. Um exemplo em M1,k=1 usa u_a=1 e u_b com
U_b=[[1,1],[0,1]], F_b=0; o cubo modificado induz
U_w=[[1,3],[0,1]] na parte livre do centro, enviando
f1↦f1 e f2↦3f1+f2. Se a~ e b~ forem
modificados por u_a,u_b∈C0, com x=b~a~,
c=u_b alpha_b(u_a) e alpha_g(u)=g~u g~^{-1}, então
\[
(\widetilde b'\widetilde a')^3
=c\,\alpha_x(c)\,\alpha_x^2(c)\,x^3.
\]
A fórmula vale sem supor que C0 seja abeliano.

CI: run 53135206283 concluído com sucesso (job verify, etapa Verify exact integral lifts and cube defect). O verificador confirma a apresentação integral dos modelos auxiliares e os levantamentos construídos. Isso não identifica M1–M3 com a colagem topológica original C15. Além disso, a e b são apenas um transpositor em cada fator D8; não foram construídas seções completas dos fatores nem verificadas todas as relações internas e de amalgamação. Portanto a cisão da extensão integral global continua sem decisão, e a classe de Whitehead do problema original C15 permanece em aberto.

Diário: diario_de_pesquisa/etapa-583cz3ah7-789-c15-levantamentos-defeito-palavra-ba-cubo-2027-01-01.md.

### 30.295 — AH.7.790-C15: relações de Coxeter e seção integral de S4

Para avançar além do teste de dois transpositores da AH.789,
consideramos os geradores de Coxeter
\[
S_4=\langle s_1,s_2,s_3\mid
s_i^2=1,\ (s_1s_2)^3=(s_2s_3)^3=1,\ s_1s_3=s_3s_1\rangle,
\]
com s1=(12), s2=(23), s3=(34). Construímos levantamentos
integrais dos três geradores para os modelos auxiliares M1–M3.

Para M1, em todos os valores 1≤k≤8, e para M2/M3, em
2≤k≤8, cada gerador possui 16 levantamentos involutivos entre
as escolhas enumeradas. Em cada um dos 21 casos, as contagens
são:
\[
\begin{array}{c|c}
\text{relação}&\text{pares que a satisfazem}\\
(s_1s_2)^3=1&128/256\\
(s_2s_3)^3=1&128/256\\
s_1s_3=s_3s_1&128/256
\end{array}
\]
Há exatamente 512 triplas simultâneas que satisfazem toda a
apresentação de Coxeter em cada caso. Como as imagens no
quociente são os geradores s1,s2,s3 de S4, cada tripla define
uma seção S4→Aut(N_v). Portanto, a extensão integral de
automorfismos sobre o quociente finito S4 cinde para os modelos
auxiliares e os valores de k acima.

A primeira versão do verificador continha uma comparação
incorreta para a relação distante: comparava s1s3 e s3s1
separadamente com a identidade. A condição foi corrigida para
comparar os dois produtos entre si. A CI final abaixo executou
a versão corrigida; a execução anterior não é usada como prova.

CI: run 53135972412 concluído com sucesso (job verify, etapa Verify full S4 Coxeter lift relations). O verificador cobre 21 casos e testa todas as relações de Coxeter nas triplas enumeradas.

**Escopo:** a cisão demonstrada é a da extensão dos grupos auxiliares codificados M1–M3. Não se conclui que a colagem topológica original C15 esteja identificada com algum desses modelos. A cisão de qualquer extensão diretamente associada ao complexo original continua condicionada a essa identificação. A classe de Whitehead Wh(C15) permanece em aberto.

Diário: diario_de_pesquisa/etapa-583cz3ah7-790-c15-relacoes-coxeter-s4-levantamentos-2027-01-01.md.

### 30.296 — AH.7.791-C15: órbitas das seções de S4 por conjugação de H

Na AH.790 foram construídas 512 seções da apresentação de
Coxeter de S4 em cada modelo auxiliar e valor de k considerado.
Nesta etapa, calculamos a ação simultânea por conjugação do
subgrupo H=Hom(V,T)≅C2^6 sobre essas triplas de levantamentos.

Em cada um dos 21 casos (M1, k=1,…,8; M2/M3, k=2,…,8),
o conjunto das 512 seções se decompõe em exatamente oito órbitas,
todas com cardinalidade 64:
\[
512=8\cdot64.
\]
Logo a ação de H é livre em cada seção, pois cada estabilizador
é trivial, e cada órbita é um torsor para H. O conjunto de seções
módulo conjugação por H tem exatamente oito classes.

A CI 53136421356 concluiu com sucesso, job verify, etapa
Verify H-conjugacy orbits of S4 sections. O verificador constrói
as 512 seções, aplica todos os 64 elementos de H a cada tripla,
confirma que a ação fecha no conjunto e calcula a partição em
órbitas.

**Limite:** essa classificação considera apenas H. O núcleo
integral completo também contém C0, infinito; sua ação não foi
classificada. Portanto, as oito órbitas não são necessariamente
as classes de conjugação sob o núcleo integral completo ou sob
todo Aut(N_v). O resultado continua restrito aos modelos
auxiliares M1–M3 e aos valores de k enumerados; não identifica
a colagem original C15 e não determina Wh(C15).

Diário: diario_de_pesquisa/etapa-583cz3ah7-791-c15-orbitas-secoes-s4-conjugacao-h-2027-01-01.md.

### 30.297 — AH.7.792-C15: ação amostrada de C0 sobre as órbitas de seções

A AH.791 encontrou oito órbitas de seções de S4 sob
H=Hom(V,T)≅C2^6. Nesta etapa, construímos levantamentos
integrais de representantes de C0 e calculamos a conjugação
sobre essas oito classes.

Para cada caso de posto um, foram testados 144 elementos
integrais, formados por matrizes U∈GL(2,Z) com coeficientes
em [-2,2] e todos os F admissíveis, cobrindo os oito resíduos
(U mod 2,F). Em cada resíduo, os representantes integrais
amostrados produziram a mesma permutação das oito órbitas.
A amostra induziu quatro permutações, formando V4≅C2×C2,
e dois dos oito resíduos agiram trivialmente. O padrão foi
verificado em M1, k=1,…,8 e M2/M3, k=2,…,8.

A construção dos levantamentos usa
z_i(C)=(C(q_i)-q_i)/2 e x_i↦x_i z_i(C). A conjugação
C L C⁻¹ foi calculada nos sete geradores integrais e depois
reduzida à órbita de H da seção resultante.

CI: run 53137238678 concluído com sucesso (job verify,
etapa Verify residual C0 action on section orbits).

**Limite:** a faixa de coeficientes [-2,2] é uma amostra finita,
não uma prova para todo GL(2,Z) ou todo C0. Assim, ainda não
se demonstrou que a ação integral completa fatora por
C0/Gamma(2), nem que sua imagem total seja V4. A ação de
Gamma(2) inteira permanece aberta. Também não se classificou
a conjugação pelo núcleo integral completo K ou por todo
Aut(N_v). Os modelos auxiliares não foram identificados com
a colagem topológica original C15; Wh(C15) permanece em aberto.

Diário: diario_de_pesquisa/etapa-583cz3ah7-792-c15-acao-residual-c0-secoes-s4-2027-01-01.md.

### 30.298 — AH.7.793-C15: trivialidade da ação de Gamma(2) nas oito órbitas

A AH.792 obteve, por amostragem integral, uma ação de C0 nas
oito órbitas de seções sob H, com imagem candidata V4. Nesta
etapa isolamos a parte congruencial Gamma(2)≤GL(2,Z).

Foram testados os quatro geradores padrão
\[
-I,\quad
\begin{pmatrix}1&2\\0&1\end{pmatrix},\quad
\begin{pmatrix}1&0\\2&1\end{pmatrix},\quad
\begin{pmatrix}-1&0\\0&1\end{pmatrix}.
\]
Em cada um dos 21 casos (M1, k=1,…,8; M2/M3, k=2,…,8),
cada gerador fixa individualmente as oito órbitas de H. Como
eles geram Gamma(2), a ação de Gamma(2) no conjunto de oito
classes é trivial. Assim, a ação de C0 nesse conjunto fatora
por C0/Gamma(2).

Combinando com a enumeração dos oito resíduos da AH.792, a
imagem residual é V4≅C2×C2, com núcleo de ordem 2:
\[
C_0/\Gamma(2)\cong C_2^3\longrightarrow V_4,
\qquad |\ker|=2.
\]

CI: run 53137462110 concluído com sucesso (job verify,
etapa Verify Gamma(2) action on section H-orbits).

**Escopo:** a conclusão refere-se à ação no conjunto das oito
órbitas de seções módulo H. Não classifica a ação de C0 sobre
cada seção individual, nem as classes de conjugação sob o núcleo
integral completo K ou todo Aut(N_v). A colagem topológica
original C15 não foi identificada com M1–M3; Wh(C15) permanece
em aberto.

Diário: diario_de_pesquisa/etapa-583cz3ah7-793-c15-acao-gamma2-orbitas-secoes-s4-2027-01-01.md.

### 30.299 — AH.7.794-C15: duas órbitas livres de V4 nas classes de seções

A ação residual identificada nas AH.792–AH.793 é
V4≅C2×C2 sobre o conjunto das oito órbitas de seções sob H.
A AH.794 calcula a decomposição desse conjunto sob V4:
\[
8=4+4.
\]
Há exatamente duas órbitas, cada uma com quatro elementos.
As três permutações não triviais são involuções sem pontos fixos
e comutam. Portanto, V4 age livremente e cada uma das duas
órbitas é um torsor para V4.

Na rotulagem do verificador, as quatro permutações são
\[
\begin{aligned}
&(),\\
&(0\ 2)(1\ 3)(4\ 6)(5\ 7),\\
&(0\ 5)(1\ 4)(2\ 7)(3\ 6),\\
&(0\ 7)(1\ 6)(2\ 5)(3\ 4).
\end{aligned}
\]
A CI 53137692349 concluiu com sucesso e verificou o padrão
em M1, k=1,…,8 e M2/M3, k=2,…,8.

Como AH.793 demonstrou que Gamma(2) age trivialmente nas oito
classes módulo H, e a imagem de C0/Gamma(2) é V4, as oito
classes módulo H se agrupam em exatamente duas órbitas sob C0.
Equivalentemente, no conjunto de seções da apresentação de S4,
há exatamente duas classes de conjugação pelo núcleo integral
K=H×C0 nos modelos auxiliares e parâmetros cobertos.

**Escopo:** isso não classifica a conjugação por todo Aut(N_v)
nem resolve a identificação do objeto topológico original C15
com M1–M3. Wh(C15) permanece em aberto.

Diário: diario_de_pesquisa/etapa-583cz3ah7-794-c15-orbitas-v4-classes-secoes-2027-01-01.md.

### 30.300 — AH.7.795-C15: ação de todo Aut(N) nas duas classes

A AH.794 encontrou duas classes de seções sob conjugação pelo
núcleo K=H×C0. Nesta etapa foi calculada a ação do quociente
G=Aut(N)/K≅S4 sobre essas duas classes.

Para g∈G e um levantamento a_g∈Aut(N), a seção é transformada por
\[
s^{a_g}(h)=a_g\,s(g^{-1}hg)\,a_g^{-1}.
\]
A pré-composição pela conjugação interna é essencial: ela
mantém a projeção da seção transformada igual à identidade em G.

Para cada um dos 24 elementos de G, um levantamento integral
explícito foi construído. Em todos os 21 casos (M1, k=1,…,8;
M2/M3, k=2,…,8), as duas classes sob K permaneceram
individualmente fixas. Portanto, a ação de Aut(N) no conjunto
das duas classes é trivial: elas continuam distintas mesmo
sob conjugação pelo grupo completo de automorfismos das
apresentações auxiliares.

CI: run 53138208326 concluído com sucesso (job verify,
etapa Verify full Aut action on two K-orbits).

**Escopo:** cobre somente os casos G≅S4 enumerados. M2/M3,
k=1, com G≅D8, não foram incluídos e exigem análise própria.
O resultado não identifica as apresentações auxiliares com a
colagem topológica original C15, nem resolve Wh(C15) ou a
cisão da extensão topológica original.

Diário: diario_de_pesquisa/etapa-583cz3ah7-795-c15-acao-aut-completo-classes-secoes-2027-01-01.md.

### 30.301.a — AH.7.796-C15: busca limitada de seções D8 — primeiro registro dos casos M2/M3, k=1

Os casos M2/M3, k=1, têm quociente finito D8 e não foram
incluídos na classificação S4 das AH.790–AH.795. Nesta etapa
foram escolhidos geradores r,s com r⁴=s²=1 e srs=r⁻¹.
A condição de seção para levantamentos R,S é
\[
R^4=S^2=1,\qquad SRSR=1.
\]

A busca considerou matrizes U∈GL(2,Z) com entradas em [-2,2],
todos os resíduos admissíveis e os 64 parâmetros de H. Em cada
modelo foram encontrados 256 levantamentos de r com R⁴=1,
64 levantamentos de s com S²=1 e 1024 pares que satisfazem
as relações de D8. Esses pares formam 32 órbitas observadas
sob H, todas de tamanho 32 (estabilizador de ordem 2).

CI: run 53138938435 concluído com sucesso nos dois modelos.

**Limite:** esta é uma busca integral finita, não uma
classificação exaustiva de todas as seções. Matrizes U fora
de [-2,2] não foram consideradas. A ação de C0=Gamma(2) nas
32 órbitas observadas e a ação de todo Aut(N) continuam
pendentes. Não se transfere o resultado à colagem topológica
original C15.

Diário: diario_de_pesquisa/etapa-583cz3ah7-796-c15-secoes-d8-conjugacao-h-2027-01-01.md.

### 30.301.b — AH.7.796-C15: consolidação da busca D8 limitada — contagens e ressalva de exaustividade

Nos casos M2/M3, k=1, o quociente finito é D8, não S4.
Foram escolhidos geradores r,s com ordens 4 e 2 e relação
srs=r⁻¹. A busca integral limitada a matrizes U∈GL(2,Z)
com entradas em [-2,2] encontrou, em cada modelo:
256 levantamentos R com R⁴=1, 64 levantamentos S com S²=1
e 1024 pares que satisfazem SRSR=1. Esses pares se repartem
em 32 órbitas sob H, todas de tamanho 32.

CI 53139003975 concluída com sucesso, job verify. A execução
anterior 53138938435 também foi concluída com sucesso.

**Ressalva decisiva:** como a busca de U foi limitada a
[-2,2], as contagens 1024 e 32 não são classificações
exaustivas de todas as seções integrais. Matrizes fora dessa
faixa podem gerar seções ou classes adicionais. O resultado
é uma classificação da busca limitada, não do conjunto total.

Próximo passo: testar a estabilidade das 32 órbitas observadas
sob os geradores de C0=Gamma(2), acompanhando se a conjugação
permanece dentro da amostra; depois buscar uma parametrização
integral exaustiva.

Diário: diario_de_pesquisa/etapa-583cz3ah7-796-c15-secoes-d8-conjugacao-h-2027-01-01.md.

### 30.302.a — AH.7.797-C15: teste dos geradores de Gamma(2) — contagens de permanência na amostra

A AH.796 produziu uma amostra de 32 órbitas sob H nos casos
M2/M3, k=1, usando levantamentos com entradas |U_ij|≤2.
Nesta etapa testamos quatro geradores padrão de Gamma(2)
sobre representantes das 32 órbitas.

Em ambos os modelos, os números de imagens que permanecem
dentro da amostra, dentre 32, foram:
\[
-I:32,\quad
\begin{pmatrix}1&2\\0&1\end{pmatrix}:16,\quad
\begin{pmatrix}1&0\\2&1\end{pmatrix}:0,\quad
\begin{pmatrix}-1&0\\0&1\end{pmatrix}:32.
\]
Logo, a amostra finita da AH.796 não é invariante sob
Gamma(2). A CI 53139246898 concluiu com sucesso e verificou
os quatro geradores em M2 e M3.

A saída da amostra não demonstra a existência de classes
integrais novas: as imagens podem ser equivalentes às seções
amostradas por transformações H não capturadas na lista, ou
podem representar classes adicionais. O que fica demonstrado
é que a busca limitada não pode sustentar uma classificação
exaustiva nem uma ação fechada sobre suas 32 órbitas.

Próximo passo: substituir a busca limitada por uma
parametrização integral exaustiva ou por invariantes que
classifiquem as órbitas sem limitar arbitrariamente as entradas
de U. A cisão integral e Wh(C15) permanecem em aberto.

Diário: diario_de_pesquisa/etapa-583cz3ah7-797-c15-gamma2-secoes-d8-amostra-2027-01-01.md.

### 30.302.b — AH.7.797-C15: conclusão metodológica — a amostra D8 não é invariante por Gamma(2)

A AH.796 encontrou 32 órbitas sob H em cada um dos modelos
M2/M3, k=1, usando matrizes integrais U com entradas em [-2,2].
Nesta etapa, a ação dos quatro geradores padrão de Gamma(2)
foi calculada sobre essas 32 órbitas.

Em ambos os modelos:
- -I preserva as 32 órbitas enumeradas;
- o gerador superior [[1,2],[0,1]] mantém 16 imagens dentro
  da busca e envia 16 para fora;
- o gerador inferior [[1,0],[2,1]] envia as 32 imagens para
  fora da busca;
- diag(-1,1) preserva as 32 órbitas enumeradas.

CI: run 53139365441 concluído com sucesso. A conclusão não é
uma classificação da ação total de Gamma(2): a busca limitada
não é invariante e, portanto, não contém todas as imagens
necessárias para calcular as órbitas integrais.

A próxima tarefa é parametrizar as soluções integrais para
levantamentos D8 ou construir um fecho adaptativo sob Gamma(2).
Até lá, as 32 órbitas da AH.796 são somente órbitas da busca
finita, não classes globais de seções.

**Escopo:** modelos auxiliares M2/M3, k=1. Não há conclusão
sobre a colagem topológica original C15 nem sobre Wh(C15).

Diário: diario_de_pesquisa/etapa-583cz3ah7-797-c15-acao-gamma2-secoes-d8-2027-01-01.md.

### 30.303 — AH.7.798-C15: parametrização dos levantamentos individuais D8

Nos casos M2/M3, k=1, os geradores r (ordem 4) e s
(ordem 2) do quociente D8 têm dados centrais residuais únicos
módulo 2. Na base integral adotada, ambos têm
\[
U\equiv\begin{pmatrix}1&0\\1&1\end{pmatrix}\pmod 2,\qquad F=0.
\]
O bloco B depende do modelo e do gerador: M2 tem B_r igual
à mesma matriz unipotente e B_s=I; M3 tem B_r igual à troca
das coordenadas e B_s=I.

Consequentemente, cada levantamento individual é parametrizado
por uma matriz U∈GL(2,Z) nessa classe de congruência e por
τ∈F₂⁶, os seis twists centrais. A classe de congruência é um
coset de Gamma(2), não Gamma(2) em si. A fórmula de levantamento
integral verifica as relações de quadrado e comutador para
qualquer U nessa classe.

A CI 53139932105 testou, para cada gerador e modelo, 1024
instâncias (16 matrizes U na janela |Uij|≤2 e 64 twists).
Essa amostragem valida a implementação, enquanto a
parametrização geral vem da unicidade dos dados residuais
módulo 2 e da fórmula exata de levantamento.

Ainda falta resolver simultaneamente os parâmetros de R e S
sob R⁴=S²=(SR)²=1. A parametrização dos levantamentos
individuais não classifica todas as seções e não decide a
cisão da extensão integral.

**Escopo:** modelos auxiliares M2/M3, k=1; sem identificação
com a colagem topológica original C15 e sem determinação
de Wh(C15).

Diário: diario_de_pesquisa/etapa-583cz3ah7-798-c15-parametrizacao-levantamentos-integrais-d8-2027-01-01.md.

### 30.304 — AH.7.799-C15: equações acopladas das seções D8

Nos casos M2/M3, k=1, foram combinados os levantamentos
individuais dos geradores r,s e impostas as relações
\[
R^4=1,\qquad S^2=1,\qquad SRSR=1.
\]
A última condição equivale a SRS=R⁻¹ quando S²=1.

Na janela integral |U_ij|≤2, o verificador encontrou em cada
modelo 256 levantamentos R com R⁴=1, 64 levantamentos S com
S²=1 e 1024 pares que satisfazem também a relação acoplada.
Portanto, 1024 seções foram verificadas em cada modelo dentro
da janela pesquisada.

CI: run 53140327813 concluído com sucesso, job verify e etapa
Verify coupled D8 section equations.

**Limite:** os cosets integrais de AH.798 são infinitos. A
busca finita não prova que todos os pares integrais sejam
representados na janela |U_ij|≤2. Assim, 1024 não é uma
contagem global de seções e não decide a cisão da extensão.
Wh(C15) permanece em aberto; não há identificação dos modelos
auxiliares com a colagem topológica original.

Diário: diario_de_pesquisa/etapa-583cz3ah7-799-c15-equacoes-acopladas-secoes-d8-2027-01-01.md.

### 30.305 — AH.7.800-C15: classificação das involuções no bloco central livre

A relação D8 SRSR=1, projetada no bloco livre dos
levantamentos integrais, é
\[
(U_sU_r)^2=I.
\]
Como U_r≡U_s≡T (mod 2), com
T=[[1,0],[1,1]], o produto X=U_sU_r satisfaz
X≡I (mod 2). A condição necessária e suficiente no bloco
livre é, portanto, X∈GL(2,Z), X²=I e X≡I (mod 2).
Reciprocamente, para qualquer U_r≡T e qualquer X assim,
U_s=XU_r⁻¹ também pertence ao coset T e satisfaz a relação.

As involuções são exatamente X=I, X=−I, ou as reflexões
\[
X=\begin{pmatrix}a&b\\c&-a\end{pmatrix},
\quad a\text{ ímpar},\ b,c\text{ pares},\ a^2+bc=1.
\]
Logo, existem infinitas reflexões integrais admissíveis; não
é correto reduzir o produto U_sU_r apenas a ±I.

Exemplo fora da janela |U_ij|≤2 da AH.796:
\[
X=\begin{pmatrix}3&2\\-4&-3\end{pmatrix},\quad
U_r=\begin{pmatrix}1&0\\1&1\end{pmatrix},\quad
U_s=\begin{pmatrix}1&2\\-1&-3\end{pmatrix}.
\]
Temos U_r,U_s≡T (mod 2) e (U_sU_r)²=I.

CI: run 53140688176 concluído com sucesso. Foram enumeradas
244 matrizes de Γ(2) na janela [-8,8], 60 involuções e
2400 pares reconstruídos pela fórmula U_s=XU_r⁻¹.

**Limite:** a classificação do bloco livre não resolve as
equações nos blocos B,F nem nos twists τ∈F₂⁶. Não classifica
todas as seções D8 e não decide a cisão da extensão integral.
Wh(C15) permanece em aberto.

Diário: diario_de_pesquisa/etapa-583cz3ah7-800-c15-reducao-involucao-bloco-centro-livre-d8-2027-01-01.md.

### 30.306 — AH.7.801-C15: obstrução dos twists para X=I

Fixamos os blocos livres U_r=U_s=T, com
T=[[1,0],[1,1]], logo X=U_sU_r=I. Para cada um dos modelos
M2/M3, k=1, foram construídos os 64 levantamentos de r e os
64 de s, variando os twists τ_r,τ_s∈F₂⁶. A enumeração exata
dos 4096 pares não encontrou nenhum que satisfaça SRSR=1.

Assim, na fibra específica U_r=U_s=T, a relação completa
não pode ser reparada por twists centrais. CI: run 53141033606
concluído com sucesso.

**Limite:** isso não é uma obstrução global à existência de
seções. Outras involuções X=U_sU_r e outros valores de U_r
permanecem possíveis. A etapa seguinte testa uma reflexão
integral explícita identificada em AH.800.

Diário: diario_de_pesquisa/etapa-583cz3ah7-801-c15-restricoes-torcoes-centrais-d8-2027-01-01.md.

### 30.307 — AH.7.802-C15: fibra afim de twists sobre uma reflexão integral

Foi testada a reflexão
\[
X=\begin{pmatrix}3&2\\-4&-3\end{pmatrix},\quad
U_r=\begin{pmatrix}1&0\\1&1\end{pmatrix},\quad
U_s=\begin{pmatrix}1&2\\-1&-3\end{pmatrix},
\]
com U_sU_r=X. Para cada modelo M2/M3, k=1, foram
enumerados os 4096 pares de twists centrais
(τ_r,τ_s)∈F₂¹² e testada a relação SRSR=1.

Em ambos os modelos há exatamente 512 pares válidos. O
conjunto é um subespaço afim de dimensão 9 em F₂¹².
As origens afins são distintas nas coordenadas usadas:
M2 tem origem (0,0,0,0,0,0,0,0,0,1,0,0), enquanto M3
tem origem zero. O verificador também calculou bases de
nove vetores para os subespaços de diferenças; as bases
não coincidem coordenada a coordenada.

CI: run 53141364070 concluído com sucesso.

**Interpretação:** a reflexão da AH.800 admite completamento
por twists, ao contrário da fibra X=I da AH.801. Isso
produz seções explícitas nos grupos auxiliares para esta
escolha particular de blocos livres.

**Limite:** não foram classificadas todas as reflexões,
todos os U_r nem todas as seções integrais. Não há decisão
sobre a cisão global da extensão associada à colagem original.
Wh(C15) permanece em aberto.

Diário: diario_de_pesquisa/etapa-583cz3ah7-802-c15-reflexao-obstrucao-torcoes-d8-2027-01-01.md.

### 30.308 — AH.7.803-C15: comparação das fibras afins de twists M2/M3

Para a reflexão e U_r fixados em AH.802, os conjuntos
de twists válidos A₂,A₃⊂F₂¹² têm 512 elementos cada,
dimensão afim 9, mas direções distintas. A soma das direções
tem dimensão 12, portanto V₂+V₃=F₂¹². A interseção afim
tem 64=2⁶ elementos e dimensão 6. Em cada modelo, as
projeções das direções sobre τ_r e τ_s têm dimensão 6,
isto é, são sobrejetivas em cada fator F₂⁶.

As origens afins são diferentes: M2 tem
(0,0,0,0,0,0,0,0,0,1,0,0), e M3 tem origem zero.
Assim, igualdade de cardinalidade não significa igualdade
das fibras, nem equivalência coordenada imediata.

CI: run 53141627443 concluído com sucesso.

**Limite:** o resultado vale apenas para a reflexão e U_r
particulares de AH.802. Não classifica as demais fibras,
todas as seções integrais ou a cisão global. Wh(C15)
permanece em aberto.

Diário: diario_de_pesquisa/etapa-583cz3ah7-803-c15-comparacao-fibras-afins-torcoes-m2-m3-2027-01-01.md.

### 30.309 — AH.7.804-C15: interseção afim comum explícita

A interseção A₂∩A₃ das fibras da AH.802 é o coset
c+W⊂F₂¹², onde, na ordem x=(τ_r,τ_s),
\[
c=(0,0,0,1,0,0,\;0,1,0,0,0,1),\qquad \dim W=6.
\]
Uma base de W é:
\[
\begin{aligned}
&(0,0,0,0,0,0,1,0,0,1,0,0),\\
&(0,0,0,0,0,1,0,0,0,0,0,1),\\
&(0,0,0,0,1,0,0,0,0,0,1,0),\\
&(0,0,1,0,0,0,0,1,1,1,0,1),\\
&(0,1,0,1,0,0,0,1,0,1,0,1),\\
&(1,0,0,1,0,0,0,0,0,0,1,0).
\end{aligned}
\]
A interseção também é descrita pelas seis equações
independentes sobre F₂:
\[
\begin{aligned}
x_1+x_2+x_4&=1,&x_2+x_3+x_8&=1,\\
x_3+x_9&=0,&x_2+x_3+x_7+x_{10}&=0,\\
x_1+x_5+x_{11}&=0,&x_2+x_3+x_6+x_{12}&=1.
\end{aligned}
\]
Logo, tem exatamente 2⁶=64 pontos. CI: run 53141878404
concluído com sucesso; base, anulador e igualdade c+W=A₂∩A₃
foram verificados.

**Limite:** essas coordenadas dependem da convenção de
levantamentos de AH.802 e do ordenamento (τ_r,τ_s). O
resultado não é uma classificação canônica das fibras em
geral, nem decide a cisão integral. Wh(C15) permanece aberto.

Diário: diario_de_pesquisa/etapa-583cz3ah7-804-c15-intersecao-afim-comum-torcoes-m2-m3-2027-01-01.md.

### 30.310 — AH.7.805-C15: equivalência afim abstrata das fibras

Foram construídas F,G∈GL(6,F₂) tais que
(F×G)(V₂)=V₃. Os núcleos das projeções laterais têm
dimensão 3 nos dois modelos. As translações afins são
δ_r=(0,0,0,0,0,0) e δ_s=(0,0,1,0,0,1), de modo que
\[
(\tau_r,\tau_s)\longmapsto
(F\tau_r+\delta_r,\;G\tau_s+\delta_s)
\]
envia exatamente a fibra A₂ sobre A₃.

CI: run 53142206795 concluído com sucesso. Portanto, a
diferença coordenada entre as fibras da AH.803 desaparece
sob mudanças independentes arbitrárias GL(6,F₂) nos dois
blocos de twists.

**Limite essencial:** não se demonstrou que F,G sejam
induzidas por mudanças admissíveis de geradores ou por
automorfismos dos grupos. A equivalência é apenas afim
abstrata no espaço de parâmetros da fibra específica de
AH.802; não implica equivalência topológica, não classifica
outras fibras e não decide a cisão integral. Wh(C15)
permanece em aberto.

Diário: diario_de_pesquisa/etapa-583cz3ah7-805-c15-equivalencia-afim-coordenadas-torcoes-2027-01-01.md.

### 30.311 — AH.7.806-C15: teste da ação admissível em Hom(V,T)

Identificamos cada bloco de seis twists com
H=Hom(V,T)≅M₂×₃(F₂). A ação estrutural de um par
(A,B)∈Isom(β) é φ↦BφA⁻¹; a imagem tem 24 elementos.
Os mapas F,G da equivalência abstrata AH.805 não pertencem
a essa imagem. Além disso, testando independentemente
todas as 24 ações em cada fator, nenhum dos 576 pares
leva a fibra afim A₂ exatamente à fibra A₃.

CI: run 53142626535 concluído com sucesso; foram verificados
os 24 mapas e os 576 pares admissíveis.

**Interpretação:** a equivalência afim abstrata de AH.805
não decorre da ação natural de Isom(β) sobre Hom(V,T), nem
mesmo com escolhas independentes para os dois fatores.

**Limite:** a análise cobre somente essa imagem finita
da ação. Não classifica todas as automorfias integrais
dos normalizadores nem transformações estruturais mais
amplas. Não prova inexistência de qualquer equivalência
admissível, não decide a cisão integral e não estabelece
equivalência topológica. Wh(C15) permanece em aberto.

Diário: diario_de_pesquisa/etapa-583cz3ah7-806-c15-acao-admissivel-torcoes-hom-v-t-2027-01-01.md.

### 30.312 — AH.7.807-C15: ação de C0 sobre o módulo de twists

Para os modelos M1–M3 e k=1,…,8, a CI reconstruiu
C0 mod 2. Quando dim W=1, o resíduo tem 8 elementos;
quando dim W=2, é trivial. Em todos os 24 casos, os
64 elementos de H=Hom(V,T)≅F₂⁶ ficam fixos, pois C0
age identicamente em V e T:
\[
(c\cdot\phi)(v)=c_T\phi(c_V^{-1}v)=\phi(v).
\]
CI: run 53142937358 concluído com sucesso.

Assim, C0 não introduz novas transformações lineares no
módulo de twists H. A obstrução da AH.806 para a ação
natural em H não é removida pela componente C0 do núcleo.

**Limite:** isso não calcula a conjugação de C0 sobre
levantamentos escolhidos de elementos do quociente G nem
sobre seções completas. A cisão integral permanece sem
decisão; não há conclusão topológica sobre a colagem
original e Wh(C15) continua em aberto.

Diário: diario_de_pesquisa/etapa-583cz3ah7-807-c15-acao-c0-trivial-torcoes-2027-01-01.md.

### 30.313 — AH.7.808-C15: conjugação de C0 sobre seções D8

Nos casos M2/M3, k=1, C0=Γ(2). Foram enumeradas
20 matrizes unimodulares U≡I (mod 2), com entradas em
[-2,2], e 1024 pares de levantamentos D8 por modelo.
Para cada combinação, a conjugação por c_U produziu
levantamentos que satisfazem exatamente
r'^4=s'^2=1 e s'r's'=r'⁻¹.

CI: run 53143369645 concluído com sucesso para M2 e M3.
A primeira versão tentou impor fechamento dentro da caixa
finita |U_ij|≤2 e falhou: a conjugação pode sair dessa
caixa. A verificação corrigida testa as relações de D8,
sem inferir fechamento da enumeração limitada.

**Limite:** foram testadas apenas 20 matrizes de Γ(2);
não há classificação de órbitas sob todo C0, nem prova
de completude da busca de seções, nem decisão sobre a
cisão integral. Wh(C15) permanece em aberto.

Diário: diario_de_pesquisa/etapa-583cz3ah7-808-c15-conjugacao-c0-secoes-d8-2027-01-01.md.

### 30.314 — AH.7.809-C15: invariantes de conjugação no centro livre

Para cada seção D8 enumerada, extraíram-se as matrizes
2×2 induzidas no quociente livre do centro. A conjugação
por c_U transforma U_g em U_0U_gU_0⁻¹; portanto traço,
determinante e polinômio característico são invariantes.
Nos casos M2/M3, k=1, a coleção de 1024 seções apresenta
duas assinaturas emparelhadas
(tr U_r, det U_r, tr U_s, det U_s), cada uma com
multiplicidade 512. Foram testados 20 conjugadores de Γ(2).

CI: run 53143775514 concluído com sucesso. A verificação
confirma a invariância para todos os conjugadores amostrados.

**Limite:** duas assinaturas não significam necessariamente
duas órbitas; invariantes iguais podem não distinguir
conjugação. A amostra de Γ(2) é finita e a busca de seções
é delimitada. A cisão integral permanece sem decisão e
Wh(C15) continua em aberto.

Diário: diario_de_pesquisa/etapa-583cz3ah7-809-c15-invariantes-conjugacao-centro-livre-2027-01-01.md.

### 30.315 — AH.7.810-C15: invariantes conjuntos no centro livre

Para cada seção D8 enumerada em M2/M3, k=1, foi calculada
a assinatura conjunta de nove invariantes de palavras em
(U_r,U_s): traços e determinantes individuais, traços dos
produtos U_rU_s e U_sU_r, traço e determinante do
comutador e traço da diferença dos produtos. Em cada modelo,
as 1024 seções se dividem em três assinaturas, com
multiplicidades 256, 256 e 512:
\[
(0,-1,0,-1,-2,-2,2,1,0),\quad
(0,-1,0,-1,2,2,2,1,0),\quad
(0,1,0,-1,0,0,-2,1,0).
\]
A CI 53144047382 confirmou a invariância sob os 20
conjugadores Γ(2) amostrados.

**Limite:** a assinatura finita não é completa para
conjugação simultânea em GL(2,Z); três assinaturas não
significam necessariamente três órbitas. A busca permanece
delimitada e não decide a cisão integral nem Wh(C15).

Diário: diario_de_pesquisa/etapa-583cz3ah7-810-c15-invariantes-conjuntos-centro-livre-2027-01-01.md.

### 30.316 — AH.7.811-C15: tipos espectrais no centro livre

A classificação exata por determinante e discriminante das
matrizes (U_r,U_s) nas 1024 seções enumeradas de M2/M3,
k=1, produziu em ambos os modelos dois padrões:
512 pares (elíptica, reflexão) e 512 pares
(reflexão, reflexão). Não apareceram casos parabólicos
ou hiperbólicos na coleção. CI 53144499659 aprovada,
com 2048 pares classificados.

A classificação espectral real reduz as três assinaturas
conjuntas da AH.810 a dois padrões. Ela não é completa
para conjugação simultânea integral por Γ(2), e não
classifica as órbitas. A cisão integral continua sem
decisão; Wh(C15) permanece em aberto.

Diário: diario_de_pesquisa/etapa-583cz3ah7-811-c15-tipos-espectrais-centro-livre-2027-01-01.md.

### 30.317 — AH.7.812-C15: centralizadores simultâneos

Para cada par (U_r,U_s) das 1024 seções enumeradas em
M2/M3, k=1, calculou-se exatamente sobre Q a dimensão do
espaço de matrizes que comutam simultaneamente com U_r e
U_s. Nas três assinaturas conjuntas da AH.810, as dimensões
são, respectivamente, 2, 2 e 1, com multiplicidades
256, 256 e 512. Entre os 20 elementos de Γ(2) amostrados,
somente I e −I centralizam simultaneamente cada par.

CI 53144866335 aprovada. Para a terceira assinatura,
dimensão racional 1 implica centralizador em GL(2,Z)
igual a {±I}. Nas duas primeiras, dimensão racional 2
requer análise diofantina das unidades da ordem quadrática
associada; não se conclui o centralizador integral completo.

**Limite:** os 20 conjugadores são apenas uma amostra.
A busca de seções permanece delimitada; a cisão integral
não foi decidida e Wh(C15) permanece em aberto.

Diário: diario_de_pesquisa/etapa-583cz3ah7-812-c15-centralizadores-simultaneos-2027-01-01.md.

### 30.318 — AH.7.813-C15: centralizadores integrais das classes de reflexão

Nas duas assinaturas da AH.812 com dimensão racional 2,
todas as matrizes enumeradas em M2/M3, k=1, satisfazem
A²=B²=I, tr(A)=tr(B)=0, det(A)=det(B)=−1 e B=±A.
Assim, o centralizador simultâneo em GL(2,Z) é exatamente
{±I,±A}. Com efeito, A preserva dois reticulados próprios
primitivos de posto 1, ker(A−I)∩Z² e ker(A+I)∩Z²; todo
automorfismo integral que comuta com A age por ±1 em cada
um. Na terceira assinatura, a dimensão racional 1 dá
centralizador integral {±I}.

CI 53145306172 aprovada para os 2048 pares enumerados.
A classificação é idêntica em M2 e M3.

**Limite:** o resultado classifica centralizadores dos
pares enumerados, não as órbitas sob todo Γ(2), nem a
estrutura integral completa de Aut(N_v). A cisão integral
permanece sem decisão e Wh(C15) continua em aberto.

Diário: diario_de_pesquisa/etapa-583cz3ah7-813-c15-centralizadores-integrais-reflexoes-2027-01-01.md.

### 30.319 — AH.7.814-C15: estabilizadores dos pares sob Γ(2)

Para todas as 1024 seções enumeradas em cada modelo M2/M3,
k=1, o centralizador integral do par no quociente livre
do centro intersecta Γ(2) exatamente em {I,−I}. Nas duas
classes com centralizador integral {±I,±A}, a matriz A
não é congruente à identidade módulo 2; portanto ±A não
pertencem a Γ(2). Na terceira classe o centralizador
integral já é {±I}.

CI 53145882683 aprovada para os 2048 pares. Assim, a
ação de Γ(2) sobre cada par enumerado tem estabilizador
exatamente {±I}.

**Limite:** isso não classifica as órbitas de Γ(2) nem o
estabilizador da seção D8 completa sob Aut(N_v). Não
decide a cisão integral; Wh(C15) permanece em aberto.

Diário: diario_de_pesquisa/etapa-583cz3ah7-814-c15-estabilizadores-gamma2-pares-2027-01-01.md.

### 30.320 — AH.7.815-C15: órbitas de congruência para Γ(2) — versão corrigida

A primeira versão considerava somente a componente de
determinante +1 e omitia a componente de determinante −1
de Γ(2)⊂GL(2,Z). A auditoria incluiu diag(−1,1), além
de −I, E12(2) e E21(2), gerando a imagem completa nos
módulos considerados.

As imagens de Γ(2) têm ordem 16 módulo 4 e 128 módulo 8.
Em cada modelo M2/M3, k=1, os 16 pares ordenados distintos
são divididos em 4 órbitas modulares de tamanho 4 nos
dois níveis. CI 53146889088 aprovada.

Órbitas modulares distintas impedem conjugação integral
por Γ(2), dando pelo menos 4 classes integrais distintas
na coleção de 16 pares. Pares no mesmo bloco modular não
estão provados conjugados integralmente; o número de
órbitas integrais está entre 4 e 16.

**Limite:** resultado restrito aos 16 pares distintos
enumerados em M2/M3, k=1. Não classifica todas as seções
nem resolve a cisão integral. Wh(C15) permanece em aberto.

Diário: diario_de_pesquisa/etapa-583cz3ah7-815-c15-orbitas-congruencia-gamma2-2027-01-01.md.

### 30.321 — AH.7.816-C15: níveis de congruência 16 e 32 — versão corrigida

Com a componente de determinante −1 incluída, as imagens
de Γ(2) têm ordem 1024 módulo 16 e 8192 módulo 32. Para
os 16 pares distintos de M2/M3, k=1, a partição modular
é de 4 órbitas de tamanho 4 nos dois níveis, coincidindo
com os resultados corrigidos dos módulos 4 e 8.
CI 53146988637 aprovada.

Há, portanto, pelo menos 4 classes de conjugação integral
por Γ(2) na coleção enumerada. A coincidência nos quatro
níveis não prova estabilização em todos os níveis nem
conjugação integral entre pares no mesmo bloco modular.

**Limite:** resultado restrito aos 16 pares distintos
enumerados em M2/M3, k=1. Não classifica todas as órbitas,
não decide a cisão integral e não determina Wh(C15).

Diário: diario_de_pesquisa/etapa-583cz3ah7-816-c15-niveis-congruencia-superiores-gamma2-2027-01-01.md.

### 30.322 — AH.7.817-C15: conjugação integral na coleção finita

Foram enumeradas 244 matrizes X∈GL(2,Z), com entradas
em [-8,8] e X≡I (mod 2), e testada a conjugação
simultânea exata dos pares (A,B). Em M2 e M3, os 16
pares distintos se agrupam em quatro componentes de
quatro elementos; cada conexão dentro de um componente
tem testemunha integral explícita X.

A AH.815 corrigida distingue os quatro blocos por órbitas
modulares distintas módulo 4. Portanto, os quatro pares
de cada bloco são integralmente conjugados entre si,
enquanto pares de blocos diferentes não podem ser
conjugados por Γ(2). A coleção finita tem exatamente
quatro órbitas integrais em cada modelo.

CI 53147648524 aprovada. O limite da busca de entradas
[-8,8] não é usado para provar não conjugação entre
blocos; essa separação vem do invariante módulo 4.

**Limite:** classificação exata apenas dos 16 pares
distintos enumerados em M2/M3, k=1. Não classifica todas
as seções, todos os níveis ou Aut(N_v), não decide a
cisão integral e não determina Wh(C15).

Diário: diario_de_pesquisa/etapa-583cz3ah7-817-c15-conjugacao-integral-limitada-gamma2-2027-01-01.md.

### 30.323 — AH.7.818-C15: conjugação integral cruzada M2–M3

Na busca com 500 conjugadores X∈Γ(2), entradas em
[-12,12], foram encontradas 64 conjugações explícitas
entre os 16 pares de M2 e os 16 de M3. Cada par de um
modelo é conjugado a exatamente quatro pares do outro.
O grafo bipartido tem quatro componentes conexas, cada
uma com quatro pares de M2 e quatro de M3. Cada aresta
tem testemunha X unimodular, X≡I (mod 2).

CI 53148045662 aprovada. As quatro órbitas integrais
identificadas em M2 correspondem uma a uma às quatro
órbitas de M3 no conjunto enumerado. Isso estabelece
conjugação cruzada dos pares de matrizes, não equivalência
dos grupos N_v completos nem identificação com a colagem
topológica original.

**Limite:** resultado restrito aos 16 pares enumerados
por modelo, k=1. Não decide a cisão integral e não
determina Wh(C15).

Diário: diario_de_pesquisa/etapa-583cz3ah7-818-c15-conjugacao-cruzada-m2-m3-2027-01-01.md.

### 30.324 — AH.7.819-C15: levantamentos cruzados dos dados quadráticos

Foram encontradas transformações centrais C(t,f)=(Bt+Ff,Uf)
compatíveis com os dados quadráticos q de M2 e M3. Em k=1,
há 8 mapas compatíveis e 8 isometrias distintas (A,B);
em k=2 e k=3, há 192 mapas compatíveis para 24 isometrias
distintas em cada nível. Para cada mapa, o cochain h foi
construído a partir de Δ(u,v), e a identidade de cociclo
foi verificada nos 64 pares de F₂³×F₂³. A invertibilidade
de A e C garante bijetividade; portanto, os mapas são
isomorfismos explícitos dos grupos finitos de classe dois
de ordem 128.

CI 53148739876 aprovada. Os dados quadráticos não obstruem
a equivalência finita M2→M3 nos níveis k=1,2,3.

**Limite:** isso não prova isomorfia integral dos
normalizadores N_v nem dos grupos completos; não decide
a cisão integral e não determina Wh(C15). Não identifica
os modelos codificados com a colagem original.

Diário: diario_de_pesquisa/etapa-583cz3ah7-819-c15-levantamentos-quadraticos-cruzados-2027-01-01.md.

### 30.325 — AH.7.820-C15: fibras dos levantamentos quadráticos

Para M2→M3, a aplicação que esquece a transformação
central (U,F) e conserva a isometria (A,B) tem fibras
uniformes: em k=1, 8 isometrias e exatamente 1 par (U,F)
compatível por isometria; em k=2 e k=3, 24 isometrias
e exatamente 8 pares (U,F) por isometria. Totais:
8, 192 e 192 mapas compatíveis, respectivamente.
Todas as transformações centrais são invertíveis em F₂⁴.

CI 53149127162 aprovada. A multiplicidade é uniforme
entre as isometrias em cada nível.

**Limite:** isso classifica as fibras finitas da condição
quadrática, mas não demonstra levantamento integral
para reticulados ou grupos N_v completos. Não decide
a cisão integral nem determina Wh(C15).

Diário: diario_de_pesquisa/etapa-583cz3ah7-820-c15-fibras-levantamentos-quadraticos-2027-01-01.md.

### 30.326 — AH.7.821-C15: auditoria do levantamento quadrático canônico e correção de escopo

A tentativa inicial AH.7.821 restringiu os levantamentos aos cochains quadráticos canônicos. Essa família não é suficientemente geral para decidir a existência de uma seção homomórfica, pois as correções admissíveis podem incluir termos lineares independentes. Portanto, a busca restrita não constitui obstrução à cisão nem prova de não existência de seção.

A análise completa foi retomada na AH.7.822, que formulou simultaneamente as correções lineares dos cochains e resolveu o sistema afim sobre \(\mathbb F_2\), verificando todas as relações das apresentações finitas. A AH.822, e não a tentativa restrita AH.821, sustenta a conclusão de cisão dos quocientes finitos examinados.

**Limite:** nada aqui implica cisão da extensão integral total. A identificação dos modelos auxiliares com a colagem original C15 e a determinação de \(Wh(C15)\) permanecem em aberto.

Diário: [AH.7.821-C15 — auditoria do levantamento quadrático canônico](../diario_de_pesquisa/etapa-583cz3ah7-821-c15-auditoria-levantamento-quadratico-canonico-2027-01-01.md). A conclusão corretiva e completa está documentada em AH.7.822.

### 30.327 — AH.7.822-C15: seção global nos quocientes finitos

Foi formulado um sistema afim sobre F₂ para as correções
lineares dos cochains dos dois geradores. Para cada par
de transformações centrais compatíveis, as 24 coordenadas
de L₁,L₂:F₂³→F₂⁴ foram tratadas simultaneamente. A
eliminação de Gauss encontrou soluções que satisfazem
todas as relações das apresentações:
- M2/M3, k=1: D8, r⁴=s²=1 e srs=r⁻¹;
- M2/M3, k=2,3: S4, s²=t³=(st)⁴=1.

CI 53151225976 aprovada. Portanto, as extensões finitas
de classe dois examinadas admitem seções homomórficas.
A AH.821 inicial, restrita aos cochains quadráticos
canônicos, é metodologicamente insuficiente e não é
utilizada para esta conclusão.

**Limite:** a cisão dos quocientes finitos não implica
cisão da extensão integral 1→K→Aut(N_v)→G→1. O núcleo
integral, incluindo Γ(2), ainda precisa ser tratado.
Não identifica os modelos auxiliares com a colagem
original C15 e não determina Wh(C15).

Diário: diario_de_pesquisa/etapa-583cz3ah7-822-c15-sistema-linear-secao-global-2027-01-01.md.

### 30.328 — AH.7.823-C15: seção integral do quociente residual

Foi construída uma seção integral explícita de
C₀→C₀/Γ(2). Quando dim(W)=1, escolha w≠0 gerador e
P∈GL(2,Z) com primeira coluna módulo 2 igual a w.
A matriz R=P[[1,1],[0,-1]]P⁻¹ satisfaz R²=I,
det(R)=-1 e reduz à involução não trivial que fixa w.
As quatro matrizes F com Fw=0, junto de U∈{I,R},
formam C₂³ e mapeiam bijetivamente no quociente residual.
Nos casos testados, P=((-1,-2),(0,-1)) e
R=((1,-3),(0,-1)).

Quando dim(W)=2 (M2/M3, k=1), C₀=Γ(2) e o quociente
residual é trivial.

CI 53151906362 e 53151901377 aprovadas.

**Limite:** esta seção cinde apenas C₀→C₀/Γ(2). Não
produz seção da extensão total
1→K→Aut(N_v)→G→1; a compatibilidade da ação de G sobre
Γ(2) e os levantamentos integrais de G permanecem abertos.
Não identifica os modelos com a colagem original C15
nem determina Wh(C15).

Diário: diario_de_pesquisa/etapa-583cz3ah7-823-c15-cisao-integral-quociente-residual-2027-01-01.md.

### 30.329 — AH.7.824-C15: errata das fibras de twists AH.802–AH.806

A auditoria das relações completas de D8 corrigiu a
interpretação das seções 30.307–30.311. Para a reflexão
X=[[3,2],[-4,-3]], U_r=T e U_s=XT⁻¹, em M2/M3, k=1,
os 4096 pares de twists haviam sido filtrados somente
pela relação SRSR=1. A AH.824 verificou separadamente
as ordens dos levantamentos e encontrou:

- levantamentos R com R⁴=1: zero nos dois modelos;
- levantamentos S com S²=1: zero nos dois modelos;
- pares que satisfazem apenas SRSR=1: 512 em cada modelo;
- seções D8 completas nessa fibra: zero em cada modelo.

Assim, os conjuntos afins e as comparações AH.803–AH.806
continuam corretos como cálculos sobre a equação isolada
SRSR=1, mas não podem ser interpretados como famílias
de seções D8. Ficam retiradas as afirmações anteriores
de que essa fibra específica produzia 512 seções ou
que a equivalência afim comparava famílias de seções.

A AH.799 permanece um resultado separado: sua busca
limitada |Uᵢⱼ|≤2 filtrou R⁴=1, S²=1 e SRSR=1 e encontrou
1024 seções explícitas por modelo. Isso prova existência
de seções nos modelos auxiliares M2/M3, k=1, mas não
classifica todas as seções nem remove o limite da busca
para a contagem total.

CI da auditoria: 53152377342 aprovada.

**Limite:** a errata não refuta a cisão da extensão auxiliar
D8, pois há testemunhas separadas na AH.799. Corrige
apenas a fibra particular AH.802 e as interpretações
dependentes AH.803–AH.806. Wh(C15) e a identificação
topológica com a colagem original permanecem em aberto.

Diário: diario_de_pesquisa/etapa-583cz3ah7-824-c15-auditoria-relacoes-d8-fibra-reflexao-2027-01-01.md.

### 30.330 — AH.7.825-C15: testemunhas integrais explícitas para D8

Foram extraídas testemunhas explícitas para os casos
M2/M3, k=1. Em M2:
\[
U_r=\begin{pmatrix}-1&-2\\1&1\end{pmatrix},\
\tau_r=(0,0,1,0,0,0),\quad
U_s=\begin{pmatrix}-1&0\\1&1\end{pmatrix},\
\tau_s=(0,0,1,0,0,0).
\]
Em M3, as mesmas matrizes U_r,U_s, com
\[
\tau_r=(0,0,0,1,0,0),\quad
\tau_s=(0,1,0,0,0,1).
\]
Em ambos os modelos, os levantamentos integrais
satisfazem exatamente R⁴=S²=SRSR=1. CI 53153103918
aprovada; job 164596544386 e etapa de verificação
concluídos com sucesso.

A AH.824 havia descartado apenas a fibra específica
AH.802, que não satisfazia as relações individuais.
As testemunhas desta etapa usam outros blocos livres,
portanto não há contradição.

**Síntese da cisão nos modelos auxiliares:** AH.790
construiu seções integrais S4 para M1, k=1,…,8 e
M2/M3, k=2,…,8; AH.825 constrói seções D8 para M2/M3,
k=1. Assim, a extensão integral de automorfismos cinde
em todos os modelos M1–M3 e níveis k=1,…,8 efetivamente
codificados e cobertos por esses verificadores.

**Limite:** isso não identifica os grupos auxiliares
com o grupo da colagem topológica original C15. Não
determina Wh(C15) nem resolve a classe de Whitehead
do problema topológico original. A contagem global de
todas as seções também permanece não classificada.

Diário: diario_de_pesquisa/etapa-583cz3ah7-825-c15-testemunhas-explicitas-secao-d8-2027-01-01.md.

### 30.331 — AH.7.826-C15: classificação das involuções em Γ(2)

Toda involução não central X∈GL(2,Z) com X≡I (mod 2)
é conjugada integralmente a D=diag(1,−1):
\[
X=PDP^{-1},\qquad P\in GL(2,\mathbb Z).
\]
Com efeito, se p,q são vetores primitivos nos autoespaços
+1 e −1, então X−I=−2qℓ, onde
ℓ(v)=det(p,v)/det(p,q). A congruência X≡I (mod 2)
implica qℓ integral; a primitividade de q dá ℓ integral,
e a primitividade de p força det(p,q)=±1.

Duas reflexões X(P₁),X(P₂) são conjugadas por Γ(2)
se e somente se P₁≡P₂ (mod 2). Assim há exatamente
seis classes não centrais, indexadas por GL(2,F₂), além
das classes centrais {I} e {−I}. O verificador examinou
186 involuções não centrais em [-20,20]^4 e recuperou
bases próprias unimodulares em todos os casos.

CI 53153712735 aprovada.

**Limite:** classifica as involuções de Γ(2), não as
soluções completas das equações D8 em cada classe.

Diário: diario_de_pesquisa/etapa-583cz3ah7-826-c15-classificacao-involucoes-gamma2-2027-01-01.md.

### 30.332 — AH.7.827-C15: a reflexão bem-sucedida e a malsucedida estão na mesma classe

Para a testemunha AH.825,
\[
X_{\rm good}=U_sU_r^{-1}
=\begin{pmatrix}-1&-2\\0&1\end{pmatrix},
\quad
P_{\rm good}=\begin{pmatrix}-1&1\\1&0\end{pmatrix}.
\]
Para a fibra fixa AH.802,
\[
X_{\rm bad}=\begin{pmatrix}3&2\\-4&-3\end{pmatrix},
\quad
P_{\rm bad}=\begin{pmatrix}1&1\\-1&-2\end{pmatrix}.
\]
As duas matrizes P são congruentes módulo 2. O conjugador
\[
G=P_{\rm good}P_{\rm bad}^{-1}
=\begin{pmatrix}-3&-2\\2&1\end{pmatrix}
\]
satisfaz det(G)=1, G≡I (mod 2) e
\[
GX_{\rm bad}G^{-1}=X_{\rm good}.
\]

Logo, as reflexões pertencem à mesma classe Γ(2).
A falha de AH.802 não é uma obstrução de classe: a seção
AH.825 pode ser transportada para X_bad, mas com U_r
conjugado diferente do valor fixo T usado na fibra AH.802.
A falha decorre da escolha específica de U_r, não da
classe de conjugação de X.

CI 53153952103 aprovada.

**Limite:** não se construiu uma seção com U_r=T na fibra
AH.802. As outras cinco classes de reflexão e a classificação
global das fibras D8 continuam por estudar.

Diário: diario_de_pesquisa/etapa-583cz3ah7-827-c15-classes-reflexao-testemunhas-d8-2027-01-01.md.

### 30.333 — AH.7.828-C15: transporte explícito da seção D8 à reflexão AH.802

A seção integral AH.825 foi conjugada pelo automorfismo
residual com bloco livre G⁻¹, onde
\[
G=\begin{pmatrix}-3&-2\\2&1\end{pmatrix},\qquad
G^{-1}=\begin{pmatrix}1&2\\-2&-3\end{pmatrix}.
\]
Para M2/M3, k=1, os blocos livres transportados são
\[
U'_r=\begin{pmatrix}-3&-2\\5&3\end{pmatrix},\qquad
U'_s=\begin{pmatrix}1&0\\-3&-1\end{pmatrix}.
\]
Ambos são congruentes ao T de AH.802 módulo 2, e
\[
U'_s(U'_r)^{-1}
=\begin{pmatrix}3&2\\-4&-3\end{pmatrix}
=X_{\rm bad}.
\]
As aplicações integrais conjugadas satisfazem exatamente
\[
(R')^4=(S')^2=S'R'S'R'=1.
\]
CI 53154462262 aprovada; job 164600825303.

Portanto, a reflexão X_bad admite uma seção D8 completa
com U'_r acima, mas não com a escolha fixa U_r=T
testada em AH.802. A falha da AH.802 é uma restrição
na escolha do bloco U_r, não uma obstrução da classe
Γ(2) da reflexão.

**Limite:** ainda não há seção com U_r=T, nem classificação
de todas as escolhas de U_r ou de todas as seções D8.
Resultado apenas nos modelos auxiliares M2/M3, k=1;
não identifica a colagem original C15 e não determina Wh(C15).

Diário: diario_de_pesquisa/etapa-583cz3ah7-828-c15-transporte-secao-d8-reflexao-ah802-2027-01-01.md.

### 30.334 — AH.7.827–828-C15: errata do produto de reflexão D8

Nas seções 30.331–30.332, o bloco de reflexão foi
calculado incorretamente como U_sU_r⁻¹. Para a
apresentação D8, a relação srs=r⁻¹ com s²=1 implica
\[
(s r)^2=1,
\]
portanto o produto correto é X=U_sU_r.

Com a correção, a testemunha AH.825 tem
\[
X_{\rm good}=U_sU_r
=\begin{pmatrix}1&2\\0&-1\end{pmatrix},
\quad
P_{\rm good}=\begin{pmatrix}1&1\\0&-1\end{pmatrix}.
\]
A fibra AH.802 tem
\[
X_{\rm bad}=\begin{pmatrix}3&2\\-4&-3\end{pmatrix},
\quad
P_{\rm bad}=\begin{pmatrix}1&1\\-1&-2\end{pmatrix}.
\]
As reduções P_good e P_bad módulo 2 são distintas.
O conjugador integral
\[
G=P_{\rm good}P_{\rm bad}^{-1}
=\begin{pmatrix}1&0\\1&1\end{pmatrix}
\]
leva X_bad a X_good, mas G não pertence a Γ(2).
Logo as reflexões são não conjugadas pelo núcleo residual
C₀=Γ(2), e a seção AH.825 não pode ser transportada
para a fibra AH.802 por esse núcleo.

As afirmações de 30.331–30.332 sobre mesma classe,
transporte residual e matrizes U′ ficam retiradas.
A CI corrigida AH.827 é 53154991059; a auditoria AH.828
é 53154999953. As CIs anteriores que usaram U_sU_r⁻¹
não são evidência para as conclusões corrigidas.

### 30.335 — AH.7.829-C15: distribuição corrigida das classes de reflexão

Usando X=U_sU_r, as 1024 seções da busca |Uᵢⱼ|≤2,
em cada modelo M2/M3, k=1, distribuem-se em quatro
classes com multiplicidade 256 cada:
\[
X=I,\quad X=-I,\quad
P\bmod2=\begin{pmatrix}1&1\\0&1\end{pmatrix},\quad
P\bmod2=\begin{pmatrix}1&1\\1&0\end{pmatrix}.
\]
As outras duas classes não aparecem na janela limitada.
A classe da testemunha AH.825 é a primeira reflexão;
a classe da fibra AH.802 é a segunda. CI 53154957771
aprovada.

**Limite:** a distribuição vale somente para as 1024
seções enumeradas na janela |Uᵢⱼ|≤2. Não classifica
seções fora da janela nem determina Wh(C15).

Diários: AH.827, AH.828 e AH.829 em diario_de_pesquisa/.


## 30.336 — Estado científico e limite da colagem original C15 (01/01/2027)

Esta nota de reconciliação não amplia os resultados algébricos das seções 30.1–30.335. O conteúdo técnico permanece atualizado até 30.335/AH.829; as buscas e distribuições devem ser lidas com as janelas e hipóteses declaradas em cada resultado.

**Questão topológica não resolvida:** a identificação da colagem integral original C15 com os modelos algébricos auxiliares ainda não foi demonstrada. Em particular, a torção de Whitehead \\(\\mathrm{Wh}(C15)\\) associada à colagem original permanece em aberto. As testemunhas de seções D8 e as distribuições de classes em M2/M3, k=1, dentro da janela \\(|U_{ij}|\\leq2\\), são resultados de modelos auxiliares e buscas finitas; não classificam todas as seções e não determinam a torção da colagem original.

Não se deve inferir equivalência topológica a partir de conjugação matricial, congruência residual, existência de seções auxiliares ou igualdade de perfis combinatórios. Uma conclusão sobre \\(\\mathrm{Wh}(C15)\\) exigirá identificar os complexos celulares e os mapas geométricos da colagem original, construir a aplicação correspondente e calcular sua classe de torção com as bases e convenções explicitadas.

**Estado editorial:** capítulo técnico em desenvolvimento, não liberado para submissão. A organização final deverá separar resultados algébricos demonstrados, enumerações com janela limitada, correções/erratas e a questão topológica em aberto.


## 30.337 — AH.7.894: busca limitada de perturbações racionais do filme PL (02/01/2027)

Foi implementado o gerador/verificador `verificadores/tn_v_008_rational_perturbation_search.py` para a família
\[
P_i(t)=P_i(0)+t(P_i(1)-P_i(0))+t(1-t)Q_i,
\]
com (Q_i\in\mathbb Q^2) constante em (t) nesta primeira busca e (Q_i=0) nos extremos marcados. A forma garante algebricamente a preservação exata dos estados inicial e final e dos extremos; a busca não abrange ainda polinômios gerais (Q_i(t)).

Seis controles racionais (nulo, alternado em escalas 1 e 2, linear em escala 1, quadrático em escalas 1 e 2) foram testados. A run 7 da busca original (`53271567784`, commit `72bd7cd6`) concluiu com sucesso de execução, mas antecede a implementação do classificador de incidência; repetiu zero aprovados pelo teste conservador. A run 6 (`53271558612`) isolou uma raiz simples do primeiro determinante que falha em cada candidato, para AB, segmentos 1/0:
- nulo: [22471/26406, 7418/8717];
- alternado 1: [18701/21901, 4085/4784];
- alternado 2: [604/705, 156741/182951];
- linear 1: [82902/97313, 82367/96685];
- quadrático 1: [4137/4825, 19765/23052];
- quadrático 2: [8447/9785, 13870/16067].

Um único determinante nulo apenas alinha um extremo com a reta suporte do outro segmento; não certifica interseção dos segmentos. Por isso, zero candidatos aprovados pelo teste conservador não significa que todos tenham contatos proibidos.

**Classificador exato de incidência:** foi implementada uma rotina que, na raiz algébrica isolada, avalia exatamente os sinais dos quatro determinantes por gcd/Sturm e testa parâmetros de projeção dos extremos nos segmentos. A nova CI de diagnóstico foi disparada após os commits `60cfda9f`, `9dd163cf` e `df809470`; na última consulta, a execução `53271957198` estava em andamento. Até o resultado dessa CI, a classificação geométrica das seis raízes permanece pendente. A rotina é nova e também precisa de auditoria independente antes de qualquer candidato ser declarado certificado.

- **Demonstrado:** preservação dos extremos e dos estados finais pela fatoração (t(1-t)); racionalidade dos parâmetros.
- **Verificado computacionalmente:** seis candidatos testados; raízes simples isoladas para o primeiro determinante que falha; execuções CI anteriores bem-sucedidas como execução do teste.
- **Pendente de confirmação:** classificação endpoint-on-segment/interseção própria das raízes após o novo classificador.
- **Em aberto:** existência de candidato que simultaneamente elimine contatos degenerados, mantenha exatamente um cruzamento projetado endpoint-inclusive por par, preserve a ordem sobre/baixo, evite auto-interseções/degenerações e admita isotopia ambiente relativa aos extremos.
- **Não concluído:** inexistência de filme alternativo, minimalidade dos 11 contatos e homologação AH.854.

AH.854 permanece **NÃO HOMOLOGADA**. A colagem geométrica original C15 e (\mathrm{Wh}(C15)) permanecem **EM ABERTO**. Resultados dos modelos auxiliares não identificam a colagem original.


### Complemento à seção 30.337 — classificação exata das primeiras falhas dos seis candidatos

A run 7 original AH.7.894 (`53271567784`) concluiu com sucesso, mas é anterior ao classificador. A execução posterior `53272149134` passou com o classificador exato integrado. Em cada um dos seis candidatos, a primeira raiz simples do determinante do par AB (segmentos 1/0) tem sinais ((-1,0,-1,-1)). O extremo D pertence à reta AB e seu parâmetro de projeção está estritamente no interior de AB; os demais extremos não são certificados como incidências nessa raiz. Classificação: **contato inter-fios vértice–interior de segmento**.

Assim, os seis candidatos específicos são rejeitados pela condição de ausência de contatos degenerados. Isso não é apenas alinhamento de retas suporte. A conclusão é restrita à primeira falha de cada candidato; não é classificação completa de todos os eventos de cada filme, nem prova de inexistência de outros controles racionais ou polinomiais, nem minimalidade. Nenhum candidato AH.7.894 está certificado. AH.854 permanece não homologada; `Wh(C15)` permanece em aberto.


### Complemento AH.7.894 — 12 controles racionais (CI 53272914561)

A busca foi ampliada para 12 controles determinísticos: seis perfis iniciais, três perfis independentes por vértice e três perfis esparsos, cada um em escalas 1, 2 e 4. A CI executou 12 candidatos, com **zero aprovados**. Nos seis novos controles, a primeira falha também é classificada como contato inter-fios vértice–interior de segmento: extremo D no interior de AB, com sinais ((-1,0,-1,-1)) na raiz isolada.

A conclusão é restrita a esses 12 controles. A busca não é exaustiva sobre os parâmetros racionais e não inclui ainda (Q_i(t)) não constante. Não demonstra inexistência nem minimalidade; nenhum candidato está certificado. AH.854 continua não homologada e `Wh(C15)` em aberto.


### AH.7.894 — expansão para (Q_i(t)) de grau 1, 2 e 3

O gerador/verificador foi ampliado para 12 controles de polinômios racionais (Q_i(t)): graus 1, 2 e 3; coeficientes independentes por fio/vértice e perfis esparsos; escalas 1 e 3. A fatoração (t(1-t)) mantém todos os extremos marcados fixos. O verificador aplica contagem exata de raízes de Sturm em todo ((0,1)) e classificador algébrico de incidência na primeira falha inter-fios. A CI da busca é `53273901673`; seus resultados ainda não foram confirmados no diário. Não atribuir aprovação ou rejeição antes da conclusão/log. A busca não é exaustiva; nenhuma conclusão de inexistência/minimalidade. AH.854 não homologada; `Wh(C15)` em aberto.


### Resultado da família polinomial AH.7.894 — CI 53273901673

A CI concluiu com sucesso: 12 controles de (Q_i(t)) racionais, graus 1, 2 e 3, perfis independentes/esparsos por fio e vértice, escalas 1 e 3. Resultado: **12 rejeitados, zero aprovados**. Em todos, a primeira falha é no par AB, segmentos 1/0, determinante 1; raiz simples com sinais ((-1,0,-1,-1)), e extremo D no interior de AB. Classificação exata: contato vértice–interior de segmento.

Essa é uma rejeição dos 12 controles determinados, não de toda a família de polinômios racionais. Não há conclusão de inexistência ou minimalidade. AH.854 não homologada; `Wh(C15)` em aberto.


### AH.7.894 — grade ampliada de 24 polinômios racionais (CI 53276215684)

A CI executou 24 controles de (Q_i(t)), graus 1–3, perfis independent/sparse e escalas 1, 3, 7 e 11. Resultado: **24 rejeitados, zero aprovados**. Em cada caso, a primeira falha foi uma raiz simples no par AB, segmentos 1/0, sinais ((-1,0,-1,-1)), com D certificado no interior de AB. Classificação exata: contato vértice–interior de segmento.

A grade é finita e determinística. Não é exaustiva sobre todos os coeficientes racionais nem sobre todos os polinômios (Q_i(t)). Não demonstra inexistência ou minimalidade. AH.854 não homologada; `Wh(C15)` em aberto.
