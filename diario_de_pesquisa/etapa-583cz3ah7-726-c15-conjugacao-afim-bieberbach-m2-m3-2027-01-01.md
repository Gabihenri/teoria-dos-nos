# AH.7.726-C15 — conjugação afim explícita dos modelos de Bieberbach M2 e M3

**Data:** 2027-01-01  
**Estado:** verificação aritmética exata local aprovada; CI dedicada ainda não apareceu no registro de execuções do GitHub Actions.

## Dados

Usam-se os modelos afins
\[
g_i(x)=H_i x + a_i/2,\qquad x\in\mathbb R^4,
\]
com
\[
H_2=\begin{pmatrix}
-1&0&0&0\\0&1&0&2\\3&0&1&0\\0&0&0&-1
\end{pmatrix},\quad
H_3=\begin{pmatrix}
-1&0&0&0\\0&1&0&2\\3&0&1&1\\0&0&0&-1
\end{pmatrix},\quad
a_2=a_3=(0,1,0,0)^T.
\]
A matriz inteira
\[
P=\begin{pmatrix}
1&0&0&1\\
-3&1&-2&0\\
-3&0&-1&-2\\
0&0&0&1
\end{pmatrix}
\]
tem determinante -1 e inversa inteira
\[
P^{-1}=\begin{pmatrix}
1&0&0&-1\\
-3&1&-2&-1\\
-3&0&-1&1\\
0&0&0&1
\end{pmatrix}.
\]

## Verificações exatas

A aritmética racional/integer certifica:
1. \(P\in GL(4,\mathbb Z)\), com \(PP^{-1}=P^{-1}P=I\);
2. \(H_2^2=H_3^2=I\);
3. \(PH_2=H_3P\);
4. \(Pa_2=a_3\), e \(H_i a_i=a_i\).

Consequentemente,
\[
P\circ g_2=g_3\circ P
\]
em \(\mathbb R^4\), não apenas módulo \(\mathbb Z^4\). Como P é unimodular, também transporta bijetivamente a rede de translações. Para os grupos cristalográficos
\[
\Gamma_i=\langle t_z\ (z\in\mathbb Z^4),\ g_i\rangle,
\]
a aplicação
\[
\varphi(t_z)=t_{Pz},\qquad \varphi(g_2)=g_3
\]
preserva as relações: conjugação das translações pela holonomia e a relação \(g_i^2=t_{a_i}\). A aplicação inversa é dada por \(P^{-1}\), logo \(\varphi\) é um isomorfismo.

## Conclusão e escopo

**Conclusão algébrica:** os grupos de Bieberbach explicitamente codificados como M2 e M3 são isomorfos por conjugação afim integral; a transformação induz uma homeomorfia afim \(\mathbb R^4/\Gamma_2\to\mathbb R^4/\Gamma_3\).

Isso resolve a comparação topológica entre esses dois modelos específicos, mas não classifica M1, não identifica automaticamente outros espaços C15 com esses quocientes e não calcula \(Wh(C_{15})\) nem a torção de Whitehead de um mapa arbitrário. A equivalência afim aqui é explícita e simples; não deve ser confundida com a questão residual da colagem global.

## Reprodutibilidade

- Verificador: `verificadores/ah7726_c15_affine_bieberbach_conjugacy.py`.
- Workflow dedicado: `.github/workflows/ah7726-c15-affine-bieberbach-conjugacy.yml`.
- Teste aritmético local reproduzido nesta etapa: PASS.
- Commits do verificador/workflow: `42ff128fa842e963a1f22ca3794c5bcf36518c31`, `9ff8486f472d7c1d58c2a1d8831bd10130a1309c`.
- Commit de reexecução: `faf94d06b312964863af8e185bfd242560fdbda1`.
- **CI dedicada:** ainda sem execução observável; não declarar homologação por CI até aparecer um run concluído com sucesso.

## Próximo passo

Auditar a identificação dos modelos M2/M3 com o objeto C15 de interesse: verificar os mapas de inclusão/colagem e se a equivalência afim se estende ao par celular e às estruturas de fronteira usadas na construção original. Manter separada a questão de torção de Whitehead.
