# Etapa 214 — Auditoria racional de mildness e correção do alcance integral — 15/12/2026

## 1. Objetivo

Auditar a apresentação de dois relatores obtida na Etapa 213, verificar o certificado combinatório de Anick com convenções explícitas e recalcular os ranks racionais da série central inferior. A etapa também revisa criticamente a conclusão integral da Etapa 211.

## 2. Apresentação e termos iniciais

Com [u,v]=uvu^-1v^-1, a apresentação reduzida é

    G=<a,b,c | r=[a,[c,b^-1]], s=[b,[a,c^-1]]>.

Se A,B,C denotam os termos lineares de Magnus, então in(r)=[A,[B,C]] e in(s)=[B,[C,A]]. Ponha x=A,y=B,z=C. Pela identidade de Jacobi,

    [y,[z,x]] = [z,[y,x]] - [x,[y,z]].

Logo o par inicial pode ser substituído pelo par unimodular rho1=[x,[y,z]], rho2'=[y,[z,x]].

## 3. Certificado de Anick

As expansões associativas são

    rho1 = xyz - xzy - yzx + zyx,
    rho2'= yzx - yxz - zxy + xzy.

Na ordem lexicográfica x>y>z, as palavras líderes são w1=xyz e w2=xzy, ambas com coeficiente +1. Os sufixos próprios não vazios são {z,yz} e {y,zy}; os prefixos próprios são {x,xy} e {x,xz}. Nenhum sufixo próprio coincide com prefixo próprio em qualquer combinação, incluindo auto-sobreposições. Os monômios têm o mesmo comprimento e são distintos, portanto não há inclusões.

Assim, o critério combinatório de Anick, na formulação de Suciu–Wang, aplica-se à apresentação **sobre Q**. A fonte define mildness sobre Q e declara o resultado para os Borromeanos no Exemplo 7.7.

## 4. Série de Hilbert e ranks racionais

    H(t)=1/(1-3t+2t^3).

Escrevendo H(t)=produto_n (1-t^n)^(-phi_n), temos c_n=n[t^n]log H=sum_{d|n} d phi_d. A inversão de Möbius dá phi_n=(1/n)sum_{d|n} mu(n/d)c_d.

| n | h_n=[t^n]H | c_n | phi_n |
|---:|---:|---:|---:|
| 1 | 3 | 3 | 3 |
| 2 | 9 | 9 | 3 |
| 3 | 25 | 21 | 6 |
| 4 | 69 | 57 | 12 |
| 5 | 189 | 153 | 30 |
| 6 | 517 | 417 | 65 |
| 7 | 1413 | 1137 | 162 |
| 8 | 3861 | 3105 | 381 |
| 9 | 10549 | 8481 | 940 |

Portanto, os ranks racionais até peso nove são (3,3,6,12,30,65,162,381,940), e dim_Q((G_9/G_10) tensor Q)=940.

## 5. Revisão da afirmação integral da Etapa 211

A Etapa 211 afirmou que o teste combinatório, por continuar válido após redução módulo qualquer primo, implicaria que o quociente de Lie integral Q_Z=Lie_Z(x,y,z)/(rho1,rho2') é livre de torção. Essa passagem não está justificada pelo argumento apresentado.

Há duas afirmações distintas. A sequência de monômios líderes combinatoriamente livre, com coeficientes unitários, fornece um certificado de não sobreposição e uma base monomial para o quociente associativo correspondente, via redução. Mas a ausência de torção do quociente de Lie integral, e sua identificação integral com gr(G;Z), requerem uma ponte adicional. Mildness na fonte citada é explicitamente racional. Dimensões de reduções módulo p, sem controlar a mudança de base e os termos de Tor, não bastam para concluir ausência de torção.

**Correção formal:** ficam mantidos os ranks racionais acima. A afirmação Gamma_n G/Gamma_{n+1} G ~= Z^{phi_n} para todo n, em particular G_9/G_10 ~= Z^940, é reclassificada como **não demonstrada**. A questão de torção integral permanece aberta até prova independente das hipóteses integrais necessárias.

## 6. Reprodutibilidade

O script scripts/borromean_mildness_rational_audit.py expande os relatores, verifica os líderes para x>y>z, testa exatamente a ausência de sobreposições/inclusões e calcula os coeficientes de Hilbert e ranks com aritmética racional exata. Ele declara explicitamente que não certifica ausência de torção integral.

## 7. Referências e escopo

- A. I. Suciu e H. Wang, “Cup products, lower central series, and holonomy Lie algebras”, Journal of Pure and Applied Algebra 223 (2019), 3359–3385, §7.2, Teorema 7.2 e Exemplo 7.7; arXiv:1701.07768.
- D. J. Anick, “Inert sets and the Lie algebra associated to a group”, Journal of Algebra 111 (1987), 154–165.
- J. P. Labute, “The determination of the Lie algebra associated to the lower central series of a group”, Transactions of the American Mathematical Society 288 (1985), 51–57.

A bibliografia é preliminar e não exaustiva. O resultado central desta etapa é racional. Não se reivindica uma extensão integral que a auditoria não conseguiu provar.

## 8. Próxima etapa

Etapa 215 — estudar o certificado integral necessário: reconstruir a versão de Labute/Anick com hipóteses explícitas sobre o módulo de relações e a freeness do quociente de Lie integral; testar se a sequência dos Borromeanos satisfaz essas hipóteses, ou construir prova independente por bases de Lyndon–Shirshov/Gröbner–Shirshov.

## 9. Reavaliação pela Etapa 215 — correção da conclusão integral

A conclusão de que a ausência de torção integral estava não demonstrada foi superada pela Etapa 215. Anick (1987), Definição 1.3, define inércia sobre Z pela inércia após redução módulo todo primo; o Teorema 2.1 fornece o critério de palavras líderes sem inclusões/sobreposições em cada corpo; o Teorema 1.5 identifica a inércia integral dos termos iniciais com a condição mild de Labute. Para os relatores dos Borromeanos, os líderes xyz e xzy têm coeficiente +1 e não se sobrepõem. Logo a apresentação é mild sobre Z, e o Teorema 1.1 de Anick/Labute identifica o graduado integral do grupo com o quociente de Lie integral livre. A afirmação G_9/G_10 ≅ Z^940 e, de fato, a ausência de torção em todas as camadas, ficam restabelecidas. O alerta da Etapa 214 permanece válido apenas contra inferências baseadas em um conjunto finito de primos; não se aplica à cadeia uniforme de teoremas agora documentada.
