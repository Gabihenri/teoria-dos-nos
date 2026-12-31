# Etapa 583-CZ.3-AH.7.412 — base circular integral e torção em C13

**Data:** 31/12/2026  
**Escopo:** conclusão da identificação explícita das unidades circulares para o caso \(C_{13}\), usando o número de classes da etapa 411 e sem repetir o cálculo de cadeia da etapa 410.

## 1. Geradores circulares

Ponha \(\zeta=\zeta_{13}\) e, para \(a=2,\ldots,6\), defina
\[
\varepsilon_a=
\frac{\zeta^{7a}-\zeta^{-7a}}{\zeta^7-\zeta^{-7}},
\]
pois \(2^{-1}\equiv7\pmod{13}\). Esses são os cinco geradores circulares padrão do subcampo real, módulo sinais.

Defina também
\[
\alpha_k=\zeta^k+\zeta^{-k},\qquad k=1,\ldots,6.
\]

## 2. Identidades algébricas exatas

Em \(\mathbb Z[\zeta_{13}]\), verificam-se:
\[
\begin{aligned}
\alpha_1&=\varepsilon_2^{-1}\varepsilon_4,\\
\alpha_2&=-\varepsilon_4^{-1}\varepsilon_5,\\
\alpha_3&=-\varepsilon_6^{-1},\\
\alpha_4&=-\varepsilon_3\varepsilon_5^{-1},\\
\alpha_5&=\varepsilon_3^{-1}\varepsilon_6,\\
\alpha_6&=\varepsilon_2.
\end{aligned}
\]
As identidades foram verificadas reduzindo ambos os lados módulo \(\Phi_{13}(t)\). Os sinais são unidades triviais e não afetam as classes em \(\operatorname{Wh}(C_{13})\).

A matriz cujas colunas são as coordenadas de \(\alpha_1,\ldots,\alpha_5\) na base circular \((\varepsilon_2,\varepsilon_3,\varepsilon_4,\varepsilon_5,\varepsilon_6)\) é
\[
M_{13}=
\begin{pmatrix}
-1&0&0&0&0\\
0&0&0&1&-1\\
1&-1&0&0&0\\
0&1&0&-1&0\\
0&0&-1&0&1
\end{pmatrix}.
\]
O cálculo inteiro dá
\[
\boxed{\det M_{13}=-1}.
\]
Portanto, \(\alpha_1,\ldots,\alpha_5\) também formam uma base integral, e \(\alpha_6=\varepsilon_2\) é redundante como sexto elemento, não um sexto gerador independente.

## 3. Expressão ciclotômica de \(F_3\)

Para o mapa da etapa 410,
\[
F_3(t)=1-t^2+t^4-t^6+t^8-t^{10}+t^{12}.
\]
A identidade exata em \(\mathbb Z[\zeta_{13}]\) é
\[
\boxed{F_3(\zeta)=\zeta^6\varepsilon_2^2\varepsilon_4^{-1}}.
\]
Como \(\zeta^6\) representa uma unidade trivial na passagem para \(\operatorname{Wh}(C_{13})\), resulta
\[
[F_3]=[\varepsilon_2]^2[\varepsilon_4]^{-1}.
\]
Pela convenção de torção fixada nas etapas anteriores,
\[
\tau(f)=[F_3]^{-1}
=[\varepsilon_2]^{-2}[\varepsilon_4].
\]
Logo, na base circular ordenada \((\varepsilon_2,\varepsilon_3,\varepsilon_4,\varepsilon_5,\varepsilon_6)\), as coordenadas são
\[
\boxed{(-2,0,1,0,0)}.
\]

Na base \((\alpha_1,\ldots,\alpha_5)\), resolvendo \(M_{13}v_\alpha=v_\varepsilon\), obtém-se
\[
\boxed{v_\alpha=(-2,-1,0,-1,-1)}.
\]

## 4. Comparação dos três primos

| Grupo | Posto de \(\operatorname{Wh}(C_p)\) | Base circular | Vetor de torção |
|---|---:|---|---|
| \(C_7\) | 2 | \(\alpha,\beta\) | \((2,1)\) na convenção já registrada |
| \(C_{11}\) | 4 | requer revisão da etapa 408/409 | não usar ainda como dado comparativo |
| \(C_{13}\) | 5 | \(\varepsilon_2,\ldots,\varepsilon_6\) | \((-2,0,1,0,0)\) |

**Ressalva de auditoria:** a comparação com \(C_{11}\) fica suspensa até uma revisão independente das identidades de unidades circulares e da matriz registrada nas etapas 408–409. O resultado C13 não depende dessa revisão. Também não se infere fórmula geral a partir de dois casos confiáveis.

## 5. Verificação computacional

O arquivo \`simulacoes/torcao_whitehead_lens_13.py\` verifica exatamente, módulo \(\Phi_{13}\):
- as seis identidades entre \(\alpha_k\) e \(\varepsilon_a\);
- \(\det M_{13}=-1\);
- \(F_3(\zeta)=\zeta^6\varepsilon_2^2\varepsilon_4^{-1}\);
- as coordenadas \((-2,0,1,0,0)\) da torção na base circular.

O bloco foi acrescentado ao verificador; não se declara execução integral do arquivo nem CI remota.

## 6. Estado epistemológico

- \(h(K^+)=1\): demonstrado na etapa 411.
- Índice das unidades circulares: 1, pelo teorema para condutor primo.
- Mudança de base circular: identidades algébricas exatas e determinante \(-1\).
- Base integral de \(\operatorname{Wh}(C_{13})\): identificada.
- Torção em coordenadas integrais: calculada.
- Comparação C11: suspensa até correção independente.
- Fórmula geral em \(p\): conjectura não estabelecida; não reivindicada.
