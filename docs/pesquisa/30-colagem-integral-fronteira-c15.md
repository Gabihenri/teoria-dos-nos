# Capítulo 30 — A colagem integral de \(\mathbb Z[C_{15}]\) e a fronteira externa

**Parte III — Torção de Whitehead e espaços lens**  
**Estado editorial:** capítulo de síntese em desenvolvimento. A classe residual de \(F_3^{(4)}\) é não trivial e de ordem infinita; sua coordenada integral na base \((V_1,V_2,V_3,V_4)\) é \((0,2,0,-3)\) (AH.7.446-C15). A comparação dos multiplicadores admissíveis, a simplicidade e a homeomorfia foram analisadas nas AH.7.447–448-C15. A fronteira externa tem imagem de ordem 2 (AH.7.444-C15). As etapas AH.7.449–453-C15 calcularam a ação automórfica, a cohomologia baixa e as extensões associadas; exatamente três classes de \(H^2\) geram grupos de Bieberbach de dimensão quatro. Permanecem abertas a classificação dessas três extensões até isomorfismo/equivalência afim e sua eventual relação com \(L(15,1)\).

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


## 30.27. Base integral de Whitehead e coordenadas da unidade residual

A AH.7.446-C15 determina o grupo de unidades do pullback \(R=A\times_{C_0}B\) por uma congruência de expoentes. Se \(\alpha=(-1,\varphi^2)\in A^\times\) e
\[
\beta_1=(1,\xi_2),\quad
\beta_2=(-1,\xi_4),\quad
\beta_3=(-1,u_5^2)\in B^\times,
\]
a condição de colagem é
\[
6m-5a-2c-4b\equiv0\pmod8
\]
para \(\alpha^m\beta_1^a\beta_2^b\beta_3^c\). O reticulado tem índice 8 e base
\[
(3,2,0,0),\ (6,0,1,0),\ (3,0,0,1),\ (4,0,0,0).
\]
Os quatro levantamentos integrais \(V_1,\ldots,V_4\) e seus inversos estão listados na AH.7.446-C15 e verificados por multiplicação cíclica exata. Como \(SK_1(\mathbb Z[C_{15}])=0\) e a torção das unidades é \(\{\pm C_{15}\}\), suas classes formam uma base integral de \(\operatorname{Wh}(C_{15})\).

A unidade residual satisfaz
\[
U_4=\eta_4-N=V_2^2V_4^{-3},\qquad
F_3^{(4)}=t^3U_4.
\]
O fator \(t^3\) é torsão e desaparece em \(\operatorname{Wh}(C_{15})\). Portanto, na base \(([V_1],[V_2],[V_3],[V_4])\),
\[
\boxed{[F_3^{(4)}]=(0,2,0,-3),\quad
[F_3^{(4)}]^{-1}=(0,-2,0,3).}
\]
A não trivialidade e a infinitude da classe, antes provadas em AH.7.432, recebem agora coordenadas integrais explícitas. A comparação de todos os multiplicadores admissíveis foi concluída na AH.7.447-C15; a interpretação topológica entre homotopia, simplicidade e homeomorfismo é desenvolvida na seção 30.28 e na AH.7.448-C15.


## 30.28. Comparação das torções nas duas órbitas de multiplicadores

Para as autoaplicações de grau \(+1\) de \(L(15,1)\), a congruência \(a^2\equiv1\pmod{15}\) fornece \(a=1,4,11,14\), em órbitas \(\{1,14\}\) e \(\{4,11\}\). A AH.7.447-C15 combina a classificação por multiplicador e grau (AH.7.418), a simetria de inversão (AH.7.417) e a base integral de Whitehead (AH.7.446-C15).

O representante \(a=1\) é a identidade, logo tem torção zero. O representante \(a=4\) tem torção \([F_3^{(4)}]^{-1}\), cujas coordenadas na base \(([V_1],[V_2],[V_3],[V_4])\) são \((0,-2,0,3)\). Os multiplicadores opostos têm a mesma torção. Portanto
\[
\tau_1=\tau_{14}=(0,0,0,0),\qquad
\tau_4=\tau_{11}=(0,-2,0,3).
\]
As duas órbitas de sinal são distinguidas por uma classe de ordem infinita. O resultado é específico das autoaplicações de grau \(+1\) de \(L(15,1)\), não uma fórmula geral para ordens compostas.


## 30.29. Significado topológico: homotopia versus simplicidade

A AH.7.448-C15 interpreta o resultado da seção 30.28. O Teorema 2.31(1) de Lück dá quatro classes homotópicas distintas, uma para cada multiplicador \(1,4,11,14\), todos com grau \(+1\). A conjugação complexa agrupa as classes em pares de sinal \(\{1,14\}\) e \(\{4,11\}\).

Pelo Teorema 2.37 de Lück, uma auto-homeomorfia de \(L(15;1,1)\) só pode induzir \(a\equiv\pm1\pmod{15}\): a representação real subjacente aos pesos \((1,1)\) deve permanecer isomorfa após o automorfismo do grupo. Portanto, a órbita \(\{1,14\}\) contém homeomorfismos, enquanto a órbita \(\{4,11\}\) não contém nenhum.

As torções são
\[
\tau_1=\tau_{14}=0,\qquad
\tau_4=\tau_{11}=(0,-2,0,3).
\]
Como homeomorfismos entre complexos CW finitos são equivalências simples, a torção não nula da segunda órbita impede que suas classes tenham representante homeomorfismo ou, mais geralmente, representante simples. Neste caso, a torção de Whitehead detecta a diferença entre as duas órbitas no nível da simplicidade. Não se afirma que ela classifique todas as autoequivalências de espaços lens em geral.



## 30.30. Ação dos multiplicadores e cociclo da torção

A AH.7.449-C15 calcula a ação de \(\sigma_4:t\mapsto t^4\) na base integral de Whitehead:
\[
M_4=
\begin{pmatrix}
-1&0&0&0\\
0&-1&0&0\\
2&0&1&0\\
0&3&0&1
\end{pmatrix},
\qquad M_4^2=I.
\]
As identidades em \(R\) são
\[
\sigma_4(V_1)=V_1^{-1}V_3^2,\quad
\sigma_4(V_2)=V_2^{-1}V_4^3,\quad
\sigma_4(V_3)=V_3,\quad
\sigma_4(V_4)=V_4.
\]
A inversão \(t\mapsto t^{-1}\) fixa os quatro \(V_i\), de modo que \(M_1=M_{14}=I\) e \(M_{11}=M_4\).

Para \(v=\tau_4=\tau_{11}=(0,-2,0,3)\), verifica-se
\[
M_4v=-v.
\]
Assim, a torção satisfaz a fórmula de cociclo
\[
\tau_{gh}=\tau_g+M_g\tau_h
\]
para todos os 16 pares do grupo de multiplicadores \(\{1,4,11,14\}\). Em particular, a torção não nula de \(a=4\) cancela com sua imagem pela ação de \(4\), como exige \(4^2\equiv1\pmod{15}\). O verificador exato é \`verificadores/ah7449_c15_whitehead_automorphism_cocycle.py\`.


## 30.19. Cohomologia do cociclo de Whitehead

A AH.7.450-C15 calcula a cohomologia do grupo \(G=\{1,4,11,14\}\cong C_2\times C_2\) com coeficientes no reticulado \(L=\operatorname{Wh}(C_{15})\cong\mathbb Z^4\), usando a ação \(M_4=M_{11}=M\), \(M_1=M_{14}=I\) da AH.7.449-C15.

Escrevendo \(r=4\), \(s=14\), um 1-cociclo é determinado por \(x=c(r)\) e \(y=c(s)\). As relações do grupo dão \((I+M)x=0\) e \(2y=0\); como \(L\) é livre de torção, \(y=0\). O núcleo integral é
\[
L^-=\ker(I+M)=\langle p_0,q_0\rangle,\quad
p_0=(1,0,-1,0),\quad q_0=(0,2,0,-3).
\]
A imagem dos cobordos é
\[
(I-M)L=\langle2p_0,q_0\rangle.
\]
Portanto
\[
\boxed{H^1(G,L)\cong L^-/(I-M)L\cong\mathbb Z/2.}
\]

O cociclo geométrico documentado tem \(v=(0,-2,0,3)=-q_0\). Como
\[
v=(I-M)(0,-1,0,0),
\]
sua classe em \(H^1\) é zero. Isso não anula a torção individual \(v\), que permanece um elemento não nulo de ordem infinita no reticulado de Whitehead; apenas mostra que o cociclo da família de multiplicadores é um cobordo. A classe não trivial de \(H^1\) é representada por \(p_0\), cuja paridade não pode ser obtida de \((I-M)L\).

O resultado é restrito ao grupo e à representação explicitados. A realização geométrica da classe cohomológica não trivial não foi demonstrada. Verificador: \`verificadores/ah7450_c15_whitehead_h1.py\`.


## 30.20. Invariantes, coinvariantes e cohomologia em grau dois

A AH.7.451-C15 amplia o cálculo cohomológico da AH.7.450-C15 para a ação de \(G=\{1,4,11,14\}\) em \(L=\operatorname{Wh}(C_{15})\cong\mathbb Z^4\). Com \(M=M_4=M_{11}\), os invariantes são
\[
L^G=\ker(M-I)=\langle e_3,e_4\rangle\cong\mathbb Z^2.
\]
A imagem de \(M-I\) é \(\langle2p,q\rangle\), onde \(p=(1,0,-1,0)\), \(q=(0,2,0,-3)\) geram um sub-reticulado primitivo. Logo os coinvariantes são
\[
L_G=L/(M-I)L\cong\mathbb Z^2\oplus\mathbb Z/2.
\]

Para \(H^2\), a resolução periódica tensorial de \(C_2\times C_2\) produz 2-cociclos parametrizados por seis inteiros \((m,n,a_3,a_4,c_3,c_4)\). Os cobordos eliminam integralmente \(n,c_4\) e as paridades de \(m,a_3,a_4,c_3\) permanecem independentes. Assim
\[
\boxed{H^2(G,L)\cong(\mathbb Z/2)^4.}
\]
Em conjunto com AH.7.450-C15:
\[
H^0(G,L)\cong\mathbb Z^2,\quad
H^1(G,L)\cong\mathbb Z/2,\quad
H^2(G,L)\cong(\mathbb Z/2)^4,\quad
L_G\cong\mathbb Z^2\oplus\mathbb Z/2.
\]
Esses são resultados algébricos da representação calculada; não provam a realização geométrica das classes de cohomologia. Verificador: \`verificadores/ah7451_c15_whitehead_cohomology.py\`.


## 30.21. Representantes de extensão para as classes de \(H^2\)

A AH.7.452-C15 dá representantes explícitos das quatro classes de \(H^2(G,L)\cong(\mathbb Z/2)^4\) como extensões abstratas
\[
1\to L\to E\to G\to1,
\]
com a ação de \(G\) em \(L\) fixada na AH.7.449-C15. Para levantamentos \(R,S\) de \(r=4,s=14\), escrevemos
\[
R\ell R^{-1}=M\ell,\quad S\ell S^{-1}=\ell,\quad
R^2=A,\quad S^2=C,\quad RSR^{-1}=BS.
\]
As condições de compatibilidade são
\[
(M-I)A=0,\quad(I+M)B=0,\quad(M-I)C=2B.
\]
A família integral é parametrizada por
\[
A=(0,0,c_3,c_4),\quad
B=(-m,-2n,m,3n),\quad
C=(m,2n,a_3,a_4).
\]
Mudanças dos levantamentos removem \(n,c_4\) e as partes pares de \(m,a_3,a_4,c_3\). As quatro paridades restantes dão representantes independentes de uma base de \(H^2\).

A realização aqui demonstrada é **como extensões abstratas de grupos**. Não se provou que tais extensões sejam grupos fundamentais de variedades ou que sejam realizadas por autoequivalências de \(L(15,1)\). Verificador: \`verificadores/ah7452_c15_h2_extensions.py\`.


## 30.22. Quais classes de extensão são livres de torção?

A AH.7.453-C15 aplica o critério de restrição de \(H^2\) aos três subgrupos cíclicos de ordem dois de \(G=C_2\times C_2\). Com os parâmetros da AH.7.452-C15,
\[
A=(0,0,c_3,c_4),\quad
B=(-m,-2n,m,3n),\quad
C=(m,2n,a_3,a_4),
\]
os quadrados dos levantamentos de \(r,s,rs\) são, respectivamente, \(A,C,A+B+C\). A imagem
\[
(I+M)L=2\mathbb Z e_3\oplus\mathbb Z e_4
\]
leva às condições
\[
c_3=1,\quad m\equiv a_3\pmod2,\quad
(m,a_3,a_4)\ne(0,0,0)\pmod2.
\]
Exatamente três das 16 classes são livres de torção:
\[
(0,0,1,1),\quad(1,1,0,1),\quad(1,1,1,1).
\]
As outras treze contêm elementos de ordem dois.

Em cada uma das três extensões, \(T=\langle L,S\rangle\) é abeliano, normal e de índice dois. Como \(2S=C\) e \(C\notin2L\), temos \(T\cong\mathbb Z^4\). É maximal abeliano, pois a conjugação por \(R\) é não trivial, e o quociente \(E/T\cong C_2\) age fielmente. Portanto as três extensões são grupos de Bieberbach de dimensão quatro e grupos fundamentais de variedades compactas planas. A rede original \(L\) tem índice dois em \(T\); o holonomia efetivo é \(C_2\), não o quociente original \(C_2\times C_2\).

Isso é uma realização por grupos fundamentais de variedades planas, não uma realização pelo espaço lens \(L(15,1)\) nem por autoequivalências desse espaço. As três classes também não foram classificadas até isomorfismo abstrato ou equivalência afim. Verificador: \`verificadores/ah7453_c15_extension_torsion.py\`.


## 30.23. Estado consolidado da investigação C15 (31/12/2026)

**Nota de leitura cronológica.** As seções 30.1–30.17 preservam etapas históricas da pesquisa. Algumas registram corretamente o estado provisório daquele momento, mas suas frases de pendência foram superadas por etapas posteriores. Em caso de conflito, prevalece esta seção consolidada e os registros técnicos AH.7.432–453-C15.

### Resultados concluídos

1. A unidade residual de \(F_3^{(4)}\) é não trivial e tem ordem infinita em \(\operatorname{Wh}(C_{15})\) (AH.7.432).
2. O posto de \(\operatorname{Wh}(C_{15})\) é 4 (AH.7.433).
3. A base integral \((V_1,V_2,V_3,V_4)\) foi construída e a coordenada da torção é \((0,2,0,-3)\) (AH.7.446-C15).
4. A comparação dos quatro multiplicadores de grau \(+1\) e a interpretação em termos de homotopia, simplicidade e homeomorfia foram concluídas (AH.7.447–448-C15).
5. A ação de multiplicadores sobre a base de Whitehead foi explicitada e seu cociclo verificado (AH.7.449-C15).
6. A cohomologia baixa foi calculada:
\[
H^0(G,L)\cong\mathbb Z^2,\quad
H^1(G,L)\cong\mathbb Z/2,\quad
H^2(G,L)\cong(\mathbb Z/2)^4,\quad
L_G\cong\mathbb Z^2\oplus\mathbb Z/2.
\]
(AH.7.450–451-C15.)
7. As quatro classes de \(H^2\) foram representadas por extensões abstratas; exatamente três são livres de torção e dão grupos de Bieberbach de dimensão quatro, com holonomia efetiva \(C_2\) (AH.7.452–453-C15).

### Questões abertas

- Classificar as três extensões sem torção até isomorfismo abstrato e equivalência afim; classes distintas em \(H^2(G,L)\) não garantem grupos não isomorfos.
- Determinar as variedades planas de dimensão quatro correspondentes e comparar seus invariantes topológicos.
- Investigar se há alguma relação geométrica ou algébrica dessas variedades com \(L(15,1)\); não foi construída tal relação.
- Não foi demonstrado que as classes abstratas de cohomologia não triviais sejam torções de autoequivalências de espaços lens.

### Referência sobre grupos de Bieberbach

C. Cid e T. Schulz, “Computation of Five- and Six-Dimensional Bieberbach Groups”, *Experimental Mathematics* 10 (2001), 109–118. A definição de grupos cristalográficos e de Bieberbach aparece na introdução; o Lema 3.1 fornece o critério de ausência de torção por restrição às classes de subgrupos cíclicos de ordem prima. Texto: https://emis.de/ft/51901


## 30.24. As três extensões de Bieberbach são não isomorfas

A AH.7.454-C15 distingue as três extensões sem torção da seção 30.22. Para cada involução de holonomia \(H\) no reticulado de translações \(T\cong\mathbb Z^4\), considera-se
\[
d(H)=[T:\ker(H-I)+\ker(H+I)].
\]
O índice é invariante por conjugação integral. Nas três extensões, os valores são, respectivamente, \(1,2,6\). Como o subgrupo de translações é característico em cada grupo de Bieberbach, um isomorfismo abstrato induziria conjugação integral das ações de holonomia. Logo os três grupos são dois a dois não isomorfos.

Os centros têm posto dois. As abelianizações são:
\[
E_1^{ab}\cong\mathbb Z^2\oplus(\mathbb Z/2)^2,\qquad
E_2^{ab}\cong E_3^{ab}\cong\mathbb Z^2\oplus\mathbb Z/2.
\]
Assim, a abelianização distingue \(E_1\) dos demais; o índice integral \(d(H)\) também separa \(E_2\) e \(E_3\). A não isomorfia dos grupos fundamentais implica que as três variedades planas correspondentes não são difeomorfas. Isso não fornece uma classificação afim completa nem uma relação com \(L(15,1)\). Verificador: \`verificadores/ah7454_c15_bieberbach_distinction.py\`.


**Justificativa da característica de \(T\).** Se \(A\) fosse um subgrupo abeliano normal contendo \(g\notin T\), então, para todo \(t\in T\), o comutador \([g,t]\) pertenceria a \(A\cap T\). Por normalidade, isso vale para todos os \(t\); por comutatividade de \(A\), cada \([g,t]\) teria de ser fixado pela holonomia \(H\). Entretanto, \([g,t]\in(H-I)T\), e \(H\) age como \(-I\) nessa imagem. Como \(T\) é livre de torção, isso forçaria \(H=I\), contradição. Portanto todo subgrupo abeliano normal está contido em \(T\), que é característico. Essa propriedade justifica a passagem de não conjugação integral das holonomias para não isomorfia abstrata dos grupos.


## 30.24. Topologia das três variedades planas (AH.7.455-C15)

As três matrizes de holonomia efetiva \(H_i\) têm determinante \(+1\); logo as variedades compactas planas são orientáveis. Cada involução tem autovalores \(+1,+1,-1,-1\). Como
\[
b_k=\dim_{\mathbb Q}\ker(\Lambda^kH_i-I),
\]
obtemos, para \(i=1,2,3\),
\[
(b_0,b_1,b_2,b_3,b_4)=(1,2,2,2,1),\qquad \chi=0.
\]

Pela AH.7.454-C15,
\[
H_1(M_1;\mathbb Z)=\mathbb Z^2\oplus(\mathbb Z/2)^2,\quad
H_1(M_2;\mathbb Z)=H_1(M_3;\mathbb Z)=\mathbb Z^2\oplus\mathbb Z/2.
\]
A dualidade de Poincaré e o teorema dos coeficientes universais dão \(H_0=H_4=\mathbb Z\), \(H_3=\mathbb Z^2\) e \(H_2=\mathbb Z^2\oplus\operatorname{Tor}H_1\). Os grupos de cohomologia como grupos abelianos são \(H^0=H^4=\mathbb Z\), \(H^1=\mathbb Z^2\) e \(H^2=H^3=\mathbb Z^2\oplus\operatorname{Tor}H_1\). Os produtos cup e o anel de cohomologia não foram calculados. A torção integral distingue a primeira variedade das outras duas; a segunda e a terceira continuam separadas pelo índice integral de holonomia \(1,2,6\) da AH.7.454-C15. Verificador: \`verificadores/ah7455_c15_flat_manifold_topology.py\`.


## 30.25. Anel de cohomologia racional (AH.7.456-C15)

As três variedades planas têm holonomia efetiva \(C_2\), com duas direções fixas e duas anti-fixas. A cohomologia racional é o subanel de invariantes da álgebra exterior dos covetores da rede de translações. Escolhendo \(x,y\) nas direções fixas e \(u,v\) nas anti-fixas, os invariantes são gerados por \(x,y,z=u\wedge v\), com \(|x|=|y|=1\), \(|z|=2\) e \(z^2=0\). Assim,
\[
H^*(M_i;\mathbb Q)\cong
\Lambda_{\mathbb Q}(x,y)\otimes\mathbb Q[z]/(z^2).
\]
Uma base graduada é \(1\); \(x,y\); \(xy,z\); \(xz,yz\); \(xyz\). Os três anéis racionais são isomorfos. O cálculo não determina produtos envolvendo torção nem o anel integral completo; estes permanecem abertos. Verificador: \`verificadores/ah7456_c15_rational_cohomology_ring.py\`.


## 30.26. Modelo afim livre e sequência espectral integral (AH.7.457-C15)

Cada variedade \(M_i\) é descrita como quociente do toro \(T_i\otimes\mathbb R/T_i\) pela involução afim livre
\[
f_i([x])=[H_ix+a_i/2],
\]
onde \(H_i^2=I\), \(H_ia_i=a_i\) e \(a_i\notin(I+H_i)T_i\). Temos \(f_i^2=1\); a condição de ausência de pontos fixos decorre de que um ponto fixo implicaria \(a_i\in(I+H_i)T_i\).

A sequência de Cartan–Leray tem
\[
E_2^{p,q}=H^p(C_2,\Lambda^qT_i^*)\Longrightarrow H^{p+q}(M_i;\mathbb Z).
\]
A página \(E_2\) foi calculada por Smith. Para \(M_1\), os grupos \(p>0\) par/ímpar, em \(q=0,\dots,4\), são respectivamente \((C_2,0)\), \((C_2^2,C_2^2)\), \((C_2^2,C_2^4)\), \((C_2^2,C_2^2)\), \((C_2,0)\). Para \(M_2,M_3\), são \((C_2,0)\), \((C_2,C_2)\), \((0,C_2^2)\), \((C_2,C_2)\), \((C_2,0)\), onde \(C_2=\mathbb Z/2\). Os postos de \(E_2^{0,q}\) são \(1,2,2,2,1\).

Esta é apenas a página \(E_2\). Diferenciais, extensões e produtos cup integrais ainda precisam ser calculados; não se declara obtido o anel integral. Verificador: \`verificadores/ah7457_c15_cartan_leray_e2.py\`.

## 30.27. Transgressão de grau um na sequência de Cartan–Leray (AH.7.458-C15)

A extensão (1	o T_i	oGamma_i	o C_2	o1) é representada pelo vetor (a_i=r_i^2), com (r_i(x)=H_ix+a_i/2). Para cada covetor invariável (lambdain(T_i^*)^{C_2}), o diferencial transgressivo é
[
d_2^{0,1}(lambda)=lambda(a_i)pmod2in H^2(C_2;mathbb Z)congmathbb Z/2.
]
A fórmula é independente do levantamento, pois trocar (a_i) por (a_i+(I+H_i)b) altera o emparelhamento por (2lambda(b)).

Bases integrais invariantes e valores:
[
egin{array}{c|cc|cc}
 &lambda_1&lambda_2&d_2(lambda_1)&d_2(lambda_2)\ hline
M_1&(1,0,1,0)&(0,3,0,1)&1&0\
M_2&(3,0,2,0)&(0,1,0,1)&0&1\
M_3&(3,-1,2,0)&(0,1,0,1)&1&1
end{array}
]
Logo (d_2^{0,1}) é sobrejetivo nos três casos; (E_3^{2,0}=0) e (E_3^{0,1}congmathbb Z). Os núcleos são gerados, respectivamente, por ((0,3,0,1)), ((3,0,2,0)) e ((3,0,2,1)). A etapa determina apenas esse diferencial, não os demais diferenciais nem os produtos cup integrais. Verificador: `verificadores/ah7458_c15_transgressao_grau1.py`.
