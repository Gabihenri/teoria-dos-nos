# Capítulo 30 — A colagem integral de \(\mathbb Z[C_{15}]\) e a fronteira externa

**Parte III — Torção de Whitehead e espaços lens**  
**Estado editorial:** capítulo de síntese em desenvolvimento. A classe residual do representante \(F_3^{(4)}\) foi provada não trivial e de ordem infinita (AH.7.432); o posto de \(\operatorname{Wh}(C_{15})\) é 4 (AH.7.433). A fronteira externa foi determinada: sua imagem tem ordem 2 (AH.7.444-C15). Permanecem abertas as coordenadas integrais da torção de Whitehead e a comparação completa dos multiplicadores.

## 30.1. Contexto histórico e matemático

A teoria algébrica de \(K\)-grupos fornece uma linguagem para estudar como módulos e unidades se comportam quando um anel é reconstruído como produto fibrado. Os quadrados de Milnor e a sequência de Mayer–Vietoris conectam a informação dos blocos com a informação do anel colado. No estudo de espaços lens, essa estrutura é relevante porque a torção de uma equivalência celular é representada por uma classe em um grupo de Whitehead.

O caso de ordem 15 é o primeiro caso composto que surge nesta família depois dos exemplos de ordem prima. Ele exige cuidado adicional: a decomposição racional do anel de grupo em componentes ciclotômicas não é uma decomposição integral em produto direto. As congruências de colagem são parte essencial do problema.

Este capítulo organiza o percurso das etapas AH.7.405–433 e a auditoria de continuidade subsequente. Não afirma originalidade, prioridade ou completude da literatura; é uma exposição encadeada dos cálculos documentados e das questões que ainda precisam ser resolvidas.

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
é um representante condicional do elemento não nulo: a afirmação depende de provar que \(1-x\notin\operatorname{im}\Delta\), o que requer a inclusão superior ainda sob auditoria. A classe em \(K_0(R)\) não é a torção em \(\operatorname{Wh}(C_{15})\).

## 30.6. O que ainda não foi demonstrado

A AH.7.432 prova que a classe de \(F_3^{(4)}\) é não trivial e de ordem infinita em \(\operatorname{Wh}(C_{15})\), por argumento independente da fronteira. Permanecem abertas:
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

## 30.13. Certificação da base de unidades reais

A AH.7.435 certificou a independência multiplicativa de \((\eta_2,\eta_4,u_5)\), mas essa família não é uma base integral. A AH.7.443-C15 introduziu as unidades reais normalizadas \(\xi_a=\zeta_{30}^{1-a}(1-\zeta_{15}^a)/(1-\zeta_{15})\), com \(\xi_2^2=\eta_2\), \(\xi_4^2=\eta_4\), e a relação \(\xi_4u_5^2=\xi_2\xi_7\). A lista completa de unidades circulares reais reduz-se a \(-1,\xi_2,\xi_4,u_5\). O determinante logarítmico corrigido é um quarto do anterior e continua estritamente negativo. Portanto
\[
E(K^+)/\{\pm1\}=\langle\xi_2,\xi_4,u_5\rangle\cong\mathbb Z^3.
\]
A família antiga \((\eta_2,\eta_4,u_5)\) tem índice 4. Essa base real não é ainda uma base integral de \(\operatorname{Wh}(C_{15})\); as coordenadas globais da torção continuam abertas.


## 30.15. Fatoração ciclotômica da unidade residual

A AH.7.437 identifica a avaliação da unidade residual no componente de condutor 15. Para \(\zeta=\zeta_{15}\), a soma geométrica \(1+\zeta+\zeta^2+\zeta^3=(1-\zeta^4)/(1-\zeta)\) e a definição de \(\eta_4\) dão a identidade exata
\[
F_3^{(4)}(\zeta)=\zeta^3\eta_4.
\]
Nos componentes de condutores 3 e 5, as avaliações são \(F_3^{(4)}(\zeta_3)=1\) e \(F_3^{(4)}(\zeta_5)=\zeta_5^3\). Logo, a parte real não torsional da avaliação aparece apenas no componente de condutor 15 e corresponde a \(\eta_4\).

Na base integral corrigida \((\xi_2,\xi_4,u_5)\) de \(E(K^+)/\{\pm1\}\), a coordenada da unidade real \(\eta_4\) é \((0,2,0)\), pois \(\eta_4=\xi_4^2\). Esta não é ainda a coordenada de \([F_3^{(4)}]\) em \(\operatorname{Wh}(C_{15})\): a avaliação componente a componente não basta para garantir integralidade no anel de grupo, pois permanecem as congruências de colagem entre os fatores ciclotômicos. A raiz \(\zeta^3\) deve igualmente ser considerada dentro do quociente global por unidades triviais.


## 30.14. Normalização integral da unidade η₄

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


## 30.16. Obstrução CRT aos levantamentos puros das direções reais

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


## 30.17. Obstrução após todos os ajustes por raízes da unidade

A AH.7.439-C15 amplia o teste da seção anterior. Em cada componente de condutor (d=1,3,5,15), todas as raízes da unidade são (pmzeta_d^k), com (0\le k<d). Há (2\cdot6\cdot10\cdot30=3600) escolhas independentes. Para cada tupla, o mapa de avaliação racional determina um único polinômio de grau menor que 15; ele pertence a (R=\mathbb Z[C_{15}]) exatamente quando todos os coeficientes são inteiros.

A matriz integral de avaliação tem determinante (30375=3^5\cdot5^3). A enumeração exata, com aritmética racional, dá:
- alvo ((1,1,1,\eta_2)), ajustado por raízes em todos os fatores: 3600 casos, nenhum levantamento integral; denominadores mínimos 3 em 300 casos e 15 em 3300;
- alvo ((1,1,u_5,1)), ajustado da mesma forma: 3600 casos, nenhum levantamento integral; denominador mínimo 15 em todos os casos.

Logo as direções puras (eta_2) e (u_5) não admitem levantamento integral nem após qualquer escolha independente de raízes da unidade. A enumeração é mais ampla que as escolhas necessariamente compatíveis com os quadrados de Milnor; a ausência de soluções nessa família ampliada é, portanto, uma obstrução suficiente.

Isso não exclui levantamentos de combinações mistas (\eta_2^a\eta_4^b u_5^c), nem determina o sub-reticulado global de unidades. Também não converte automaticamente um elemento integral em unidade: a inversibilidade de cada levantamento misto terá de ser verificada. O verificador reproduzível é `verificadores/ah7439_c15_root_twist_lifts.py`; a execução local passou, mas a CI remota específica ainda precisa concluir.


## 30.18. Forma de Smith da avaliação e obstrução a levantamentos puros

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


## 30.19. Reticulado normalizado de levantamentos mistos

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


## 30.20. Ajustes por raízes da unidade em combinações mistas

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


## 30.21. Contribuição do reticulado ajustado à imagem de \(K_1(B)\)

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


## 30.19. Levantamentos integrais de combinações mistas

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


## 30.22. Correção da base integral das unidades reais

A auditoria AH.7.443-C15 corrige uma afirmação anterior deste capítulo. As unidades
\[
\eta_a=\frac{(1-\zeta_{15}^a)(1-\zeta_{15}^{-a})}
{(1-\zeta_{15})(1-\zeta_{15}^{-1})}
\]
são quadrados de unidades reais ciclotômicas normalizadas
\[
\xi_a=\zeta_{30}^{1-a}\frac{1-\zeta_{15}^a}{1-\zeta_{15}},
\qquad \xi_a^2=\eta_a.
\]
As expressões em \(\theta=\zeta_{15}+\zeta_{15}^{-1}\) são
\[
\begin{aligned}
\xi_2&=\theta^3+\theta^2-3\theta-2,\\
\xi_4&=2\theta^3+\theta^2-6\theta-1,\\
\xi_7&=\theta^3+\theta^2-2\theta-1.
\end{aligned}
\]
A identidade exata é \(\xi_4u_5^2=\xi_2\xi_7\). Com a lista completa de geradores circulares reais e o índice de Sinnott 1, o grupo real é gerado por \(-1,\xi_2,\xi_4,u_5\). A independência das três unidades decorre da certificação intervalar AH.7.435: o determinante logarítmico de \((\xi_2,\xi_4,u_5)\) é um quarto do determinante de \((\eta_2,\eta_4,u_5)\), permanecendo estritamente negativo.

Assim, a base integral correta de \(E(K^+)/\{\pm1\}\) é
\[
\boxed{(\xi_2,\xi_4,u_5),}
\]
e o subgrupo antigo \(\langle\eta_2,\eta_4,u_5\rangle\) tem índice 4, pois \(\eta_2=\xi_2^2\) e \(\eta_4=\xi_4^2\). Consequentemente, a coordenada real de \(\eta_4\) na base corrigida é \((0,2,0)\), não \((0,1,0)\).

A fatoração integral \(F_3^{(4)}=t^3(\eta_4-N)\) não muda. O que muda é sua interpretação no grupo das unidades reais: a componente \(\eta_4\) ocupa duas vezes a direção \(\xi_4\). Nenhuma dessas coordenadas é ainda, por si só, uma coordenada integral em \(\operatorname{Wh}(C_{15})\). Os cálculos AH.7.438–442 continuam válidos para a família específica \(\eta_2^a\eta_4^b u_5^c\), mas não devem ser apresentados como classificação de todas as unidades reais.


## 30.23. Fechamento da imagem externa e da fronteira de Milnor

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
## 30.13. Certificação da base de unidades reais

A AH.7.435 certificou a independência multiplicativa de \((\eta_2,\eta_4,u_5)\), mas essa família não é uma base integral. A AH.7.443-C15 introduziu as unidades reais normalizadas \(\xi_a=\zeta_{30}^{1-a}(1-\zeta_{15}^a)/(1-\zeta_{15})\), com \(\xi_2^2=\eta_2\), \(\xi_4^2=\eta_4\), e a relação \(\xi_4u_5^2=\xi_2\xi_7\). A lista completa de unidades circulares reais reduz-se a \(-1,\xi_2,\xi_4,u_5\). O determinante logarítmico corrigido é um quarto do anterior e continua estritamente negativo. Portanto
\[
E(K^+)/\{\pm1\}=\langle\xi_2,\xi_4,u_5\rangle\cong\mathbb Z^3.
\]
A família antiga \((\eta_2,\eta_4,u_5)\) tem índice 4. Essa base real não é ainda uma base integral de \(\operatorname{Wh}(C_{15})\); as coordenadas globais da torção continuam abertas.


## 30.15. Fatoração ciclotômica da unidade residual

A AH.7.437 identifica a avaliação da unidade residual no componente de condutor 15. Para \(\zeta=\zeta_{15}\), a soma geométrica \(1+\zeta+\zeta^2+\zeta^3=(1-\zeta^4)/(1-\zeta)\) e a definição de \(\eta_4\) dão a identidade exata
\[
F_3^{(4)}(\zeta)=\zeta^3\eta_4.
\]
Nos componentes de condutores 3 e 5, as avaliações são \(F_3^{(4)}(\zeta_3)=1\) e \(F_3^{(4)}(\zeta_5)=\zeta_5^3\). Logo, a parte real não torsional da avaliação aparece apenas no componente de condutor 15 e corresponde a \(\eta_4\).

Na base integral corrigida \((\xi_2,\xi_4,u_5)\) de \(E(K^+)/\{\pm1\}\), a coordenada da unidade real \(\eta_4\) é \((0,2,0)\), pois \(\eta_4=\xi_4^2\). Esta não é ainda a coordenada de \([F_3^{(4)}]\) em \(\operatorname{Wh}(C_{15})\): a avaliação componente a componente não basta para garantir integralidade no anel de grupo, pois permanecem as congruências de colagem entre os fatores ciclotômicos. A raiz \(\zeta^3\) deve igualmente ser considerada dentro do quociente global por unidades triviais.


## 30.14. Normalização integral da unidade η₄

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


## 30.16. Obstrução CRT aos levantamentos puros das direções reais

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


## 30.17. Obstrução após todos os ajustes por raízes da unidade

A AH.7.439-C15 amplia o teste da seção anterior. Em cada componente de condutor (d=1,3,5,15), todas as raízes da unidade são (pmzeta_d^k), com (0\le k<d). Há (2\cdot6\cdot10\cdot30=3600) escolhas independentes. Para cada tupla, o mapa de avaliação racional determina um único polinômio de grau menor que 15; ele pertence a (R=\mathbb Z[C_{15}]) exatamente quando todos os coeficientes são inteiros.

A matriz integral de avaliação tem determinante (30375=3^5\cdot5^3). A enumeração exata, com aritmética racional, dá:
- alvo ((1,1,1,\eta_2)), ajustado por raízes em todos os fatores: 3600 casos, nenhum levantamento integral; denominadores mínimos 3 em 300 casos e 15 em 3300;
- alvo ((1,1,u_5,1)), ajustado da mesma forma: 3600 casos, nenhum levantamento integral; denominador mínimo 15 em todos os casos.

Logo as direções puras (eta_2) e (u_5) não admitem levantamento integral nem após qualquer escolha independente de raízes da unidade. A enumeração é mais ampla que as escolhas necessariamente compatíveis com os quadrados de Milnor; a ausência de soluções nessa família ampliada é, portanto, uma obstrução suficiente.

Isso não exclui levantamentos de combinações mistas (\eta_2^a\eta_4^b u_5^c), nem determina o sub-reticulado global de unidades. Também não converte automaticamente um elemento integral em unidade: a inversibilidade de cada levantamento misto terá de ser verificada. O verificador reproduzível é `verificadores/ah7439_c15_root_twist_lifts.py`; a execução local passou, mas a CI remota específica ainda precisa concluir.


## 30.18. Forma de Smith da avaliação e obstrução a levantamentos puros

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


## 30.19. Reticulado normalizado de levantamentos mistos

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


## 30.20. Ajustes por raízes da unidade em combinações mistas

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


## 30.21. Contribuição do reticulado ajustado à imagem de \(K_1(B)\)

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


## 30.19. Levantamentos integrais de combinações mistas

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


## 30.22. Correção da base integral das unidades reais

A auditoria AH.7.443-C15 corrige uma afirmação anterior deste capítulo. As unidades
\[
\eta_a=\frac{(1-\zeta_{15}^a)(1-\zeta_{15}^{-a})}
{(1-\zeta_{15})(1-\zeta_{15}^{-1})}
\]
são quadrados de unidades reais ciclotômicas normalizadas
\[
\xi_a=\zeta_{30}^{1-a}\frac{1-\zeta_{15}^a}{1-\zeta_{15}},
\qquad \xi_a^2=\eta_a.
\]
As expressões em \(\theta=\zeta_{15}+\zeta_{15}^{-1}\) são
\[
\begin{aligned}
\xi_2&=\theta^3+\theta^2-3\theta-2,\\
\xi_4&=2\theta^3+\theta^2-6\theta-1,\\
\xi_7&=\theta^3+\theta^2-2\theta-1.
\end{aligned}
\]
A identidade exata é \(\xi_4u_5^2=\xi_2\xi_7\). Com a lista completa de geradores circulares reais e o índice de Sinnott 1, o grupo real é gerado por \(-1,\xi_2,\xi_4,u_5\). A independência das três unidades decorre da certificação intervalar AH.7.435: o determinante logarítmico de \((\xi_2,\xi_4,u_5)\) é um quarto do determinante de \((\eta_2,\eta_4,u_5)\), permanecendo estritamente negativo.

Assim, a base integral correta de \(E(K^+)/\{\pm1\}\) é
\[
\boxed{(\xi_2,\xi_4,u_5),}
\]
e o subgrupo antigo \(\langle\eta_2,\eta_4,u_5\rangle\) tem índice 4, pois \(\eta_2=\xi_2^2\) e \(\eta_4=\xi_4^2\). Consequentemente, a coordenada real de \(\eta_4\) na base corrigida é \((0,2,0)\), não \((0,1,0)\).

A fatoração integral \(F_3^{(4)}=t^3(\eta_4-N)\) não muda. O que muda é sua interpretação no grupo das unidades reais: a componente \(\eta_4\) ocupa duas vezes a direção \(\xi_4\). Nenhuma dessas coordenadas é ainda, por si só, uma coordenada integral em \(\operatorname{Wh}(C_{15})\). Os cálculos AH.7.438–442 continuam válidos para a família específica \(\eta_2^a\eta_4^b u_5^c\), mas não devem ser apresentados como classificação de todas as unidades reais.


## 30.23. Fechamento da imagem externa e da fronteira de Milnor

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
