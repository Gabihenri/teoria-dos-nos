# Etapa 583-CZ.3-AH.7.457-C15 — modelo afim livre e página E2 de Cartan–Leray

**Data:** 31/12/2026  
**Repositório:** \`Gabihenri/teoria-dos-nos\`  
**Branch:** \`main\`  
**Verificador:** \`verificadores/ah7457_c15_cartan_leray_e2.py\`

## 1. Objetivo

A AH.7.456-C15 determinou o anel de cohomologia racional, mas não o anel integral. Para não inferir produtos de classes de torção apenas a partir dos grupos abelianos, construímos um modelo geométrico explícito e iniciamos a sequência espectral de Cartan–Leray.

## 2. Realização como quociente livre de um toro

Seja \(T_i\cong\mathbb Z^4\) a rede completa de translações da AH.7.453-C15, e seja \(H_i\) a matriz da holonomia efetiva da AH.7.454-C15. Em cada uma das três bases, o vetor \(a_i\) que representa \(R^2\) é o vetor primitivo fixo denominado \(e_3\):
\[
a_1=(0,0,1,0),\quad a_2=(0,1,0,0),\quad a_3=(0,1,0,0).
\]
Temos \(H_i a_i=a_i\), \(H_i^2=I\), e
\[
a_i\notin(I+H_i)T_i.
\]

Defina a aplicação afim do toro \(T_i\otimes\mathbb R/T_i\):
\[
f_i([x])=[H_i x+a_i/2].
\]
Ela é bem definida, e
\[
f_i^2([x])=[x+(I+H_i)a_i/2]=[x+a_i]=[x].
\]
Logo \(f_i\) é uma involução.

Ela não tem pontos fixos. De fato, um ponto fixo implicaria
\[
(I-H_i)x=a_i/2-n
\]
para algum \(n\in T_i\). Aplicando \(I+H_i\), obteríamos
\[
(I+H_i)n=a_i,
\]
contradizendo \(a_i\notin(I+H_i)T_i\).

Assim,
\[
M_i\cong (T_i\otimes\mathbb R/T_i)/\langle f_i\rangle
\]
é uma descrição explícita das três variedades planas. O grupo de transformações do recobrimento é precisamente gerado pelas translações \(T_i\) e pela transformação \(x\mapsto H_ix+a_i/2\), cujo quadrado é a translação por \(a_i\).

## 3. Sequência espectral de Cartan–Leray

Para a ação livre de \(C_2=\langle f_i\rangle\) no toro, temos
\[
E_2^{p,q}=H^p(C_2,H^q(T^4;\mathbb Z))
\Longrightarrow H^{p+q}(M_i;\mathbb Z).
\]
A ação em \(H^q(T^4;\mathbb Z)\) é a potência exterior da ação dual \(H_i^T\):
\[
H^q(T^4;\mathbb Z)\cong\Lambda^q T_i^*.
\]
Para um módulo \(A\) com involução \(h\), a cohomologia do grupo cíclico é
\[
H^{2j}(C_2,A)=\ker(h-I)/\operatorname{im}(I+h),\quad j>0,
\]
\[
H^{2j+1}(C_2,A)=\ker(I+h)/\operatorname{im}(h-I).
\]
Em \(p=0\), temos \(H^0(C_2,A)=\ker(h-I)\).

## 4. Página E2 calculada exatamente

A tabela apresenta, para cada \(q\), o posto livre de \(E_2^{0,q}\) e os grupos para \(p>0\) par e ímpar. Os cálculos foram feitos por formas normais de Smith sobre \(\mathbb Z\).

| \(q\) | \(\operatorname{rank}E_2^{0,q}\) | \(p>0\) par, \(M_1\) | \(p\) ímpar, \(M_1\) | \(p>0\) par, \(M_2,M_3\) | \(p\) ímpar, \(M_2,M_3\) |
|---:|---:|---|---|---|---|
| 0 | 1 | \(\mathbb Z/2\) | 0 | \(\mathbb Z/2\) | 0 |
| 1 | 2 | \((\mathbb Z/2)^2\) | \((\mathbb Z/2)^2\) | \(\mathbb Z/2\) | \(\mathbb Z/2\) |
| 2 | 2 | \((\mathbb Z/2)^2\) | \((\mathbb Z/2)^4\) | 0 | \((\mathbb Z/2)^2\) |
| 3 | 2 | \((\mathbb Z/2)^2\) | \((\mathbb Z/2)^2\) | \(\mathbb Z/2\) | \(\mathbb Z/2\) |
| 4 | 1 | \(\mathbb Z/2\) | 0 | \(\mathbb Z/2\) | 0 |

A linha \(p=0\) tem os postos \((1,2,2,2,1)\), conforme os números de Betti da AH.7.455-C15. Os grupos para \(p>0\) são todos de expoente dois; a diferença entre \(M_1\) e \(M_2,M_3\) já aparece na ação integral sobre \(H^q(T^4;\mathbb Z)\).

## 5. O que ainda falta

A página \(E_2\) **não é** a cohomologia integral final. Ainda é necessário determinar:
- os diferenciais \(d_r\) relevantes, começando por \(d_2\);
- os problemas de extensão que produzem os grupos \(H^k(M_i;\mathbb Z)\);
- os produtos multiplicativos na sequência espectral e os produtos cup finais;
- os produtos envolvendo as classes de torção.

A sequência espectral é multiplicativa, mas a página \(E_2\), isoladamente, não autoriza declarar os produtos finais. Em particular, não se conclui aqui o anel integral.

## 6. Verificação e conclusão

O verificador confirma exatamente, por Smith, os grupos \(H^p(C_2,\Lambda^q T_i^*)\) para \(p>0\) e \(0\le q\le4\), além de verificar \(H_i^2=I\), \(H_i a_i=a_i\) e a ausência de pontos fixos da involução afim.

**Demonstrado:** as três variedades são quocientes livres explícitos de \(T^4\) por involuções afins; a página \(E_2\) de Cartan–Leray foi calculada.

**Em aberto:** diferenciais, extensões e estrutura multiplicativa integral. Não se faz alegação de originalidade ou prioridade.
