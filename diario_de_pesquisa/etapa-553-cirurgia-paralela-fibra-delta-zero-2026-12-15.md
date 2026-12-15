# Etapa 553 — cirurgia paralela à fibra: caso redutível Δ=0 — 15/12/2026

## Objetivo

Determinar a variedade preenchida e o grupo fundamental para a inclinação primitiva paralela à fibra regular do trevo. Corrigir a lacuna deixada nas etapas 521, 522, 525 e 552, sem estender indevidamente a classificação por extensões centrais.

## 1. Inclinação excepcional

Na base periférica fixada:
\[
[f]=6\mu+\lambda.
\]
A inclinação de preenchimento é
\[
\alpha=p\mu+q\lambda,\qquad \gcd(p,q)=1.
\]
A interseção com a fibra é
\[
\Delta=|p-6q|.
\]
Se \(\Delta=0\), então \(p=6q\). A primitividade força
\[
(p,q)=(6,1)\quad\text{ou}\quad(-6,-1),
\]
que representam a mesma inclinação não orientada. É a cirurgia de inclinação 6 no trevo, na convenção meridiano-longitude adotada.

## 2. Topologia do preenchimento: teorema de Moser

O resultado clássico de Louise Moser para cirurgia em um nó toroidal \(T(r,s)\) afirma que, quando o parâmetro de interseção da cirurgia com a fibra toroidal é zero, a variedade resultante é a soma conexa
\[
L(r,s)\#L(s,r).
\]
Para o trevo \(T(2,3)\), obtemos
\[
\boxed{M_{6/1}\cong L(2,3)\#L(3,2).}
\]
A escrita dos parâmetros dos espaços lenticulares depende das convenções de orientação e identificação dos toros sólidos. Em particular, como variedades não orientadas, os fatores são os espaços lenticulares de ordens 2 e 3; uma notação comum equivalente é \(L(2,1)\#L(3,1)\), com a orientação dos fatores ajustada conforme a convenção.

A soma conexa é redutível: a esfera de decomposição separa os dois fatores lenticulares. O preenchimento não é uma variedade de Seifert sobre uma base orbifold com uma terceira ordem cônica zero. A fibragem anterior não se estende como uma fibragem de Seifert fechada com multiplicidade zero.

**Referência principal:** Louise Moser, “Elementary surgery along a torus knot”, *Pacific Journal of Mathematics* 38 (1971), 737–745, DOI: 10.2140/pjm.1971.38.737. O teorema de Moser trata explicitamente o parâmetro zero como soma conexa dos dois espaços lenticulares.

## 3. Grupo fundamental: duas derivações

Pelo teorema de Seifert–van Kampen para soma conexa em dimensão três,
\[
\pi_1(M_{6/1})\cong
\pi_1(L(2,3))*\pi_1(L(3,2))
\cong C_2*C_3.
\]
O grupo tem apresentação
\[
\boxed{\pi_1(M_{6/1})=
\langle a,b\mid a^2=1,\ b^3=1\rangle.}
\]

A mesma conclusão vem diretamente da apresentação da etapa 525:
\[
\pi_1(M_{p/q})=
\langle a,b,h\mid a^2=h,\ b^3=h,\ [h,a]=[h,b]=1,\ 
(ab^{-1})^{p-6q}h^q=1\rangle.
\]
Para \((p,q)=(6,1)\), a última relação é \(h=1\), portanto
\[
a^2=b^3=1.
\]
Isso confirma a identificação com o produto livre \(C_2*C_3\), e mostra que a classe da fibra central é morta pelo preenchimento.

## 4. Invariantes algébricos e correção de escopo

- Abelianização:
\[
(C_2*C_3)_{\mathrm{ab}}\cong C_2\oplus C_3\cong C_6.
\]
- Centro:
\[
Z(C_2*C_3)=1.
\]
- O grupo é infinito e não abeliano; por exemplo, a palavra reduzida \(ab\) tem ordem infinita.
- O grupo não é uma extensão central infinita do grupo triangular \((2,3,0)\). A notação triangular deixa de ser válida quando a multiplicidade é zero.
- A classificação das etapas 531–551, baseada em extensões centrais com fibra preservada, não se aplica ao caso \(\Delta=0\).

A abelianização finita \(C_6\) também é coerente com a homologia de uma cirurgia integral de coeficiente 6 no nó trevo. Não se deve confundir este caso com a cirurgia de coeficiente zero \((p,q)=(0,1)\), que ocorre em \(\Delta=6\) e tem primeira homologia infinita cíclica.

## 5. Verificador

O script **scripts/trefoil_zero_fiber_surgery_stage553.py** usa apenas a biblioteca padrão e verifica:
1. a unicidade da inclinação primitiva com \(\Delta=0\), até inversão simultânea;
2. a substituição da inclinação na relação de preenchimento da etapa 525, obtendo \(h=1\);
3. a apresentação reduzida \(\langle a,b\mid a^2,b^3\rangle\);
4. a abelianização \(C_2\oplus C_3\cong C_6\);
5. que a palavra \((ab)^n\) é reduzida e não trivial para todo \(n\geq1\), logo \(ab\) tem ordem infinita;
6. que o centro do produto livre não pode ser inferido como a fibra antiga, pois essa fibra foi morta pela relação.

O verificador audita a aritmética e as consequências formais da apresentação. A identificação topológica da soma conexa usa o teorema de Moser e não é provada por enumeração computacional.

## 6. Relação com a classificação global

O caso \(\Delta=0\) deve figurar como ramo separado:

| Regime | Topologia / estrutura |
|---|---|
| \(\Delta=0\) | \(L(2,3)\#L(3,2)\), grupo \(C_2*C_3\) |
| \(1\leq\Delta\leq5\) | regime esférico da base orbifold |
| \(\Delta=6\) | regime euclidiano da base orbifold |
| \(\Delta\geq7\) | regime hiperbólico da base orbifold |

A tabela não afirma que a geometria da variedade total seja determinada apenas pela geometria da base orbifold. Para \(\Delta=0\), o preenchimento é redutível e não Seifert no sentido da classificação anterior.

## 7. Limites e ressalvas

1. A conclusão topológica usa o teorema clássico de Moser para nós toroidais; a convenção de orientação dos parâmetros lenticulares deve ser explicitada em qualquer versão para publicação.
2. A identificação do grupo fundamental é independente da ambiguidade de orientação dos fatores: os grupos são cíclicos de ordens 2 e 3.
3. Não se conclui que o grupo fundamental classifique a variedade por homeomorfismo.
4. Não há alegação de originalidade ou prioridade; a bibliografia continua preliminar.
5. A trilha das extensões centrais agora tem um limite explícito: \(\Delta=0\) mata a fibra e produz produto livre, portanto exige outro método.

## Conclusão

A inclinação primitiva paralela à fibra regular do trevo produz a soma conexa de espaços lenticulares de ordens 2 e 3. Seu grupo fundamental é \(C_2*C_3\), com abelianização \(C_6\) e centro trivial. A fibra central da apresentação anterior é morta pelo preenchimento. Assim, o caso \(\Delta=0\) está identificado e separado corretamente da classificação por extensões centrais.

## Próxima etapa

Etapa 554: auditoria cruzada do núcleo didático do repositório — movimentos de Reidemeister, nó trivial, enlace de Hopf, apresentações de Wirtinger e invariantes de Alexander/Jones — verificando diagramas, convenções, scripts e resultados de CI já registrados, sem duplicar cálculos aprovados.

## Homologação

CI aprovada: execução `49622020056`, job `verify` concluído com `success`.
