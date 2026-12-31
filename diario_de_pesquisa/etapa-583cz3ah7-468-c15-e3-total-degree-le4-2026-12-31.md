# Etapa 583-CZ.3-AH.7.468-C15 — compilação da página \(E_3\) até grau total 4

**Data:** 31/12/2026  
**Modelos:** três quocientes afins \(M_i=T_i^4/\langle f_i\rangle\) de AH.7.453–457  
**Verificador novo:** \`verificadores/ah7468_c15_e3_total_degree_le4.py\`

## 1. Objetivo e convenção

Para a sequência de Cartan–Leray,
\[
E_2^{p,q}=H^p(C_2,\Lambda^qT_i^*)\Longrightarrow H^{p+q}(M_i;\mathbb Z),
\]
a página seguinte é
\[
E_3^{p,q}=\ker(d_2^{p,q})/\operatorname{im}(d_2^{p-2,q+1}).
\]
Esta etapa compila os termos com \(p+q\leq4\). Os cálculos de Smith são integrais; os grupos de ordem dois não são inferidos apenas por redução módulo 2.

## 2. Diferenciais adicionais calculados

Além das aplicações das AH.7.458–467, foram calculadas as contrações:
\[
d_2^{0,2}:H^0(C_2,\Lambda^2T_i^*)\to H^2(C_2,T_i^*),
\]
\[
d_2^{2,2}:H^2(C_2,\Lambda^2T_i^*)\to H^4(C_2,T_i^*),
\qquad
d_2^{2,3}:H^2(C_2,\Lambda^3T_i^*)\to H^4(C_2,\Lambda^2T_i^*).
\]
As ordens das imagens são:
\[
\begin{array}{c|ccc}
& M_1&M_2&M_3\\\hline
|\operatorname{im}d_2^{0,2}|&2&1&1\\
|\operatorname{im}d_2^{2,2}|&2&1&1\\
|\operatorname{im}d_2^{2,3}|&2&1&1
\end{array}
\]
Os mapas são bem definidos nos quocientes integrais. A verificação reproduz os módulos fonte/alvo por Smith e calcula a ordem da imagem dos geradores de Smith.

## 3. Página \(E_3\), graus totais até 4

A tabela mostra os termos não nulos; \(0\) significa grupo trivial. A notação \(2\mathbb Z\) identifica o subgrupo de índice dois da cópia de \(\mathbb Z\), não um grupo de torção.

| Bidegrau | \(M_1\) | \(M_2\) | \(M_3\) | Justificativa principal |
|---|---|---|---|---|
| \((0,0)\) | \(\mathbb Z\) | \(\mathbb Z\) | \(\mathbb Z\) | invariantes constantes |
| \((0,1)\) | \(\mathbb Z^2\) | \(\mathbb Z^2\) | \(\mathbb Z^2\) | núcleo de \(d_2^{0,1}\), índice 2 |
| \((0,2)\) | \(\mathbb Z^2\) | \(\mathbb Z^2\) | \(\mathbb Z^2\) | núcleo de \(d_2^{0,2}\); índice 2 apenas em M1 |
| \((1,1)\) | \((\mathbb Z/2)^2\) | \(\mathbb Z/2\) | \(\mathbb Z/2\) | \(d_2^{1,1}=0\), sem entrada |
| \((0,3)\) | \(\mathbb Z^2\) | \(\mathbb Z^2\) | \(\mathbb Z^2\) | núcleo de \(d_2^{0,3}\); índice 2 apenas em M1 |
| \((1,2)\) | \((\mathbb Z/2)^2\) | \(\mathbb Z/2\) | \(\mathbb Z/2\) | núcleo de \(d_2^{1,2}\), sobrejetivo |
| \((0,4)\) | \(2\mathbb Z\) | \(2\mathbb Z\) | \(2\mathbb Z\) | núcleo de \(d_2^{0,4}\) |
| Demais \(p+q\leq4\) | \(0\) | \(0\) | \(0\) | imagem entrante igual ao núcleo de saída, ou grupo \(E_2\) já nulo |

**Nota sobre os termos livres:** para \((0,1)\), o núcleo tem índice 2 nos três modelos. Para \((0,2)\), os índices são \(2,1,1\); para \((0,3)\), também \(2,1,1\). Como grupos abstratos, todos são isomorfos a \(\mathbb Z^2\). Em \((0,4)\), o núcleo é \(2\mathbb Z\cong\mathbb Z\).

## 4. Cancelamentos em bidegraus positivos

A tabela anterior depende dos seguintes cancelamentos:
- \(E_3^{2,1}=0\): em M1, a imagem entrante de \(d_2^{0,2}\) tem ordem 2 e coincide com o núcleo de \(d_2^{2,1}\); em M2 e M3, \(d_2^{2,1}\) é injetivo.
- \(E_3^{2,2}=0\): em M1, a imagem de \(d_2^{0,3}\) e o núcleo de \(d_2^{2,2}\) têm ordem 2; nos outros modelos, o termo \(E_2^{2,2}\) é trivial.
- \(E_3^{2,3}=0\): a imagem de \(d_2^{0,4}\) coincide com o núcleo de \(d_2^{2,3}\), com ordem 2 em cada modelo.
- \(E_3^{3,1}=E_3^{3,2}=E_3^{4,0}=0\): decorre das sobrejetividades e da igualdade entre imagens e núcleos demonstradas nas AH.7.462 e AH.7.467.

## 5. Alcance e ressalvas

Esta é a página \(E_3\), não a cohomologia integral final. Permanecem por examinar diferenciais \(d_r\) com \(r\geq3\) que possam sair de termos de grau total até 4 para graus superiores, assim como extensões aditivas e a estrutura multiplicativa. A tabela não deve ser lida como uma identificação automática de \(H^k(M_i;\mathbb Z)\).

**Demonstrado nesta etapa:** os três novos mapas por contração e Smith; compilação de todos os termos \(E_3^{p,q}\) com \(p+q\leq4\), usando os resultados anteriores.

**Em aberto:** diferenciais posteriores que incidam nesses termos, extensões aditivas, produtos integrais e anel de cohomologia.
