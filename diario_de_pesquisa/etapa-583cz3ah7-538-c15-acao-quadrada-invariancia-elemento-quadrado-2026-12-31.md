# AH.7.538-C15 — ação quadrada e invariância do elemento de quadrado

**Data:** 31/12/2026  
**Escopo:** compatibilidade da ação \(\varphi\) com a relação \(s^2=z^qt^a\), no ansatz central de classe dois C15.

## Objetivo

Verificar, para todos os parâmetros que satisfazem o predicado relacional completo de AH.531, as condições
\[
\varphi^2=\operatorname{Inn}(t^a),\qquad \varphi(t^a)=t^a,
\]
e a fixação de \(z\). A etapa separa explicitamente a igualdade nos geradores da extensão a todo o grupo.

## Método

O verificador \(\texttt{verificadores/ah7538\_c15\_square\_action\_fixed\_square.py}\) reutiliza a lei de grupo e o predicado exato de AH.531. Para cada tripla de parâmetros \((c,b,q)\in\mathbb F_2^{11}\) que passa pelas três condições daquele predicado — preservação dos comutadores, ação quadrada e fixação de \(t^a\) — recalcula:

1. \(\varphi^2(t_j)=t^a t_jt^{-a}\), para cada um dos quatro geradores;
2. \(\varphi(z)=z\);
3. \(\varphi(t^a)=t^a\);
4. consequentemente, \(\varphi(z^qt^a)=z^qt^a\).

Como \(\varphi^2\) e \(\operatorname{Inn}(t^a)\) são homomorfismos e coincidem em \(t_1,\ldots,t_4,z\), coincidem em todo \(N_c\). A igualdade \(\varphi(t^a)=t^a\), junto com \(\varphi(z)=z\), mostra que o elemento que representa \(s^2\) é fixado pela ação.

## Correção de escopo em AH.537

A primeira versão do verificador AH.537 tentou impor preservação dos comutadores a todos os 2048 parâmetros binários, inclusive aos que não satisfazem as relações de conjugação quadrada e fixação de \(t^a\). O CI identificou um contraexemplo dentro desse conjunto irrestrito para M2. Isso não refuta a condição para os parâmetros admissíveis; revela que a auditoria foi aplicada fora do domínio de soluções.

O verificador AH.537 foi corrigido para restringir a checagem aos parâmetros que passam pelo predicado relacional completo de AH.531. A versão inicial e sua falha permanecem no histórico do Git; não são apresentadas como resultado válido.

## Classificação

- **Verificado computacionalmente:** as identidades acima são recalculadas exatamente para todos os parâmetros que satisfazem o predicado completo de AH.531.
- **Demonstrado estruturalmente:** a igualdade entre homomorfismos em um conjunto gerador estende-se a todo \(N_c\).
- **Limite:** a conclusão permanece dentro do ansatz de classe dois e dos parâmetros enumerados; não prova que todas as extensões centrais de C15 estão contempladas.
- **Em aberto:** construção integral explícita da extensão e demonstração da identidade global do fator de seção para cada representante; equivalência por cobordos; completude em \(H^2\); determinação da classe de Whitehead em C15.

## Próximo passo

AH.539 deve examinar a compatibilidade da relação de conjugação com o quadrado de \(s\) em uma construção explícita da extensão, verificando a consistência das formas normais sem tratar a enumeração finita como prova global.
