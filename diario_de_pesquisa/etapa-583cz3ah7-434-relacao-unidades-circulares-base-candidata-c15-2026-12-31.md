# Etapa 583-CZ.3-AH.7.434 — relação exata entre unidades circulares e candidato a base em condutor 15

**Data:** 31/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## 1. Objetivo

A AH.7.433 localizou a classe residual no componente real de condutor 15. Esta etapa retoma somente os geradores circulares já estabelecidos na AH.7.430 e procura reduzir a lista redundante \(u_5,\eta_2,\eta_4,\eta_7\) a três geradores. Não se repete a prova do índice de Sinnott nem as reduções de colagem.

Ponha
\[
\theta=\zeta_{15}+\zeta_{15}^{-1},\qquad
q(X)=X^4-X^3-4X^2+4X+1.
\]
O polinômio \(q\) é o polinômio mínimo de \(\theta\), logo
\[
\mathcal O_{K^+}=\mathbb Z[\theta],
\quad K^+=\mathbb Q(\zeta_{15})^+.
\]

## 2. Expressões polinomiais exatas

Para \(a\in\{2,4,7\}\), defina
\[
\eta_a=\frac{(1-\zeta_{15}^a)(1-\zeta_{15}^{-a})}
{(1-\zeta_{15})(1-\zeta_{15}^{-1})}.
\]
Usando \(\zeta^n+\zeta^{-n}\) e reduzindo módulo \(q(\theta)\), obtemos:
\[
\boxed{\eta_2=\theta+2,}
\]
\[
\boxed{\eta_4=\theta^3+2\theta^2,}
\]
\[
\boxed{\eta_7=6\theta^3+5\theta^2-15\theta-3.}
\]
A unidade do divisor 5 é
\[
u_5=1+\zeta_{15}^3+\zeta_{15}^{-3}
=\boxed{\theta^3-3\theta+1.}
\]
Os resultantes/minimais calculados têm termo constante 1:
\[
\begin{aligned}
P_{\eta_2}(X)&=X^4-9X^3+26X^2-24X+1,\\
P_{\eta_4}(X)&=X^4-19X^3+81X^2-19X+1,\\
P_{\eta_7}(X)&=X^4-24X^3+26X^2-9X+1,\\
P_{u_5}(X)&=(X^2-X-1)^2.
\end{aligned}
\]
Logo cada elemento tem norma algébrica 1 e é uma unidade.

## 3. Relação multiplicativa exata

A redução polinomial no anel
\[
\mathbb Z[\theta]/(q(\theta))
\]
dá a identidade
\[
\boxed{\eta_4u_5^4=\eta_2\eta_7.}
\]
Assim, a lista de quatro unidades não é independente. Podemos eliminar \(\eta_7\):
\[
\eta_7=\eta_4u_5^4\eta_2^{-1}.
\]
A família candidata reduzida é
\[
\boxed{\{\eta_2,\eta_4,u_5\}.}
\]

## 4. Matriz logarítmica e independência numérica

As quatro raízes reais de \(q\), aproximadas, são
\[
-1.9562952014676113,\quad
-0.2090569265353069,\quad
1.3382612127177164,\quad
1.8270909152852018.
\]
Nas três primeiras embeddings, a matriz de logaritmos absolutos das unidades \((\eta_2,\eta_4,u_5)\) tem determinante numericamente
\[
\boxed{\det L\approx-4.6618207772966843837608689913.}
\]
O valor não nulo em alta precisão é evidência numérica de independência multiplicativa e de posto 3 para a família candidata.

**Ressalva:** esta etapa não apresenta ainda uma certificação por aritmética intervalar do sinal e da separação do determinante de zero. Portanto, a independência é registrada aqui como evidência numérica forte, não como demonstração formal. A identidade multiplicativa da seção 3 e as expressões algébricas das seções 2 são exatas.

## 5. Relação com o grupo completo de unidades

A AH.7.429 (índice de Sinnott) estabeleceu \(h(K^+)=1\) e índice 1 entre unidades reais completas e unidades circulares para o condutor 15, com a convenção de grupo circular ali especificada. A AH.7.430 identificou os geradores circulares relevantes \(u_5,\eta_2,\eta_4,\eta_7\). A relação exata desta etapa mostra que três deles bastam para gerar o mesmo subgrupo.

Para concluir que \((\eta_2,\eta_4,u_5)\) é uma base integral, ainda é necessário certificar sua independência e conferir cuidadosamente que o grupo circular adotado na fórmula de Sinnott coincide com o grupo gerado por essa lista após a remoção da torção. A fórmula de índice, isoladamente, não substitui a demonstração dessas duas afirmações.

## 6. Estado epistemológico

- **Exato:** polinômio mínimo de \(\theta\), expressões polinomiais das quatro unidades, normas 1 e relação \(\eta_4u_5^4=\eta_2\eta_7\).
- **Evidência computacional:** determinante logarítmico não nulo em alta precisão.
- **Pendente:** certificação intervalar do determinante e homologação de \((\eta_2,\eta_4,u_5)\) como base integral do grupo completo de unidades.
- **Consequência ainda não autorizada:** não atribuímos ainda coordenadas inteiras finais à torção residual.

Não houve CI remota nesta etapa.

## 7. Referências e encadeamento editorial

- R. Kučera, *Circular units in a cyclotomic field*, para definição dos grupos circulares e fórmula de índice de Sinnott: https://www.avcr.cz/export/sites/avcr.cz/cs/veda-a-vyzkum/.content/dsc/dsc-teze/kucera_teze_dsc.pdf.
- R. Sharifi, *Iwasawa Theory*, Teorema 4.3.4: https://math.ucla.edu/~sharifi/notes/iwasawa-ch04.html.
- Etapas AH.7.429–433 deste repositório.

Complementa o capítulo 30 como seção sobre a redução dos geradores circulares. O capítulo deve chamar \((\eta_2,\eta_4,u_5)\) de **base candidata**, até a certificação integral.
