# Etapa 583-CZ.3-AH.7.411 — número de classes do subcampo real de Q(ζ₁₃)

**Data:** 31/12/2026  
**Escopo:** terceiro caso primo da comparação de torção; não reabre os cálculos de cadeia da etapa 410.

## 1. Corpo e polinômio mínimo

Seja
\[
K^+=\mathbb Q(\zeta_{13}+\zeta_{13}^{-1}),
\qquad \theta=\zeta_{13}+\zeta_{13}^{-1}.
\]
Então \([K^+:\mathbb Q]=6\), e o polinômio mínimo de \(\theta\) é
\[
f(X)=X^6+X^5-5X^4-4X^3+6X^2+3X-1.
\]
O discriminante do corpo real ciclotômico de condutor primo 13 é
\[
\operatorname{disc}(K^+)=13^5=371293.
\]

## 2. Limite de Minkowski

Como \(K^+\) é totalmente real de grau 6, todo ideal de classe contém um ideal integral não nulo de norma no máximo
\[
B_M=\frac{6!}{6^6}\sqrt{13^5}
=\frac{5}{324}\sqrt{371293}
\approx9.40337<10.
\]
Logo, para demonstrar \(h(K^+)=1\), basta excluir ideais primos de normas racionais \(2,3,5,7\), pois qualquer ideal de norma até \(B_M\) possui um ideal primo divisor de norma também até \(B_M\).

## 3. Graus residuais e exclusão de normas pequenas

A fatoração de \(f\) módulo os primos abaixo do limite é:
- módulo 2: irreducível de grau 6;
- módulo 3: produto de dois fatores irreducíveis de grau 3;
- módulo 5: produto de três fatores irreducíveis de grau 2;
- módulo 7: irreducível de grau 6.

Como o discriminante só é divisível por 13, esses primos não ramificam. Os graus dos fatores dão os graus residuais:
\[
f_2=6,\quad f_3=3,\quad f_5=2,\quad f_7=6.
\]
Portanto, os menores ideais primos acima desses racionais têm normas, respectivamente,
\[
2^6=64,\quad3^3=27,\quad5^2=25,\quad7^6.
\]
Todas são maiores que \(B_M\). Não existe ideal primo de norma até \(B_M\), e assim o único ideal integral com norma no limite de Minkowski é o ideal unitário.

Concluímos:
\[
\boxed{h(K^+)=1}.
\]

## 4. Consequência e limite

Pelo teorema do índice das unidades circulares para condutor primo, o índice do grupo de unidades circulares no grupo de unidades reais é o número de classes do subcampo real. Portanto, neste caso, o índice é 1.

Isso estabelece que as unidades circulares geram o grupo completo de unidades reais módulo sinais. **Ainda não identifica** uma base específica entre os elementos \(\alpha_k=\zeta^k+\zeta^{-k}\), nem calcula as coordenadas da torção \([F_3]^{-1}\). A etapa seguinte deve determinar a mudança de base integral entre os geradores circulares padrão e a família \(\alpha_k\), sem inferir unimodularidade apenas pelo posto.

## 5. Verificação computacional

O verificador \`simulacoes/torcao_whitehead_lens_13.py\` recebeu um bloco que checa:
- o polinômio mínimo e sua irredutibilidade módulo 2 e 7;
- os graus dos fatores módulo 3 e 5;
- o discriminante \(13^5\);
- a desigualdade \(B_M^2<100\).

As fatorações modulares e as desigualdades foram conferidas simbolicamente. Não se declara execução integral do script nem CI remota.

## 6. Estado epistemológico

- Polinômio mínimo: estabelecido.
- Discriminante: \(13^5\).
- Número de classes \(h(K^+)=1\): demonstrado pelo limite de Minkowski e pelos graus residuais.
- Índice das unidades circulares: 1, pelo teorema de unidades circulares para condutor primo.
- Base integral explícita em termos dos \(\alpha_k\): em aberto.
- Coordenadas integrais de \(\tau(f)\) em \(\operatorname{Wh}(C_{13})\): em aberto.

## Referências

- L. C. Washington, *Introduction to Cyclotomic Fields*, 2nd ed., Springer — unidades circulares e índice de unidades.
- J. Neukirch, *Algebraic Number Theory* — limite de Minkowski.
- Davis e Kirk, *Lecture Notes in Algebraic Topology*, §11.6 — mapas celulares e torção de Whitehead.
