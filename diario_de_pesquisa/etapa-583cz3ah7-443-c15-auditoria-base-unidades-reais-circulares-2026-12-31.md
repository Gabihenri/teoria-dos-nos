# Etapa 583-CZ.3-AH.7.443-C15 — auditoria da base de unidades reais circulares em condutor 15

**Data:** 31/12/2026  
**Repositório:** \`Gabihenri/teoria-dos-nos\`  
**Branch:** \`main\`  
**Verificador:** \`verificadores/ah7443_c15_corrected_real_unit_basis.py\`

> **Desambiguação editorial:** AH.7.443 já aparece em registros anteriores. Este documento usa o qualificador C15 e corrige especificamente a base de unidades reais do condutor 15.

## 1. Motivo da auditoria

As etapas AH.7.434–436 usaram
\[
\eta_a=\frac{(1-\zeta_{15}^a)(1-\zeta_{15}^{-a})}
{(1-\zeta_{15})(1-\zeta_{15}^{-1})}
\]
e concluíram que \((\eta_2,\eta_4,u_5)\) era uma base integral de \(E(K^+)/\{\pm1\}\). A independência multiplicativa estava corretamente certificada, mas a lista de geradores circulares omitiu as raízes reais normalizadas das unidades ciclotômicas. Por isso, a conclusão de índice 1 para essa família não estava justificada.

Esta etapa corrige a lista de geradores e calcula exatamente o índice da família anterior. Os resultados de independência das etapas anteriores permanecem válidos.

## 2. Unidades reais ciclotômicas normalizadas

Ponha \(\zeta=\zeta_{15}\) e escolha \(\zeta_{30}\) com \(\zeta_{30}^2=\zeta\). Para \(a=2,4,7\), defina
\[
\xi_a=\zeta_{30}^{\,1-a}\frac{1-\zeta^a}{1-\zeta}.
\]
A escolha do fator de raiz da unidade torna \(\xi_a\) real. Além disso,
\[
\xi_a^2=\eta_a.
\]
Em particular, as unidades \(\eta_2,\eta_4,\eta_7\) usadas antes são quadrados de unidades reais circulares; elas não devem substituir os geradores normalizados \(\xi_2,\xi_4,\xi_7\) na lista integral.

Com
\[
\theta=\zeta+\zeta^{-1},\qquad
q(\theta)=\theta^4-\theta^3-4\theta^2+4\theta+1=0,
\]
as expressões exatas são
\[
\boxed{\begin{aligned}
\xi_2&=\theta^3+\theta^2-3\theta-2,\\
\xi_4&=2\theta^3+\theta^2-6\theta-1,\\
\xi_7&=\theta^3+\theta^2-2\theta-1.
\end{aligned}}
\]
A unidade do divisor 5 permanece
\[
u_5=\theta^3-3\theta+1.
\]

## 3. Identidades exatas

A aritmética em \(\mathbb Z[\theta]\cong\mathbb Z[X]/(q(X))\) verifica
\[
\xi_2^2=\eta_2,\qquad
\xi_4^2=\eta_4,\qquad
\xi_7^2=\eta_7,
\]
e
\[
\boxed{\xi_4u_5^2=\xi_2\xi_7.}
\]
Os determinantes das matrizes de multiplicação (normas algébricas) de \(\xi_2,\xi_4,\xi_7,u_5\) são todos \(+1\). Assim, os quatro elementos são unidades de \(\mathcal O_{K^+}\).

A relação elimina \(\xi_7\):
\[
\xi_7=\xi_4u_5^2\xi_2^{-1}.
\]
Portanto o grupo circular real é gerado por
\[
-1,\ \xi_2,\ \xi_4,\ u_5,
\]
quando se usa a definição normalizada de unidades circulares reais e se incluem as contribuições dos divisores próprios do condutor.

## 4. Base integral corrigida

A etapa AH.7.429 estabeleceu \(h(K^+)=1\) e índice de Sinnott 1 para o grupo circular real completo. Com a lista correta da seção 3, segue que
\[
E(K^+)=\langle-1,\xi_2,\xi_4,u_5\rangle.
\]

A independência de \((\eta_2,\eta_4,u_5)\) foi certificada por intervalo na AH.7.435. Como \(\eta_2=\xi_2^2\) e \(\eta_4=\xi_4^2\), a matriz de logaritmos de \((\xi_2,\xi_4,u_5)\) tem determinante igual a um quarto do determinante anterior. O intervalo continua estritamente negativo, logo as três unidades são multiplicativamente independentes.

Como o posto de \(E(K^+)/\{\pm1\}\) é 3, concluímos
\[
\boxed{
E(K^+)/\{\pm1\}
=\langle\xi_2,\xi_4,u_5\rangle
\cong\mathbb Z^3.
}
\]
A base integral correta é \((\xi_2,\xi_4,u_5)\), não \((\eta_2,\eta_4,u_5)\).

Na base corrigida, o subgrupo antigo gerado por \((\eta_2,\eta_4,u_5)=(\xi_2^2,\xi_4^2,u_5)\) tem índice
\[
\boxed{4}
\]
em \(E(K^+)/\{\pm1\}\), pois sua matriz de coordenadas é \(\operatorname{diag}(2,2,1)\).

## 5. Reduções úteis para a colagem C15

As reduções das unidades normalizadas também explicam a lacuna observada na imagem externa:
- em \(D=\mathbb F_{25}\), \(\bar\xi_2=1\), \(\bar\xi_4=-1\), \(\bar u_5=3\);
- em \(\mathbb F_{81}\), com \(y=1+x\), \(\bar\xi_2=y^5\), \(\bar\xi_4=1\), \(\bar u_5=y^{15}\).

Em particular, \(\bar\xi_2=y^5\) tem ordem 8 e não pertence ao subgrupo \(\langle y^{10}\rangle\) gerado pela imagem de \(\eta_2=\xi_2^2\). Essa unidade é uma direção que não aparecia quando se usavam apenas os quadrados \(\eta_2,\eta_4\).

A compatibilidade de \(\xi_2\) no pullback interno é direta, pois sua redução em \(D\) é 1; assim \((1,\xi_2)\) define uma unidade de \(B\). Sua imagem externa é \((1,y^5)\). Este elemento, junto com as raízes da unidade compatíveis, fornece o gerador que faltava para alcançar \(\langle y\rangle\) no fator \(\mathbb F_{81}\).

## 6. Correções documentais e alcance

Esta etapa supersede a afirmação das AH.7.435–436 de que \((\eta_2,\eta_4,u_5)\) era uma base integral. Permanecem válidos:
- a identidade exata \(\eta_4u_5^4=\eta_2\eta_7\);
- a certificação de independência multiplicativa de \((\eta_2,\eta_4,u_5)\);
- a descrição da classe residual \(F_3^{(4)}\) como unidade integral e sua não trivialidade de ordem infinita em \(\operatorname{Wh}(C_{15})\);
- os cálculos de levantamentos das AH.7.438–442 para a família específica gerada por \(\eta_2,\eta_4,u_5\).

Devem ser corrigidas:
1. a base de unidades reais: substituir \((\eta_2,\eta_4,u_5)\) por \((\xi_2,\xi_4,u_5)\);
2. o índice da família antiga: é 4, não 1;
3. as coordenadas do fator real \(\eta_4\): na base corrigida, \(\eta_4=\xi_4^2\) tem coordenadas \((0,2,0)\), não \((0,1,0)\).

Esta correção não produz ainda uma base integral de \(\operatorname{Wh}(C_{15})\). A imagem completa de \(K_1(B)\), a colagem externa e as coordenadas da torção residual devem continuar sendo tratadas separadamente.

## 7. Verificação

O verificador \`verificadores/ah7443_c15_corrected_real_unit_basis.py\` usa aritmética inteira exata em \(\mathbb Z[X]/(q)\) e eliminação de Bareiss para:
- verificar os três quadrados \(\xi_a^2=\eta_a\);
- verificar \(\xi_4u_5^2=\xi_2\xi_7\);
- calcular as quatro normas algébricas, todas iguais a \(+1\).

A independência é herdada da certificação intervalar AH.7.435 por escala exata de duas colunas do determinante logarítmico. A aprovação remota da CI específica deve ser verificada separadamente.

Não se faz alegação de originalidade ou prioridade.
