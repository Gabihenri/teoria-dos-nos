# Etapa 546 — coordenadas uniformes da torção — 15/12/2026

## Objetivo

Obter coordenadas uniformes e separadas para o cokernel da matriz de mudanças de levantamentos, esclarecendo a dependência entre escolhas de splitting e a comparação das órbitas da etapa 545.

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
\nu_\Delta(v)=-Ld+\frac L2a+\frac L3b+\frac L\Delta c.
\]
Ambas anulam as três colunas de \(A_\Delta\). A coordenada \(\nu\) é primitiva, pois
\[
\gcd(L,L/2,L/3,L/\Delta)=1.
\]

Para justificar que juntas dão o produto direto, considere a matriz de duas linhas com linhas \(\nu\) e \(\tau\). O máximo divisor comum de seus menores \(2\times2\) é
\[
\gcd(3L,2L,3L/\Delta,2L/\Delta)=L/\Delta=6/g.
\]
Para \(g=2,3,6\), esse índice é respectivamente \(3,2,1\), coprimo com \(g\). A imagem em \(\mathbb Z^2\) tem índice \(6/g\); como esse índice é coprimo com \(g\), sua redução pela segunda coordenada módulo \(g\) é sobrejetiva em \(\mathbb Z\oplus\mathbb Z/g\). Para \(g=1\), basta a primitividade de \(\nu\). Como o cokernel de \(A_\Delta\) tem exatamente tipo \(\mathbb Z\oplus C_g\), segue:
\[
\boxed{\operatorname{coker}(A_\Delta)\xrightarrow{\sim}
\mathbb Z/g\oplus\mathbb Z,\quad[v]\mapsto(\tau_\Delta(v),\nu_\Delta(v)).}
\]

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
\boxed{\nu_\Delta(e_{p/q})=s\frac{L}{6\Delta}p.}
\]
A projeção torsional, isoladamente, é constante nesta família. Entretanto, a classificação por órbitas deve considerar o par completo e a ação simultânea de sinal:
\[
(\tau,\nu)\longmapsto(-\tau,-\nu).
\]
Assim, a informação discriminante pode estar na correlação entre o sinal da componente livre e o elemento torsional, mesmo quando a projeção torsional isolada é constante.

## 4. Releitura correta da etapa 545

Para \(\Delta=9\), \(g=3\), as duas cirurgias \((p,q,s)=(3,-1,+1)\) e \((3,2,-1)\) têm, nas coordenadas desta etapa:
\[
( \tau,\nu)_1=(1,1),\qquad
( \tau,\nu)_2=(1,-1).
\]
As órbitas conjuntas por sinal são:
\[
\{(1,1),(2,-1)\},\qquad
\{(1,-1),(2,1)\},
\]
e são disjuntas.

Na etapa 545 foi usada a coordenada torsional
\[
\tau'=-6d+3a+2b+c\pmod3.
\]
Para \(\Delta=9\), ela difere da coordenada atual por uma função da coordenada livre módulo 3:
\[
\tau'=\tau+2\nu\pmod3.
\]
Essa mudança de splitting é um automorfismo do grupo coordenado que comuta com a inversão simultânea de sinal. Portanto preserva a interseção ou disjunção das órbitas. A distinção de órbitas da etapa 545 não era espúria; a etapa atual apenas torna explícito que a torsão isolada é constante e que a distinção reside na órbita do par.

A conclusão continua sendo uma obstrução entre classes de extensão sob as ações de sinal consideradas. Para converter isso em não isomorfismo abstrato dos grupos totais, é necessário fechar a passagem entre isomorfismos totais e equivalências de extensões centrais.

## 5. Verificação computacional

O script verifica para \(1\le\Delta\le300\):
- anulação das colunas de relações;
- primitividade da coordenada livre;
- máximo divisor comum dos menores da matriz de coordenadas;
- coprimalidade de \(g\) com \(6/g\);
- fórmula uniforme \(\tau(e_{p/q})=1\pmod g\);
- fórmula da coordenada livre;
- disjunção das órbitas conjuntas no exemplo \(\Delta=9\).

A demonstração geral está nas seções 1–4; a faixa computacional é uma auditoria de implementação.

## Conclusão

O cokernel admite coordenadas uniformes:
\[
\boxed{\operatorname{coker}(A_\Delta)\cong
\mathbb Z\oplus C_{\gcd(6,\Delta)}}
\]
com
\[
\boxed{\tau(e_{p/q})=1\pmod{\gcd(6,\Delta)}.}
\]
Embora a projeção torsional seja constante, o par torsão–coordenada livre pode ter órbitas distintas sob a ação simultânea de sinal. Para \(\Delta=9\), os dois exemplos da etapa 545 continuam em órbitas disjuntas.

## Próxima etapa

Determinar, para cada \(g\in\{2,3,6\}\), as órbitas conjuntas efetivamente realizadas pelos pares primitivos \((p,q)\), e verificar se as condições aritméticas reduzem a classificação a um invariante assinado adicional.

## Referências internas

- Etapa 540 — \(H^2\) e matriz de relações.
- Etapa 542 — ação da reflexão no cokernel.
- Etapa 544 — componente livre.
- Etapa 545 — órbitas em \(\Delta=9\).

## Homologação

CI aprovada nas execuções `49619096769` e `49619013883`; job `verify` concluído com `success`. As execuções intermediárias `49618867074` e `49618878663` falharam durante o ajuste da convenção de sinal e das órbitas conjuntas; os cálculos foram corrigidos e a versão final passou.
