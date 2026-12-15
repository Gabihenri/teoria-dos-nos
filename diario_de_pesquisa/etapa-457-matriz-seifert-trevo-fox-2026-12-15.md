# Etapa 457 — matriz de Seifert e cálculo de Fox para o trevo — 15/12/2026

## 1. Objetivo

Construir o polinômio de Alexander por uma superfície de Seifert e comparar com um cálculo independente pela apresentação de Wirtinger e derivadas de Fox. O exemplo é o trevo direito, escolhido por ter gênero um e uma matriz de Seifert de ordem dois.

## 2. Convenção

Para uma superfície de Seifert orientada \(F\) e uma base \(c_1,\ldots,c_{2g}\) de \(H_1(F;\mathbb Z)\), definimos
\[
V_{ij}=\operatorname{lk}(c_i^+,c_j),
\]
onde \(c_i^+\) é o deslocamento positivo de \(c_i\) na direção normal determinada pela orientação de \(F\). Nesta etapa usamos
\[
\Delta_K(t)\doteq\det(V-tV^T),
\]
com \(\doteq\) significando igualdade até unidade \(\pm t^k\).

## 3. Superfície e matriz do trevo

Uma superfície de Seifert de gênero um para o trevo direito pode ser construída como o encadeamento orientado de duas bandas torcidas positivas (a superfície obtida pelo algoritmo de Seifert para o diagrama padrão também tem gênero um). Escolhendo uma base orientada de ciclos centrais das bandas e a convenção de deslocamento acima, a matriz é
\[
V=\begin{pmatrix}1&0\\-1&1\end{pmatrix}.
\]
A parte antissimétrica satisfaz
\[
V-V^T=\begin{pmatrix}0&1\\-1&0\end{pmatrix},
\qquad \det(V-V^T)=1,
\]
como se espera para a forma de interseção de uma superfície conexa de gênero um com uma única fronteira.

Calculamos:
\[
V-tV^T=
\begin{pmatrix}
1-t&t\\
-1&1-t
\end{pmatrix},
\]
e portanto
\[
\boxed{\Delta_{3_1}(t)\doteq t^2-t+1.}
\]
A avaliação em \(t=1\) é 1. Multiplicando por \(t^{-1}\), obtemos a forma simétrica
\[
\boxed{\Delta_{3_1}^{\mathrm{sym}}(t)=t-1+t^{-1}.}
\]
Ela satisfaz \(\Delta(t^{-1})=\Delta(t)\) e \(\Delta(1)=1\).

## 4. Comparação independente por Fox

Usamos a apresentação de Wirtinger
\[
G=\langle a,b\mid aba=bab\rangle
\]
e o relator
\[
r=aba(bab)^{-1}=aba\,b^{-1}a^{-1}b^{-1}.
\]
Na abelianização de um nó, ambos os meridianos vão a \(t\). Com a convenção de derivada de Fox à direita já fixada no repositório,
\[
D_j(uv)=D_j(u)v+D_j(v),\qquad D_j(g^{-1})=-g^{-1}D_j(g)
\]
na escrita de coeficientes adotada para esta matriz, a avaliação direta dá
\[
\alpha(D_a(r))=t^{-3}(t^2-t+1),\qquad
\alpha(D_b(r))=-t^{-3}(t^2-t+1).
\]
Logo o máximo divisor comum, até unidade de Laurent, é
\[
\Delta_{3_1}(t)\doteq t^2-t+1,
\]
em concordância com a construção por Seifert.

A convenção de Fox usada aqui é explicitada operacionalmente no script pela regra do sufixo e pela avaliação \(g\mapsto t\). A apresentação é a usual do trevo; não inferimos a equivalência geral das duas definições a partir de um único exemplo.

## 5. Verificações exatas

O script usa SymPy para verificar:
1. \(\det(V-tV^T)=t^2-t+1\);
2. unimodularidade da parte antissimétrica;
3. \(\Delta(1)=1\);
4. reciprocidade/simetria;
5. as duas derivadas de Fox abelianizadas;
6. igualdade dos polinômios de Seifert e Fox até unidade;
7. forma simétrica \(t-1+t^{-1}\).

Todas as operações são simbólicas exatas.

## 6. Limites

- O cálculo é para o trevo e uma base especificada; não é ainda uma prova da independência da superfície de Seifert.
- A comparação de um exemplo não prova a equivalência geral entre a construção por matriz de Seifert e a construção via módulo de Alexander.
- A invariância geral da matriz de Seifert requer mostrar que mudanças de superfície/base alteram a matriz por operações que preservam o determinante até unidade; isso será tratado na etapa seguinte.
- A auditoria bibliográfica permanece preliminar; não há alegação de originalidade ou prioridade.

## 7. Próxima etapa

Etapa 458 — independência da superfície de Seifert: mudanças de base, adição/remoção de bandas (movimentos de S-equivalência), congruências e estabilizações; provar a invariância de \(\det(V-tV^T)\) até \(\pm t^k\). Em seguida, ampliar a comparação com Fox e iniciar Jones.

## Arquivos

- Verificador: \`scripts/borromean_stage457_trefoil_seifert_fox.py\`
- Certificado: \`certificados/borromean_stage457_trefoil_seifert_fox.json\`
- Workflow: \`.github/workflows/borromean-stage457.yml\`

**Status:** aguardando CI.
