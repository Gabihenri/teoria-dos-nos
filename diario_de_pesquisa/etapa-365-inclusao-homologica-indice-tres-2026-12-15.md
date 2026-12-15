# Etapa 365 — Inclusão homológica de índice três no recobrimento cíclico — 15/12/2026

## Resultado principal

A sequência exata de grupos da Etapa 364 permite aplicar a sequência de cinco termos da homologia de grupos. Isso refina uma afirmação homológica anterior e fornece um teste integral preciso para o número de ligação três.

Para o recobrimento regular não ramificado
\[
1\to\pi_1(\widetilde X)\to\pi_1(X)\to C_3\to1,
\]
a sequência de baixa dimensão, com coeficientes \(\mathbb Z\), é
\[
H_2(C_3;\mathbb Z)\to
H_1(\widetilde X;\mathbb Z)_{C_3}\to
H_1(X;\mathbb Z)\to
H_1(C_3;\mathbb Z)\to0.
\]
Como \(H_2(C_3;\mathbb Z)=0\) e \(H_1(C_3;\mathbb Z)=\mathbb Z/3\), obtemos:
\[
\boxed{
0\to H_1(\widetilde X;\mathbb Z)_{C_3}
\to H_1(X;\mathbb Z)
\to\mathbb Z/3\to0.
}
\]

## 1. Grupos e bases

O exterior levantado tem quatro componentes:
\[
H_1(\widetilde X;\mathbb Z)\cong
\mathbb Z\langle\mu_1,\mu_2,\mu_3,\mu_A\rangle.
\]
A ação cíclica permuta \(\mu_1,\mu_2,\mu_3\) e fixa \(\mu_A\). Logo:
\[
H_1(\widetilde X;\mathbb Z)_{C_3}
\cong\mathbb Z\langle\mu_L,\mu_A\rangle,
\]
onde \(\mu_L\) é a classe comum dos três meridianos regulares.

O exterior do par quociente tem dois componentes, então
\[
H_1(X;\mathbb Z)\cong
\mathbb Z\langle\bar\mu_L,\bar\mu_A\rangle.
\]

## 2. Aplicação induzida pela inclusão do subgrupo

A aplicação do recobrimento sobre os meridianos tem graus distintos:
- o meridiano de um componente regular levantado mapeia ao meridiano do nó quociente com grau um;
- o meridiano do eixo levantado dá três voltas no meridiano do eixo quociente.

Assim, nas bases acima, a inclusão dos coinvariantes em \(H_1(X)\) é:
\[
\boxed{
\begin{pmatrix}
1&0\\
0&3
\end{pmatrix}.
}
\]
Seus fatores invariantes de Smith são \(1,3\), e seu índice é três. O cokernel é \(\mathbb Z/3\), exatamente como exige a sequência de cinco termos.

## 3. Compatibilidade com o número de ligação

O gerador longitudinal do eixo levantado, Etapa 338, tem classe
\[
(1,1,1)
\]
na homologia do exterior Borromeano. Ao passar aos coinvariantes, sua classe é
\[
3\mu_L.
\]
A imagem no exterior quociente é, portanto,
\[
3\bar\mu_L,
\]
que é precisamente a classe homológica da longitude do eixo quociente quando o número de ligação absoluto é três.

Essa é uma verificação integral independente da coerência entre:
- a classe longitudinal calculada na Etapa 338;
- a ação cíclica no recobrimento;
- o número de ligação da Etapa 363.

## 4. Correção explícita da Etapa 364

A Etapa 364 dizia informalmente que os coinvariantes “concordam” com \(H_1(X)\). A formulação exata é mais forte e mais precisa: os coinvariantes **injetam como sub-rede de índice três**, e o quociente é \(\mathbb Z/3\).

Portanto não há igualdade canônica entre esses grupos; há uma inclusão de índice finito:
\[
H_1(\widetilde X)_{C_3}
\hookrightarrow H_1(X).
\]
A correção está registrada aqui e no certificado da Etapa 365.

## 5. O que isso não resolve

A homologia não determina o grupo fundamental nem o tipo isotópico do enlace. Em particular, não prova que o par de unknots com número de ligação três seja \(T(2,6)\). Ainda precisamos do grupo periférico não abeliano ou de um diagrama equivariantes explícito.

## Reprodutibilidade

- Script: scripts/borromean_stage365_homology_transfer_index_three.py
- Certificado: certificados/borromean_stage365_homology_transfer_index_three.json
- CI: .github/workflows/borromean-stage365.yml

**Classificação:** sequência de cinco termos e índice três calculados exatamente; consistência homológica do número de ligação confirmada; tipo completo do enlace permanece em aberto.

## Verificação CI

A CI dedicada concluiu com `success`: [execução 49501143935](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49501143935). O certificado confirma a sequência exata, a matriz de inclusão \(\mathrm{diag}(1,3)\), fatores invariantes de Smith \([1,3]\) e índice três.
