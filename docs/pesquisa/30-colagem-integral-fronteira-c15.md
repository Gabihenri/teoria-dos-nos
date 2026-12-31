# Capítulo 30 — A colagem integral de \(\mathbb Z[C_{15}]\) e a fronteira externa

**Parte III — Torção de Whitehead e espaços lens**  
**Estado editorial:** capítulo de síntese em desenvolvimento. A fronteira externa está determinada; a classe residual em \(\operatorname{Wh}(C_{15})\) permanece em aberto.

## 30.1. Contexto histórico e matemático

A teoria algébrica de \(K\)-grupos fornece uma linguagem para estudar como módulos e unidades se comportam quando um anel é reconstruído como produto fibrado. Os quadrados de Milnor e a sequência de Mayer–Vietoris conectam a informação dos blocos com a informação do anel colado. No estudo de espaços lens, essa estrutura é relevante porque a torção de uma equivalência celular é representada por uma classe em um grupo de Whitehead.

O caso de ordem 15 é o primeiro caso composto que surge nesta família depois dos exemplos de ordem prima. Ele exige cuidado adicional: a decomposição racional do anel de grupo em componentes ciclotômicas não é uma decomposição integral em produto direto. As congruências de colagem são parte essencial do problema.

Este capítulo organiza o percurso das etapas AH.7.405–429. Não afirma originalidade, prioridade ou completude da literatura; é uma exposição encadeada dos cálculos documentados e das questões que ainda precisam ser resolvidas.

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
A compatibilidade da colagem interna em \(\mathbb F_{25}\) restringe os geradores circulares compatíveis. Usando a fórmula de índice de Sinnott e o cálculo \(h^+=1\) para o subcampo real de condutor 15, a etapa AH.7.428 conclui que as unidades compatíveis dos blocos têm segunda coordenada em \(\langle y\rangle\).

A unidade \(1+t\in B\), juntamente com \(-1\), fornece as imagens \((2,y)\) e \((2,-1)\). Como \(y^{20}=-1\), essas imagens geram
\[
\operatorname{im}\Delta
=\mathbb F_3^\times\times\langle y\rangle,
\qquad |\operatorname{im}\Delta|=80.
\]
O alvo tem ordem 160. Portanto,
\[
\operatorname{im}\partial\cong C_2.
\]

**Ressalva epistemológica:** esta conclusão depende da identificação correta do grupo de unidades circulares usado com o grupo completo de unidades e da descrição de todos os geradores e suas reduções. O verificador Python confirma as identidades finitas de corpos residuais, mas não substitui a prova teórica do teorema de índice nem da geração por unidades circulares. Não houve CI remota para a etapa AH.7.428.

## 30.5. O elemento não nulo da fronteira

A etapa AH.7.429 propôs
\[
u=(1,1-x)\in\mathbb F_3^\times\times\mathbb F_{81}^\times.
\]
Se a inclusão superior \(\operatorname{im}\Delta\subseteq\mathbb F_3^\times\times\langle y\rangle\) for completada, como proposto em AH.7.428, então \(1-x\) representa o coset não trivial do quociente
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
é o elemento não nulo da imagem da fronteira e tem ordem exatamente 2. Assim, a etapa AH.7.429 transforma a informação abstrata de ordem 2 em um representante explícito de módulo.

## 30.6. O que ainda não foi demonstrado

O resultado sobre a fronteira externa não determina a classe de \(F_3^{(4)}\) em \(\operatorname{Wh}(C_{15})\). Permanecem abertas:
1. a análise das colagens internas que definem os blocos \(A\) e \(B\);
2. a identificação precisa das classes em \(K_1(A)\) e \(K_1(B)\) associadas à unidade residual;
3. o acompanhamento dessas classes através das sequências de Mayer–Vietoris internas;
4. a passagem final a \(\operatorname{Wh}(C_{15})\), quocientando as unidades triviais \(\{\pm t^j\}\).

Nenhuma conclusão de trivialidade ou não trivialidade da torção residual é afirmada neste capítulo.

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

A etapa AH.7.430 isolou a contribuição das unidades circulares reais compatíveis. A auditoria de continuidade corrigiu as reduções: essa imagem tem ordem 8, não 16. A etapa AH.7.431 completou o pareamento da parte de raízes da unidade: \(\zeta_{15}\mapsto s\) em \(\mathbb F_{25}\) pode ser pareada com \(s\in\mu_6\), e \(\zeta_{15}\mapsto x=y^{32}\) em \(\mathbb F_{81}\). Assim, todo elemento de \(\mu_{30}\) é compatível, e sua imagem é gerada por \((1,y^{32})\) e \((-1,-1)\).

Com os geradores da parte real compatível \((-1,y^{30})\) e \((1,y^5)\), as potências \(y^{30},y^5,y^{32},y^{20}\) geram \(\langle y\rangle\), pois \(\gcd(40,30,5,32,20)=1\). Também se obtém separadamente o fator \(\mathbb F_3^\times\). A imagem combinada tem, portanto, ordem 80 e coincide com o subgrupo já determinado na AH.7.428. Esta seção esclarece a diferença entre a imagem da parte real (16) e a imagem combinada (80), sem alterar o resultado anterior.

A conclusão sobre a contenção superior continua apoiada na análise de todos os geradores circulares da AH.7.428; a AH.7.431 explicita a compatibilidade da parte \(\mu_{30}\), não substitui essa análise. A classe de \(F_3^{(4)}\) em \(\operatorname{Wh}(C_{15})\) permanece em aberto.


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
