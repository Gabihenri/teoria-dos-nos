# Etapa 583-CZ.3-AH.7.410 — primeiro mapa de cadeia para C13

**Data:** 31/12/2026  
**Repositório:** \`Gabihenri/teoria-dos-nos\`  
**Branch:** \`main\`

## 1. Objetivo

Iniciar o terceiro caso primo, sem pressupor que a estrutura de unidades de \(C_7\) ou \(C_{11}\) se transfira automaticamente. O alvo é construir um mapa celular de grau \(+1\) e identificar a unidade residual no anel de grupo.

## 2. Escolha dos espaços lens

Tomamos
\[
L(13,1)\longrightarrow L(13,10),\qquad a=2.
\]
A condição de equivalência homotópica de grau \(+1\) é satisfeita:
\[
10\cdot 2^2=40\equiv1\pmod{13}.
\]
Além disso, \(10^{-1}\equiv4\pmod{13}\). Como \(10\not\equiv\pm1\pmod{13}\), os parâmetros não satisfazem o critério de homeomorfismo não orientado para \(L(13,1)\).

## 3. Mapa de cadeia

Ponha \(R=\mathbb Z[t]/(t^{13}-1)\) e \(N=1+t+\cdots+t^{12}\). Os diferenciais são
\[
(d_3,d_2,d_1)=(t^2-1,N,t-1)
\]
no domínio e
\[
(d'_3,d'_2,d'_1)=(t-1,N,t^4-1)
\]
no contradomínio.

Uma solução integral de
\[
(t^4-1)F_1=t^2-1
\]
em \(R\) é
\[
F_1=-t-t^2-t^5-t^6-t^9-t^{10}.
\]
Escolhemos \(F_2=F_1\). Com
\[
F_3=(1+t)F_2+N,
\]
obtemos
\[
F_3=1+t^2-t^4+t^6-t^8+t^{10}-t^{12}
\]
(igualdade em \(R\); a forma polinomial reduzida do verificador é \(t^{12}-t^{10}+t^8-t^6+t^4-t^2+1\), a mesma expressão).

As identidades de cadeia são
\[
(t^4-1)F_1=t^2-1,\qquad
(t-1)F_3=(t^2-1)F_2,\qquad NF_2=F_1N.
\]
A augmentação é \(\varepsilon(F_3)=1\), logo o mapa tem grau \(+1\).

## 4. Unidade residual e torção

Um inverso explícito em \(R\) é
\[
F_3^{-1}=t^{12}-t^{11}+t^{10}-t^9+t^8-t^7+t^6-t^5+t^4-t^3+t^2.
\]
A multiplicação \(F_3F_3^{-1}=1\) é uma identidade exata em \(R\).

Com a convenção de torção já fixada nas etapas 403–405, a classe residual é
\[
\tau(f)=[F_3]^{-1}\in\operatorname{Wh}(C_{13}).
\]
Esta etapa ainda **não** converte a classe em coordenadas de uma base integral de unidades. Essa lacuna depende de identificar uma base circular integral e de justificar o índice das unidades no subcampo real de grau 6.

## 5. Verificação computacional

O arquivo \`simulacoes/torcao_whitehead_lens_13.py\` verifica por aritmética polinomial exata:
- a congruência \(10\cdot2^2\equiv1\pmod{13}\);
- as três identidades de mapa de cadeia;
- a augmentação \(1\);
- o inverso integral de \(F_3\) em \(\mathbb Z[C_{13}]\).

O código foi preparado para execução local, mas não se declara aqui execução integral nem CI remota.

## 6. Estado epistemológico e próxima lacuna

- Mapa de cadeia de grau \(+1\): construído algebricamente.
- Unidade residual \(F_3\): inverso integral explícito.
- Classe de torção: identificada como \([F_3]^{-1}\).
- Coordenadas integrais em \(\operatorname{Wh}(C_{13})\): em aberto.
- Índice das unidades circulares no grupo completo de unidades reais: em aberto nesta trilha; não se presume \(h(K^+)=1\) sem demonstração.

## Referência

Davis e Kirk, *Lecture Notes in Algebraic Topology*, §11.6, Teorema 11.35 e equações (11.8)–(11.10).
