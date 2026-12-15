# Etapa 546 — coordenadas uniformes da torção — 15/12/2026

## Objetivo

Obter coordenadas uniformes e separadas para o cokernel da matriz de mudanças de levantamentos, corrigindo uma mistura entre coordenada livre e torsional detectada na etapa 545.

## 1. Forma de Smith

Considere
\[
A_\Delta=\begin{pmatrix}
1&1&1\\
2&0&0\\
0&3&0\\
0&0&\Delta
\end{pmatrix},\quad
L=\operatorname{lcm}(6,\Delta),\quad g=\gcd(6,\Delta).
\]
O máximo divisor comum dos menores de ordem 1 é 1. O máximo divisor comum dos menores de ordem 2 é 1 (há menores 2 e 3). O máximo divisor comum dos menores de ordem 3 é \(\gcd(6,\Delta)=g\). Logo os fatores invariantes são \(1,1,g\) e
\[
\operatorname{coker}(A_\Delta)\cong\mathbb Z\oplus\mathbb Z/g.
\]

## 2. Coordenadas separadas

Para \(v=(d,a,b,c)\), defina
\[
\tau_\Delta(v)=3a+2b\pmod g,
\]
\[
\nu_\Delta(v)=Ld-\frac L2a-\frac L3b-\frac L\Delta c.
\]
Ambas anulam as três colunas de \(A_\Delta\). A coordenada \(\nu\) é primitiva, pois
\[
\gcd(L,L/2,L/3,L/\Delta)=1.
\]
A coordenada \(\tau\) é sobrejetiva em \(\mathbb Z/g\), pois \(\gcd(3,2,g)=1\).

Para justificar que juntas dão o produto direto, considere a matriz de duas linhas com linhas \(\nu\) e \(\tau\). O máximo divisor comum de seus menores \(2\times2\) é
\[
\gcd(3L,2L,3L/\Delta,2L/\Delta)=L/\Delta=6/g.
\]
Como \(g\mid6\), temos \(\gcd(g,6/g)=1\). Assim, a imagem dessa matriz, reduzindo a segunda coordenada módulo \(g\), é todo \(\mathbb Z\oplus\mathbb Z/g\). Como o cokernel de \(A_\Delta\) já tem exatamente esse tipo de Smith, o mapa induzido é um isomorfismo:
\[
\boxed{\operatorname{coker}(A_\Delta)\xrightarrow{\sim}
\mathbb Z/g\oplus\mathbb Z,\quad[v]\mapsto(\tau_\Delta(v),\nu_\Delta(v)).}
\]
Esta é uma escolha de splitting explícita e uniforme.

## 3. Classe cirúrgica

Para
\[
e_{p/q}=(0,1,-1,sq),\qquad p-6q=s\Delta,
\]
obtemos:
\[
\boxed{\tau_\Delta(e_{p/q})=3-2=1\pmod g,}
\]
e
\[
\boxed{\nu_\Delta(e_{p/q})=-s\frac{L}{6\Delta}p.}
\]
Portanto, em coordenadas separadas, a componente torsional de toda classe cirúrgica desta família é a mesma: \(1\in\mathbb Z/g\). A componente livre registra \(|p|\), com o sinal convencional.

Os regimes são:
- \(g=2\): componente torsional \(1\in C_2\);
- \(g=3\): componente torsional \(1\in C_3\);
- \(g=6\): componente torsional \(1\in C_6\);
- \(g=1\): componente torsional trivial.

Sob inversão simultânea de fibra e classe, a torsão \(1\) pode passar a \(-1\), de modo que a órbita torsional é \(\{1,-1\}\) (com as identificações usuais quando coincidem).

## 4. Correção da interpretação da etapa 545

A etapa 545 usou, para \(\Delta=9\), a linha torsional
\[
\tau'=-6d+3a+2b+c\pmod3
\]
junto com a coordenada livre \(\nu=-18d+9a+6b+2c\). Essa linha é uma coordenada válida dentro de uma transformação unimodular específica, mas não é independente da escolha de splitting: ela difere da coordenada torsional separada \(3a+2b\) por uma função da coordenada livre módulo 3.

Consequentemente, comparar apenas os pares \((\tau',\nu)\) sob a transformação simultânea de sinal, sem incluir as mudanças de splitting permitidas, produziu uma falsa separação de órbitas. Para os exemplos \((p,q,s)=(3,-1,+1)\) e \((3,2,-1)\), a coordenada separada é \(1\in C_3\) em ambos. A etapa 545 não demonstra que esses grupos sejam não isomorfos, nem que as classes sejam distintas sob todas as equivalências admissíveis. Sua alegação de separação deve ser considerada substituída por esta correção.

## 5. Verificação computacional

O script verifica para \(1\le\Delta\le300\):
- anulação das colunas de relações;
- primitividade da coordenada livre;
- máximo divisor comum dos menores da matriz de coordenadas;
- coprimalidade de \(g\) com \(6/g\);
- fórmula uniforme \(\tau(e_{p/q})=1\pmod g\);
- fórmula da coordenada livre.

A demonstração geral está nas seções 1–3; a faixa computacional é uma auditoria de implementação.

## Conclusão

O cokernel admite coordenadas separadas uniformes:
\[
\boxed{\operatorname{coker}(A_\Delta)\cong
\mathbb Z\oplus C_{\gcd(6,\Delta)}}
\]
com
\[
\boxed{\tau(e_{p/q})=1\pmod{\gcd(6,\Delta)}.}
\]
Assim, a componente torsional não distingue as cirurgias primitivas desta família quando se usa o splitting explícito e uniforme. A informação que varia na classe cirúrgica está na componente livre, proporcional a \(p\).

## Próxima etapa

Investigar as equivalências de extensões sob automorfismos e mudanças de splitting, estabelecendo se a componente livre, com as ações de sinal admissíveis, é suficiente para a órbita das classes cirúrgicas nesta família.

## Referências internas

- Etapa 540 — \(H^2\) e matriz de relações.
- Etapa 542 — ação da reflexão no cokernel.
- Etapa 544 — componente livre.
- Etapa 545 — cálculo específico de Smith, com a interpretação de órbitas corrigida nesta etapa.

## Homologação

Aguardar CI.
