# Etapa 455 — polinômio multivariável de Alexander dos Borromeanos — 15/12/2026

## 1. Objetivo e ponto de partida

A Etapa 454 encerrou a auditoria local dos sinais de Reidemeister. Iniciamos agora os invariantes polinomiais. O repositório já contém uma resolução de Fox e suas seis derivadas completas (Etapas 218–220), com a convenção
\[
G=\langle a,b,c\mid r,s\rangle,\quad
r=[a,[c,b^{-1}]],\quad s=[b,[a,c^{-1}]],
\]
e \([u,v]=uvu^{-1}v^{-1}\). Não recalculamos a apresentação a partir de um diagrama novo; usamos exatamente a apresentação auditada anteriormente.

## 2. Definição operacional e normalização

Abelianizamos o grupo de anel por
\[
\alpha:\mathbb ZG\longrightarrow
\Lambda=\mathbb Z[x^{\pm1},y^{\pm1},z^{\pm1}],
\qquad a\mapsto x,\ b\mapsto y,\ c\mapsto z.
\]
Aplicamos \(\alpha\) às derivadas de Fox à direita. A matriz de Alexander tem linhas indexadas pelos relatores e colunas pelos geradores. Para esta apresentação de deficiência um, consideramos os menores máximos \(2\times2\); o ideal de Alexander correspondente é gerado por esses menores. Seu máximo divisor comum, definido até unidades de \(\Lambda\), é o polinômio multivariável de Alexander nesta convenção.

As unidades de \(\Lambda\) são \(\pm x^i y^j z^k\). Portanto, a expressão do polinômio sempre exige uma escolha de representante. Adotaremos a normalização simétrica obtida pelo fatoramento abaixo.

## 3. Matriz de Fox abelianizada

Com a convenção à direita fixada nas etapas anteriores, a matriz calculada é
\[
A(x,y,z)=
\begin{pmatrix}
0 & -\dfrac{(x-1)(z-1)}{xz}
&\dfrac{(x-1)(y-1)}{xz}\\[6pt]
\dfrac{(y-1)(z-1)}{xy}&0
&-\dfrac{(x-1)(y-1)}{xy}
\end{pmatrix}.
\]
As entradas são Laurent polinomiais. A matriz é obtida pela abelianização das seis derivadas exatas de Fox, não por ajuste a uma resposta conhecida.

## 4. Menores máximos e fatoração

Os três menores \(2\times2\), nas escolhas de colunas \((a,b)\), \((a,c)\) e \((b,c)\), são:
\[
\begin{aligned}
M_{ab}&=\frac{(x-1)(y-1)(z-1)^2}{x^2yz},\\
M_{ac}&=-\frac{(x-1)(y-1)^2(z-1)}{x^2yz},\\
M_{bc}&=\frac{(x-1)^2(y-1)(z-1)}{x^2yz}.
\end{aligned}
\]
O máximo divisor comum no anel de Laurent, ignorando a unidade monomial comum, é
\[
\boxed{\Delta_{B}(x,y,z)=(x-1)(y-1)(z-1).}
\]
O resultado é não nulo e é definido até a unidade \(\pm x^i y^j z^k\). O sinal e o monômio não são invariantes sem uma convenção de normalização.

## 5. Especialização diagonal e cuidado de convenção

Substituindo \(x=y=z=t\) no representante escolhido, obtemos
\[
\Delta_B(t,t,t)=(t-1)^3.
\]
Registramos isso como **especialização diagonal do polinômio multivariável**. Não a identificamos automaticamente com todas as convenções de polinômio de Alexander de uma variável para enlaces com várias componentes: há normalizações que removem fatores padrão relacionados a \(t-1\). A comparação entre convenções será objeto de auditoria bibliográfica própria, não uma troca silenciosa de definição.

## 6. Nó trivial

Para o nó trivial, uma superfície de Seifert é um disco e sua matriz de Seifert é a matriz vazia \(0\times0\). Pela convenção \(\det(\varnothing)=1\), temos
\[
\Delta_{\bigcirc}(t)=1.
\]
Esse caso fixa a normalização usual para nós. A verificação computacional usa explicitamente o determinante da matriz vazia, sem simular uma matriz de dimensão positiva.

## 7. Verificação computacional

O script:
1. reconstrói as palavras reduzidas \(r,s\) da apresentação já adotada;
2. calcula as seis derivadas de Fox à direita;
3. abelianiza cada termo para \(\Lambda\);
4. compara a matriz com a forma fatorada declarada;
5. calcula os três menores exatamente;
6. calcula o máximo divisor comum polinomial após remover uma unidade monomial comum;
7. verifica a especialização diagonal e o caso do nó trivial.

Todas as operações algébricas são exatas. SymPy é usado para fatoração e máximo divisor comum, sem aritmética de ponto flutuante.

## 8. O que está estabelecido e o que permanece aberto

**Estabelecido nesta etapa:**
- matriz de Fox abelianizada para a apresentação fixa;
- três menores máximos explícitos;
- máximo divisor comum \((x-1)(y-1)(z-1)\), até unidade de Laurent;
- especialização diagonal \((t-1)^3\) na normalização escolhida;
- normalização do nó trivial igual a 1.

**Limites:**
- não construímos aqui uma prova diagramática independente da apresentação do grupo dos Borromeanos;
- o cálculo algébrico não substitui a demonstração geral de invariância do polinômio de Alexander;
- não identificamos a especialização diagonal com uma convenção univariada sem fixar a definição;
- a auditoria bibliográfica continua preliminar;
- nenhuma alegação de originalidade ou prioridade.

## 9. Próxima etapa

Etapa 456 — demonstrar a invariância do polinômio de Alexander sob movimentos de Reidemeister, confrontando:
1. a apresentação de Wirtinger e a matriz de Fox;
2. as transformações elementares das matrizes sob Tietze/diagramas;
3. a invariância do ideal de Alexander;
4. as unidades de Laurent e as normalizações.

Depois disso, avançaremos à definição por matriz de Seifert e faremos uma comparação independente dos cálculos.

## Arquivos

- Verificador: \`scripts/borromean_stage455_alexander_polynomial.py\`
- Certificado: \`certificados/borromean_stage455_alexander_polynomial.json\`
- Workflow: \`.github/workflows/borromean-stage455.yml\`

**Status:** aguardando CI.
