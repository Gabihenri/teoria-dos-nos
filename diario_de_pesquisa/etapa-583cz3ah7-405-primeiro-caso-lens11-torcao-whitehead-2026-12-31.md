# Etapa 583-CZ.3-AH.7.405 — primeiro caso comparativo: L(11,1) → L(11,3)

**Data:** 31/12/2026  
**Repositório:** \`Gabihenri/teoria-dos-nos\`  
**Branch:** \`main\`

## 1. Objetivo e escopo

Iniciar a extensão do cálculo explícito de torção de Whitehead para outro primo, sem presumir que a estrutura de unidades ou as coordenadas obtidas para \(C_7\) se transfiram a \(C_{11}\).

Escolhemos \(L(11,1)\to L(11,3)\). A escolha é admissível para uma equivalência homotópica de grau \(+1\), mas não é uma equivalência simples: o critério de Davis–Kirk exige
\[
a^2q'r\equiv1\pmod{11},
\]
com \(q'=3,r=1\). Para \(a=2\), temos \(3\cdot2^2=12\equiv1\pmod{11}\). Já a condição de homeomorfismo não orientado \(q'\equiv\pm q^{\pm1}\) reduz, para \(q=1\), a \(q'\equiv\pm1\); \(3\not\equiv\pm1\pmod{11}\).

Assim, este par fornece um segundo teste genuíno da diferença entre equivalência homotópica e equivalência simples.

## 2. Complexos celulares e convenções

Ponha \(R=\mathbb Z[t]/(t^{11}-1)\) e \(N=1+t+\cdots+t^{10}\). Sob as identificações de anéis de Davis–Kirk, o complexo de origem tem diferenciais
\[
(d_3,d_2,d_1)=(t^2-1,N,t-1),
\]
e o de chegada tem
\[
(d'_3,d'_2,d'_1)=(t-1,N,t^4-1).
\]
Aqui \(r=1\) e \(r'=4\), pois \(3\cdot4\equiv1\pmod{11}\).

## 3. Mapa celular de cadeia

Para \(a=2\), a fórmula (11.8) de Davis–Kirk fornece
\[
F_1=1+t^{4}+t^{8}+t^{12}+t^{16}+t^{20}
=t^9+t^8+t^5+t^4+t+1
\]
em \(R\). Escolhemos \(F_2=F_1\), isto é, \(\xi=0\) na equação (11.9). Pela equação (11.10), tomando \(\varepsilon(\beta)=-1\), obtemos
\[
F_3=(1+t)F_2-N=t^9-t^7+t^5-t^3+t.
\]
A augmentação é \(\varepsilon(F_3)=1\), portanto o mapa tem grau \(+1\). Isso realiza a equivalência homotópica prevista pelo Teorema 11.35.

As identidades de cadeia verificadas em \(R\) são
\[
(t^4-1)F_1=t^2-1,\qquad
(t-1)F_3=(t^2-1)F_2,
\]
e \(NF_2=F_1N\) segue da comutatividade do anel.

## 4. Unidade residual e torção

Um inverso integral explícito é
\[
F_3^{-1}=t^{10}-t^9+t^8-t^7+t^6-t^5+t^4-t^3+t^2.
\]
A multiplicação \(F_3F_3^{-1}=1\) em \(R\) foi verificada por redução polinomial exata. Portanto, após a redução do cone a um complexo elementar, o elemento residual é uma unidade e a torção pode ser representada por
\[
\tau(f)=[F_3]^{-1}\in\operatorname{Wh}(C_{11}),
\]
com a mesma convenção de sinal adotada nas etapas 403–404 (diferencial residual no grau 4).

**Limite importante:** ainda não expressamos \([F_3]\) em uma base integral de \(\operatorname{Wh}(C_{11})\), nem calculamos suas coordenadas ciclotômicas. O fato de \(F_3\) ser unidade em \(\mathbb Z[C_{11}]\) não substitui essa identificação. A não nulidade da torção decorre, independentemente das coordenadas, do teorema de classificação simples de lens: \(L(11,1)\) e \(L(11,3)\) não são homeomorfos, logo esta equivalência não pode ser simples-homotópica.

## 5. Verificação computacional exata

O verificador \`simulacoes/torcao_whitehead_lens_11.py\` checa:
- as duas identidades não triviais de mapa de cadeias;
- a augmentação de \(F_3\);
- o inverso integral de \(F_3\) em \(R\);
- a congruência de homotopia \(3\cdot2^2\equiv1\pmod{11}\);
- a separação da classe de homeomorfismo de \(L(11,1)\).

**Resultado:** as verificações simbólicas exatas locais terminaram com \`OK\`. Não foi executada CI remota.

## 6. Estado e próxima lacuna

- Mapa celular \(L(11,1)\to L(11,3)\), multiplicador \(a=2\), grau \(+1\): construído pelas fórmulas citadas.
- Equações de cadeia e unidade \(F_3\): verificadas exatamente.
- Torção como classe representada por \([F_3]^{-1}\): identificada.
- Coordenadas em uma base integral de \(\operatorname{Wh}(C_{11})\): **em aberto**.
- Comparação com o caso \(C_7\): não autoriza ainda uma fórmula geral em \(p\).

## Referência

James F. Davis e Paul Kirk, *Lecture Notes in Algebraic Topology*, §11.6, Teorema 11.35 e equações (11.8)–(11.10), pp. 350–353. https://webhomes.maths.ed.ac.uk/~v1ranick/papers/davkir.pdf
