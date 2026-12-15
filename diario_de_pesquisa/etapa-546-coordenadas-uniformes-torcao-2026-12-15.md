# Etapa 546 — coordenadas uniformes da torção — 15/12/2026

## Objetivo

Generalizar o cálculo de Smith da etapa 545 para todo \(\Delta\), identificando explicitamente a componente torsional do cokernel da matriz de mudanças de levantamentos. O resultado deve cobrir os três regimes \(g=\gcd(6,\Delta)\in\{2,3,6\}\), além dos casos \(g=1\).

## 1. Cokernel e invariantes

Considere
\[
A_\Delta=\begin{pmatrix}
1&1&1\\
2&0&0\\
0&3&0\\
0&0&\Delta
\end{pmatrix},\qquad
L=\operatorname{lcm}(6,\Delta),\qquad g=\gcd(6,\Delta).
\]
Defina, para \(v=(d,a,b,c)\in\mathbb Z^4\),
\[
\tau_\Delta(v)=-6d+3a+2b+c\pmod g,
\]
\[
\nu_\Delta(v)=Ld-\frac L2a-\frac L3b-\frac L\Delta c.
\]
Ambas as expressões são inteiras.

Para as colunas
\[
r_1=(1,2,0,0),\quad r_2=(1,0,3,0),\quad
r_3=(1,0,0,\Delta),
\]
temos:
\[
\tau(r_1)=\tau(r_2)=\tau(r_3)=0\pmod g,
\]
pois \(g\mid6\) e \(g\mid\Delta\); e \(\nu(r_i)=0\) para cada \(i\). Portanto o mapa
\[
\Phi_\Delta:\mathbb Z^4\to\mathbb Z/g\oplus\mathbb Z,
\quad v\mapsto(\tau_\Delta(v),\nu_\Delta(v))
\]
desce ao cokernel.

A forma normal de Smith de \(A_\Delta\) tem fatores invariantes \(1,1,g\): o primeiro fator é 1 porque há entrada 1; o segundo é 1 porque o menor \(2\times2\) formado pelas duas primeiras linhas e duas primeiras colunas tem determinante \(-2\), e outro menor \(2\times2\) tem determinante 3, cujo máximo divisor comum com 2 é 1; o máximo divisor comum de todos os menores \(3\times3\) é \(\gcd(6,\Delta)=g\). Assim:
\[
\operatorname{coker}(A_\Delta)\cong\mathbb Z\oplus\mathbb Z/g.
\]

O funcional \(\nu_\Delta\) é primitivo, pois
\[
\gcd(L,L/2,L/3,L/\Delta)=1.
\]
A aplicação \(\tau_\Delta\) é sobrejetiva em \(\mathbb Z/g\), pois o coeficiente de \(c\) é 1. Em conjunto, as duas coordenadas dão um isomorfismo do cokernel com \(\mathbb Z/g\oplus\mathbb Z\): o mapa é sobrejetivo (a primitividade da coordenada livre permite escolher um vetor com coordenada livre 1; somando múltiplos do vetor \(e_c\), cuja coordenada livre pode ser compensada por combinações de relações, obtém-se o gerador torsional) e ambos os grupos têm o mesmo tipo de Smith. A verificação matricial exata correspondente é feita pelo script.

## 2. Classes cirúrgicas

Para
\[
e_{p/q}=(0,1,-1,sq),\qquad p-6q=s\Delta,
\]
as coordenadas são:
\[
\boxed{\tau_\Delta(e_{p/q})=1+sq\pmod g,}
\]
\[
\boxed{\nu_\Delta(e_{p/q})
=-s\frac{L}{6\Delta}p.}
\]
A coordenada livre tem módulo proporcional a \(|p|\), enquanto a coordenada torsional depende do resíduo de \(1+sq\) módulo \(g\).

Sob a ação simultânea de sinal discutida nas etapas 542 e 545:
\[
(\tau,\nu)\longmapsto(-\tau,-\nu).
\]
Assim, um invariante de órbita necessário é o par
\[
\{(\tau,\nu),(-\tau,-\nu)\}.
\]

## 3. Os três regimes

- \(g=2\): \(\tau\in\mathbb Z/2\), e a inversão não altera o resíduo torsional.
- \(g=3\): \(\tau\in\mathbb Z/3\), com órbitas torsionais \(\{0\}\) e \(\{1,2\}\).
- \(g=6\): \(\tau\in\mathbb Z/6\), com órbitas \(\{0\}\), \(\{1,5\}\), \(\{2,4\}\), \(\{3\}\).

Se \(g=1\), não há componente torsional.

Para \(\Delta=9\), \(g=3\), e a fórmula reproduz a etapa 545: \(q=-1,s=1\) dá \(\tau=0\); \(q=2,s=-1\) dá \(\tau=2\).

## 4. Limites da conclusão

A fórmula é uniforme para o cokernel das extensões com as identificações escolhidas. A classificação dos grupos totais ainda exige provar que todo isomorfismo abstrato preserva a estrutura central relevante e induz apenas as ações já classificadas no quociente e na fibra. A etapa 543 provou que o centro é característico na família não esférica; ainda resta fechar o controle completo da ação induzida sobre as classes de extensão, sobretudo para \(\Delta=6\).

Não se conclui nesta etapa que o par de coordenadas seja um invariante completo de isomorfismo dos grupos totais.

## 5. Verificação

O script verifica exatamente, para \(1\le\Delta\le300\):
- que as coordenadas anulam as colunas de \(A_\Delta\);
- que os fatores de torção possíveis pertencem a \(1,2,3,6\);
- que o funcional livre é primitivo;
- que a coordenada torsional cirúrgica é \(1+sq\pmod g\);
- que a coordenada livre satisfaz a identidade da etapa 544.

Os cálculos simbólicos e a forma de Smith fornecem a demonstração geral; a faixa computacional é uma auditoria de implementação, não substitui a prova matricial.

## Conclusão

O cálculo uniforme produz a componente torsional:
\[
\boxed{\tau_\Delta(e_{p/q})=1+sq\pmod{\gcd(6,\Delta)}.}
\]
Portanto, a classe de extensão contém uma informação aritmética adicional, dependente de \(q\), que pode distinguir cirurgias com o mesmo \(\Delta\) e \(|p|\).

## Próxima etapa

Determinar, para cada \(g\in\{2,3,6\}\), quais resíduos \(1+sq\) são possíveis sob a condição de primitividade \(\gcd(p,q)=1\) e sob as restrições \(p-6q=s\Delta\), e caracterizar exatamente as órbitas realizadas.

## Referências internas

- Etapa 540 — \(H^2\) e restrição aos estabilizadores.
- Etapa 542 — ação da reflexão no cokernel.
- Etapa 544 — componente livre.
- Etapa 545 — coordenadas de Smith para \(\Delta=9\).

## Homologação

Aguardar CI.
