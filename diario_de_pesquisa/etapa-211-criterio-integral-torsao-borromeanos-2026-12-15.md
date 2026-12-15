# Etapa 211 — Critério integral e ausência de torção nas camadas dos Borromeanos — 15/12/2026

## 1. Pergunta

A Etapa 210 fechou os postos racionais usando a apresentação mild dos Borromeanos, mas deixou em aberto se os quocientes da série central inferior possuem torção. Aqui provamos que a passagem racional para integral pode ser feita sem calcular uma matriz de Smith de dimensão 2184.

## 2. Apresentação e termos iniciais

Usamos a apresentação de três geradores e dois relatores do Exemplo 7.7 de Suciu–Wang:
\[
G=\langle x,y,z\mid r_1=[x,[y,z]],\ r_2=[z,[y,x]]\rangle.
\]
A convenção de comutador no graduado é \([a,b]=ab-ba\). Pela identidade de Jacobi, a família dos termos iniciais pode ser substituída por
\[
\rho_1=[x,[y,z]],\qquad \rho_2'=[y,[z,x]].
\]
A mudança de geradores do módulo de relatores é unimodular: \(\rho_2' = r_2-r_1\), ou equivalentemente \(r_2=r_1+\rho_2'\). Portanto, vale sobre \(\mathbb Z\), não apenas sobre \(\mathbb Q\).

As expansões associativas são
\[
\rho_1=xyz-xzy-yzx+zyx,
\]
\[
\rho_2'=yzx-yxz-zxy+xzy.
\]
Na ordem lexicográfica \(x>y>z\), as palavras líderes são \(xyz\) e \(xzy\), com coeficientes \(+1\).

## 3. Verificação combinatória uniforme em característica

As palavras líderes são distintas, têm o mesmo comprimento e nenhuma é subpalavra da outra. Seus sufixos próprios não vazios são:
- de \(xyz\): \(z,yz\);
- de \(xzy\): \(y,zy\).

Os prefixos próprios não vazios são:
- de \(xyz\): \(x,xy\);
- de \(xzy\): \(x,xz\).

Nenhum sufixo da primeira lista coincide com prefixo da segunda, nem vice-versa. Tampouco há auto-sobreposição. Logo, \(\{xyz,xzy\}\) é combinatoriamente livre.

O ponto integral decisivo é que os coeficientes líderes são unidades \(+1\), e cada polinômio tem quatro palavras distintas. Ao reduzir módulo qualquer primo, inclusive 2, os dois termos líderes continuam não nulos e distintos; não ocorre cancelamento entre monômios. Assim, o mesmo teste de Anick vale sobre todo corpo \(k\), sem exceção de característica.

Pelo critério de Anick, a sequência reduzida dos dois relatores é fortemente livre sobre cada corpo. Portanto, para todo corpo \(k\), o quociente associativo envelopante da álgebra de Lie
\[
Q_k=\operatorname{Lie}_k(x,y,z)/(\rho_1,\rho_2')
\]
tem série de Hilbert
\[
H_{U(Q_k)}(t)=\frac{1}{1-3t+2t^3}.
\]
Por PBW sobre o corpo \(k\), as dimensões \(\dim_k(Q_k)_n\) são os mesmos números \(\phi_n\) obtidos na Etapa 210 sobre \(\mathbb Q\).

## 4. Lema de ausência de torção no quociente de Lie integral

Seja
\[
Q_{\mathbb Z}=\operatorname{Lie}_{\mathbb Z}(x,y,z)/(\rho_1,\rho_2').
\]
Cada componente homogênea \((Q_{\mathbb Z})_n\) é um grupo abeliano finitamente gerado. A mudança de base comuta com a apresentação:
\[
(Q_{\mathbb Z})_n\otimes k\cong(Q_k)_n
\]
para qualquer corpo \(k\) obtido de \(\mathbb Z\) por mudança de base.

Em particular,
\[
\operatorname{rank}_{\mathbb Z}(Q_{\mathbb Z})_n
=\dim_{\mathbb Q}(Q_{\mathbb Q})_n=\phi_n,
\]
e, para todo primo \(p\),
\[
\dim_{\mathbb F_p}\big((Q_{\mathbb Z})_n/p(Q_{\mathbb Z})_n\big)=\phi_n.
\]
Pelo teorema estrutural dos grupos abelianos finitamente gerados, essa última dimensão é o posto livre mais o número de fatores cíclicos de torção cuja ordem é divisível por \(p\). Como coincide com o posto livre para todo primo, não há fatores de torção. Concluímos:
\[
\boxed{(Q_{\mathbb Z})_n\text{ é livre abeliano para todo }n.}
\]

Este argumento não se limita ao grau nove: vale em todas as graduações.

## 5. Passagem do quociente de Lie para o graduado do grupo

A apresentação fornece um epimorfismo graduado natural
\[
Q_{\mathbb Z}\twoheadrightarrow
\operatorname{gr}(G;\mathbb Z)
=\bigoplus_{n\ge1}\Gamma_nG/\Gamma_{n+1}G,
\]
pois os termos iniciais dos relatores são anulados no graduado do grupo.

Pela mildness racional estabelecida na Etapa 210 e no Teorema 7.2 de Labute citado por Suciu–Wang, a racionalização desse epimorfismo é um isomorfismo:
\[
Q_{\mathbb Z}\otimes\mathbb Q
\xrightarrow{\cong}
\operatorname{gr}(G;\mathbb Z)\otimes\mathbb Q.
\]
Em cada grau, o núcleo do epimorfismo integral tem posto zero. Mas esse núcleo é um subgrupo de \((Q_{\mathbb Z})_n\), que já provamos ser livre abeliano. Um subgrupo de posto zero de um grupo abeliano livre de posto finito é nulo. Logo, o epimorfismo é isomorfismo em cada grau.

Portanto:
\[
\boxed{\Gamma_nG/\Gamma_{n+1}G\cong\mathbb Z^{\phi_n}
\quad\text{para todo }n\ge1.}
\]

## 6. Valores até o peso nove

A série de Hilbert é \(H(t)=(1-3t+2t^3)^{-1}\). A recorrência dos coeficientes e a inversão de Möbius/PBW dão:

| Peso \(n\) | \(\phi_n\) | Camada integral |
|---:|---:|---:|
| 1 | 3 | \(\mathbb Z^3\) |
| 2 | 3 | \(\mathbb Z^3\) |
| 3 | 6 | \(\mathbb Z^6\) |
| 4 | 12 | \(\mathbb Z^{12}\) |
| 5 | 30 | \(\mathbb Z^{30}\) |
| 6 | 65 | \(\mathbb Z^{65}\) |
| 7 | 162 | \(\mathbb Z^{162}\) |
| 8 | 381 | \(\mathbb Z^{381}\) |
| 9 | 940 | \(\mathbb Z^{940}\) |

Em particular, o resultado integral de peso nove é
\[
\boxed{G_9/G_{10}\cong\mathbb Z^{940}.}
\]
Não há fatores de Smith não unitários a procurar nessa camada: a ausência de torção decorre do argumento uniforme em característica.

## 7. Limites e ressalvas

1. A conclusão depende da apresentação de dois relatores para o grupo dos Borromeanos registrada por Suciu–Wang, Exemplo 7.7, e da mildness racional estabelecida ali.
2. O passo novo é independente de um cálculo numérico de Smith: usa o critério combinatório de Anick em toda característica, a estrutura de grupos abelianos finitamente gerados e a injetividade obtida após racionalização.
3. A prova estabelece a estrutura das camadas da série central inferior. Não afirma que o grupo completo seja produto direto ou soma das camadas; a série é uma filtragem e suas extensões não são automaticamente cindidas.
4. As matrizes das Etapas 201–209 continuam úteis como certificados computacionais locais, mas deixam de ser necessárias para provar ausência de torção em peso nove.

## 8. Referências

- A. I. Suciu e H. Wang, *Cup products, lower central series, and holonomy Lie algebras*, J. Pure Appl. Algebra 223 (2019), 3359–3385, Teorema 7.2 e Exemplo 7.7; arXiv:1701.07768.
- D. J. Anick, *Inert sets and the Lie algebra associated to a group*, J. Algebra 111 (1987), 154–165.
- J. P. Labute, *The determination of the Lie algebra associated to the lower central series of a group*, Trans. Amer. Math. Soc. 288 (1985), 51–57.

## 9. Reprodutibilidade

O script `scripts/borromean_integral_mildness_audit.py` verifica exatamente as expansões associativas, os coeficientes líderes unitários, a ausência de inclusões/sobreposições e a sequência de dimensões PBW até grau nove. A prova de ausência de torção é algébrica e uniforme em todos os primos; não é uma inferência baseada em testar apenas alguns primos.

## 10. Próxima etapa

Etapa 212 — reconstruir explicitamente, por transformações de Tietze e/ou eliminação de meridianos auxiliares, a equivalência entre a apresentação de Wirtinger usada nas expansões de Magnus anteriores e a apresentação mild de dois relatores. O objetivo é deixar a ponte entre os cálculos concretos das etapas 179–209 e a classificação estrutural completamente auditável.

## 11. Corrigendum da Etapa 214 — alcance do argumento integral

A auditoria da Etapa 214 identificou uma lacuna na Seção 4 desta etapa. O critério combinatório de Anick, tal como invocado por Suciu–Wang, estabelece mildness **sobre Q**. A verificação de que as palavras líderes são monômios distintos, sem sobreposições, com coeficientes unitários, é correta e é compatível com reduções sobre outros corpos; contudo, isso, isoladamente, não prova que cada componente do quociente de Lie integral Q_Z seja livre de torção.

Em particular, a igualdade das dimensões após mudança de base para corpos não pode ser usada sem um teorema adicional que identifique corretamente a redução do quociente integral de Lie e controle a eventual torção. Tampouco a isomorfia após tensorizar com Q elimina um núcleo integral de torção se ainda não foi provado que o domínio integral é livre de torção.

**Status corrigido:** a conclusão racional rank(Gamma_n G/Gamma_{n+1} G)=phi_n está sustentada pela mildness racional e pela apresentação exata das Etapas 212–213. A afirmação integral Gamma_n G/Gamma_{n+1} G ~= Z^{phi_n}, inclusive G_9/G_10 ~= Z^940, fica **não demonstrada nesta etapa** e deve ser tratada como questão em aberto até que se prove a hipótese integral necessária (por exemplo, a freeness do quociente de Lie integral e as condições de Labute/Anick em forma integral).

Este corrigendum substitui as conclusões integrais das Seções 4–6 enquanto a lacuna não for fechada.


## 12. Complemento da Etapa 215 — fundamentação integral precisa

A conclusão integral acima é agora apoiada explicitamente por Anick (1987): Definição 1.3 (inércia sobre Z significa inércia módulo todo primo), Teorema 2.1 (critério dos termos altos sem inclusões/sobreposições em cada corpo), Teorema 1.5 (equivalência com conjunto mild de Labute) e Teorema 1.1 (identificação do graduado integral do grupo com o quociente de Lie definido pelos termos iniciais). Para rho1 e rho2', os termos altos xyz e xzy têm coeficiente unitário e não possuem sobreposições próprias. Isso demonstra a hipótese uniformemente para todo primo e fecha a passagem integral.
