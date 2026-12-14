# Lei de comparação transversal para o twist parabólico

**Autor:** Leandro Sabino dos Santos  
**Data:** 14/12/2026  
**Estado:** fórmula exata do Lema 6.7 aplicada; deslocamento absoluto do twist continua indeterminado.

## 1. Fórmula correta na convenção de Khovanov

A consulta direta à Seção 6.2 de *Thin links and Conway spheres* confirma que o Lema 6.7, e não o Lema 4.17 da seção de HFT, é a fórmula transversal pertinente. Para duas curvas lineares de inclinações distintas \(s,s'\), a graduação de Floer é:
\[
\delta(\gamma,\gamma')=
\begin{cases}
\delta_-(\gamma')-\delta_{|}(\gamma)-\frac12,
& s\in(\infty,s'),\ s'\in(0,\infty],\\
\delta_-(\gamma')-\delta_{|}(\gamma)-\frac12,
& s\in(s',\infty),\ s'\in[\infty,0),\\
\delta_{|}(\gamma')-\delta_-(\gamma)-\frac12,
& s\in(s',0),\ s'\in[0,\infty),\\
\delta_{|}(\gamma')-\delta_-(\gamma)-\frac12,
& s\in(0,s'),\ s'\in(\infty,0].
\end{cases}
\]
Os intervalos são os intervalos cíclicos da reta projetiva de inclinações, com as convenções expressas no artigo.

Em particular, para \(s=0\) e \(s'=t>0\), a primeira alternativa vale:
\[
\boxed{\delta(\gamma_0,\eta_t)
=\delta_-(\eta_t)-\delta_{|}(\gamma_0)-\frac12.}
\]
Esta é a relação transversal correta para uma curva especial de inclinação zero e uma curva teste de inclinação positiva.

## 2. Ação geométrica do twist nas inclinações

Para
\[
D(x,y)=(x+2y,y),
\]
uma direção de inclinação \(t=dy/dx\) é enviada à direção
\[
f(t)=\frac{t}{1+2t}.
\]
Assim, \(f(0)=0\), e para todo \(t>0\), \(f(t)>0\). Além disso,
\[
f'(t)=\frac{1}{(1+2t)^2}>0.
\]
Portanto, o twist fixa a inclinação zero e preserva a ordem das inclinações positivas.

Transportando simultaneamente as duas curvas:
\[
(\gamma_0,\eta_t)\longmapsto(D\gamma_0,D\eta_t),
\]
o Lema 6.7 fornece:
\[
\delta(D\gamma_0,D\eta_t)
=\delta_-(D\eta_t)-\delta_{|}(D\gamma_0)-\frac12.
\]

## 3. Equação para o deslocamento procurado

Defina
\[
\Delta_D(\gamma_0)=
\delta_{|}(D\gamma_0)-\delta_{|}(\gamma_0)
\]
e
\[
\Delta_D^-(\eta_t)=
\delta_-(D\eta_t)-\delta_-(\eta_t).
\]
Subtraindo as duas expressões transversais:
\[
\boxed{
\delta(D\gamma_0,D\eta_t)-\delta(\gamma_0,\eta_t)
=\Delta_D^-(\eta_t)-\Delta_D(\gamma_0).
}
\]
Esta identidade é exata, desde que os termos sejam calculados com as graduações absolutas e as identificações de geradores induzidas pelo transporte.

## 4. Limite lógico

A identidade não determina \(\Delta_D(\gamma_0)\) sozinha. Para isso, seria necessário conhecer o deslocamento da curva teste e o deslocamento da graduação de Floer sob o mapa induzido por \(D\). A naturalidade não graduada do Teorema 5.2 não basta para declarar que o lado esquerdo é zero.

Logo, não se pode concluir \(\Delta_D(\gamma_0)=0\) por cancelamento formal. O problema foi reduzido a uma comparação entre dois deslocamentos absolutos, que exige cálculo ou um teorema de equivariância graduada.

## 5. Auditoria das convenções

- Foi usada a fórmula do Lema 6.7 da Seção 6.2 (Khovanov).
- O termo constante é \(-1/2\), compatível com o Lema 6.2 da Seção 6.1.
- A transformação de inclinações é \(t\mapsto t/(1+2t)\).
- A função é crescente no intervalo \(t>0\), sem cruzar a inclinação zero.
- Nenhum deslocamento foi suposto nulo.

## 6. Fonte primária

Kotelskiy, A.; Watson, L.; Zibrowius, C. “Thin links and Conway spheres”. *Compositio Mathematica* 160 (2024), Lema 6.7 e prova dos resultados 6.6–6.9. DOI: https://doi.org/10.1112/S0010437X24007152.
