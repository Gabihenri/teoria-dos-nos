# AH.7.539-C15 — construção por sistema de fatores e associatividade

**Data:** 31/12/2026  
**Escopo:** construção da extensão com quociente \(C_2\), dentro do ansatz central de classe dois C15.

## Objetivo

Substituir a dependência de uma enumeração finita de triplas pela construção padrão de uma extensão a partir de uma ação e de um sistema de fatores, deixando claro o argumento de associatividade para elementos arbitrários de \(N_c\).

## Dados

Seja \(N_c\) o grupo de classe dois já definido, seja \(\varphi\in\operatorname{Aut}(N_c)\) a ação auditada em AH.537–AH.538 e ponha
\[
u=z^q t^a.
\]
As condições necessárias são
\[
\varphi^2=\operatorname{Inn}(u),\qquad \varphi(u)=u.
\]
Como \(z\) é central, \(\operatorname{Inn}(u)=\operatorname{Inn}(t^a)\). AH.538 verificou essas identidades nos geradores e, pelo princípio de igualdade de homomorfismos em um conjunto gerador, em todo \(N_c\), para os parâmetros admissíveis do ansatz.

## Construção

Escolha a seção do quociente \(C_2=\{0,1\}\) e o fator normalizado
\[
\alpha(0,0)=\alpha(0,1)=\alpha(1,0)=1,\qquad \alpha(1,1)=u.
\]
A multiplicação candidata em \(N_c\times C_2\) é
\[
(n,e)(m,d)=\bigl(n\,\varphi^e(m)\,\alpha(e,d),\ e+d\pmod 2\bigr).
\]
A associatividade não é inferida por amostragem de elementos. Substituindo a fórmula nos dois lados de
\[
((n,e)(m,d))(\ell,r)=(n,e)((m,d)(\ell,r)),
\]
e separando os oito casos \((e,d,r)\in\{0,1\}^3\), os casos sem dois expoentes consecutivos iguais a 1 são imediatos; os casos não triviais reduzem às duas identidades de compatibilidade:
\[
\varphi^2(x)=u x u^{-1}\quad(x\in N_c),\qquad \varphi(u)=u.
\]
A primeira controla a passagem de duas aplicações de \(\varphi\) para a conjugação por \(u\); a segunda garante a compatibilidade quando o fator \(u\) é transportado pela ação. Assim, as condições verificadas em AH.538 dão a associatividade da lei acima para todos os elementos, não apenas para um conjunto finito de vetores.

A identidade é \((1,0)\), e os inversos existem porque \(\varphi\) é automorfismo e \(u\) é invertível em \(N_c\). Portanto a lei define um grupo com subgrupo normal \(N_c\) e quociente \(C_2\). O elemento \(s=(1,1)\) satisfaz \(s^2=(u,0)\) e \(sns^{-1}=\varphi(n)\).

## Auditoria computacional

O verificador verificadores/ah7539_c15_factor_system_associativity.py percorre os parâmetros binários que passam pelo predicado relacional integral de AH.531 e recalcula exatamente \(\varphi(u)=u\) e \(\varphi^2(t_j)=u t_j u^{-1}\), além de \(\varphi(z)=z\). A extensão dessas identidades a todo \(N_c\) é feita pelo argumento algébrico acima; a enumeração não é usada como prova global de associatividade.

## Classificação e limites

- **Demonstrado estruturalmente, condicional ao ansatz:** as condições de ação e fator acima definem uma extensão de grupo por \(C_2\), com as relações de apresentação indicadas.
- **Verificado computacionalmente:** as condições são satisfeitas pelos parâmetros admissíveis enumerados para M1, M2 e M3.
- **Não demonstrado:** que o ansatz contemple todas as extensões centrais relevantes; que as órbitas anteriores coincidam com classes de cohomologia; ou que a classe de Whitehead de C15 seja nula/determinada.

## Próximo passo

AH.540 deve comparar explicitamente os fatores obtidos por mudanças de seção, identificar a fórmula de cobordo correspondente e separar equivalência de extensões de equivalência apenas sob mudanças de levantamento dos geradores.
