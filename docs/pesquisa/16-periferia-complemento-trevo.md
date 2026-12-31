# Periferia do complemento do trevo: meridiano, longitude e fibra regular

## 1. Por que o grupo abstrato não basta

O grupo fundamental do complemento do trevo tem apresentação
\[
G=\langle x,y\mid xyx=yxy\rangle
\cong\langle a,b\mid a^2=b^3\rangle.
\]
Para estudar o nó como objeto espacial, precisamos identificar o subgrupo periférico: a imagem do grupo fundamental do toro de fronteira do exterior do nó.

Adotamos o trevo positivo T(2,3), com meridiano orientado \(\mu=x\). A longitude \(\lambda\) é a longitude preferida, de linking number zero com o nó.

## 2. O elemento central como fibra regular

No capítulo 15 definimos
\[
z=a^2=b^3=(xy)^3.
\]
Esse elemento é central e sua imagem na abelianização é seis vezes a classe meridional:
\[
[z]=6[\mu].
\]
Para o exterior do nó toroidal T(2,3), a fibra regular da estrutura de Seifert representa, na periferia, a curva de inclinação \(6\mu+\lambda\), com a orientação escolhida. Portanto,
\[
z=\mu^6\lambda,
\qquad
\boxed{\lambda=\mu^{-6}z.}
\]
Esta identificação usa a descrição clássica da fibra regular no exterior de um nó toroidal; não decorre apenas da apresentação abstrata do grupo.

## 3. Subgrupo periférico

O toro de fronteira tem grupo fundamental \(\pi_1(\partial X)\cong\mathbb Z^2\). Sua imagem em G é gerada por meridiano e longitude:
\[
P=\langle\mu,\lambda\rangle
=\langle\mu,\mu^{-6}z\rangle.
\]
Como z é central, \([\mu,\lambda]=1\). A inclusão do toro de fronteira no exterior do trevo é injetiva; assim, \(P\cong\mathbb Z^2\). A injetividade é uma afirmação topológica sobre o exterior, não uma consequência automática da comutação.

## 4. Abelianização

A abelianização envia o meridiano para um gerador \(m\in\mathbb Z\):
\[
[\mu]\mapsto m,\qquad[z]\mapsto6m.
\]
Logo
\[
[\lambda]=-[6m]+6m=0.
\]
Isso confirma a condição homológica característica da longitude preferida. A condição homológica, sozinha, não identifica uma curva única sem fixar a classe periférica primitiva e a orientação.

## 5. Preenchimento de Dehn e inclinações

Uma inclinação é representada por \(\alpha=p\mu+q\lambda\), com \(\gcd(p,q)=1\). Na notação multiplicativa, a curva é \(\mu^p\lambda^q\). Substituindo:
\[
\mu^p\lambda^q=\mu^{p-6q}z^q.
\]
A distância entre inclinações \(p\mu+q\lambda\) e \(p'\mu+q'\lambda\) é
\[
\Delta=|pq'-p'q|.
\]
Em particular, para a fibra regular \(f=6\mu+\lambda\):
\[
\boxed{\Delta(\alpha,f)=|p-6q|.}
\]
Esta expressão conecta a descrição periférica com o parâmetro usado no capítulo 7.

## 6. Exemplos

| Inclinação | Distância à fibra \(6\mu+\lambda\) |
|---|---:|
| \(\mu\) | 1 |
| \(\lambda\) | 6 |
| \(6\mu+\lambda\) | 0 |
| \(5\mu+\lambda\) | 1 |
| \(7\mu+\lambda\) | 1 |

A tabela calcula distâncias; não classifica por si só os espaços obtidos após cada preenchimento.

## 7. Estado epistemológico e limites

- **Resultado algébrico:** z é central e sua imagem na abelianização é seis vezes a classe meridional.
- **Identificação topológica clássica aplicada:** a fibra regular do exterior de T(2,3) tem classe periférica \(6\mu+\lambda\).
- **Consequência:** \(\lambda=\mu^{-6}z\) e a longitude tem imagem nula na abelianização.
- **Resultado topológico aplicado:** o toro de fronteira é incompressível, de modo que o subgrupo periférico é \(\mathbb Z^2\).
- **Limite:** o verificador checa relações formais e aritmética de inclinações; não prova incompressibilidade, identificação da fibra ou classificação dos preenchimentos.

## Referências

- D. Rolfsen, *Knots and Links*, Publish or Perish, 1976.
- P. Orlik, *Seifert Manifolds*, Lecture Notes in Mathematics 291, Springer, 1972.
- W. B. R. Lickorish, *An Introduction to Knot Theory*, Springer, 1997.
