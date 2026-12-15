# Etapa 215 — Certificado integral de Anick–Labute para os Borromeanos — 15/12/2026

## 1. Resultado

A lacuna apontada na Etapa 214 pode ser fechada. A ferramenta necessária não é uma extrapolação de postos modulares finitos: é a definição integral de conjunto inerte de Anick, combinada com seu Teorema 2.1 (critério de palavras líderes) e o Teorema 1.5 (equivalência entre inércia integral e conjunto mild de relatores). O Teorema 1.1 de Anick, que reproduz o critério de Labute, então identifica o graduado integral da série central inferior com o quociente de Lie integral dos termos iniciais.

Consequentemente, todas as camadas da série central inferior do grupo dos Borromeanos são livres abelianas. Em particular, G_9/G_10 é Z^940.

## 2. Apresentação exata a que aplicamos o critério

Por Etapas 186 e 213, a apresentação diagramática dos Borromeanos é equivalente, por eliminação de geradores e redundância de relator via Hall–Witt, a

    G = <a,b,c | r=[a,[c,b^-1]], s=[b,[a,c^-1]]>,

com [u,v]=uvu^-1v^-1. As palavras r,s são relatores de grupo. Seus termos iniciais de Magnus, de peso três, são os elementos homogêneos de Lie

    rho1=[x,[y,z]], rho2'=[y,[z,x]],

onde x,y,z são as classes lineares correspondentes a a,b,c. A mudança entre rho2' e o segundo relator usado por Suciu–Wang é unimodular por Jacobi; portanto, não altera o ideal de Lie integral gerado.

## 3. Expansões associativas e palavras líderes

No tensor algebra Z<x,y,z>,

    rho1 = xyz - xzy - yzx + zyx,
    rho2'= yzx - yxz - zxy + xzy.

Fixe a ordem lexicográfica x>y>z. Os monômios líderes (termos altos de Anick) são

    w1=xyz,  w2=xzy,

ambos com coeficiente +1.

Os sufixos próprios não vazios são:
- xyz: z, yz;
- xzy: y, zy.

Os prefixos próprios não vazios são:
- xyz: x, xy;
- xzy: x, xz.

Nenhum sufixo próprio coincide com prefixo próprio em qualquer par ordenado de palavras líderes. Isso inclui as auto-sobreposições. Como ambas têm comprimento três e são distintas, nenhuma é subpalavra da outra. Logo, as condições (7a) e (7b) do Teorema 2.1 de Anick são satisfeitas.

## 4. Passagem de todos os corpos para Z

Este é o passo decisivo.

**Teorema 2.1 de Anick (1987).** Para um corpo k, se os termos altos dos elementos homogêneos não têm inclusões nem sobreposições próprias, o conjunto é inerte no tensor algebra livre sobre k.

Os coeficientes líderes de rho1 e rho2' são +1. Assim, ao reduzir os polinômios módulo qualquer primo p, os termos líderes permanecem não nulos. As palavras líderes permanecem xyz e xzy; o padrão de inclusões e sobreposições é puramente combinatório e não muda. Portanto, o Teorema 2.1 aplica-se separadamente a k=F_p para **todo primo p**, sem exceção, inclusive p=2.

**Definição 1.3 de Anick.** Um conjunto homogêneo em uma álgebra graduada sobre Z é inerte precisamente quando sua imagem é inerte após tensorizar com F_p para todo primo p. Portanto, {rho1,rho2'} é inerte sobre Z.

**Teorema 1.5 de Anick.** Para os termos iniciais dos relatores de uma apresentação de grupo, a inércia sobre Z é equivalente à condição de que os relatores formem um conjunto mild no sentido de Labute. Essa equivalência inclui as duas condições integrais: o quociente de Lie definido pelos termos iniciais é um Z-módulo livre, e o módulo de relações J/[J,J] é livre sobre o enveloping algebra do quociente, com os relatores iniciais como base.

Não estamos inferindo uma propriedade integral de um número finito de testes em corpos finitos. Aplicamos um critério uniforme cuja hipótese permanece verdadeira para cada primo arbitrário.

## 5. Aplicação do teorema integral de Labute

Como a apresentação é mild sobre Z, o Teorema 1.1 de Anick (que enuncia o resultado de Labute) dá o isomorfismo entre o quociente da álgebra de Lie livre integral pelos termos iniciais e o graduado integral da série central inferior do grupo:

    Lie_Z(x,y,z)/(rho1,rho2')  ~=  gr(G;Z)

como álgebras de Lie graduadas. Além disso, a condição 2(a) da definição mild garante que o lado esquerdo é um Z-módulo livre. Logo, cada componente homogênea

    Gamma_n G / Gamma_{n+1} G

é livre abeliana. Isso prova ausência de torção em todos os pesos, não apenas até peso nove.

## 6. Ranks e camada de peso nove

A série de Hilbert do enveloping algebra é

    H(t)=1/(1-3t+2t^3).

Com PBW, H(t)=produto_{n>=1}(1-t^n)^(-phi_n), e a inversão de Möbius dá os ranks:

| n | phi_n | Gamma_n G/Gamma_{n+1} G |
|---:|---:|---:|
| 1 | 3 | Z^3 |
| 2 | 3 | Z^3 |
| 3 | 6 | Z^6 |
| 4 | 12 | Z^12 |
| 5 | 30 | Z^30 |
| 6 | 65 | Z^65 |
| 7 | 162 | Z^162 |
| 8 | 381 | Z^381 |
| 9 | 940 | Z^940 |

Portanto, o resultado integral de peso nove é

    G_9/G_10 ~= Z^940.

Os valores até peso nove foram recalculados no script anexo com aritmética racional exata. O argumento mild integral estabelece a ausência de torção em todo peso; a tabela apenas apresenta os primeiros ranks.

## 7. Correção da Etapa 214

A Etapa 214 foi correta ao rejeitar a inferência informal de que uma coincidência de postos em alguns primos prova ausência de torção. Porém, foi excessivamente cautelosa ao classificar a conclusão integral como não demonstrada. A referência de Anick contém precisamente a ponte que faltava: definição integral por redução em todos os primos, critério uniforme de termos líderes e equivalência com mildness de Labute.

Assim, a conclusão integral da Etapa 211 é **restabelecida**, mas sua fundamentação deve ser lida com a cadeia formal desta etapa. O argumento válido é Anick 1.3 + Anick 2.1 + Anick 1.5 + Labute/Anick 1.1, e não uma extrapolação numérica de amostras modulares.

## 8. Referências

- D. J. Anick, “Inert sets and the Lie algebra associated to a group”, Journal of Algebra 111 (1987), 154–165, especialmente Definição 1.3, Teoremas 1.1, 1.5 e 2.1. DOI: 10.1016/0021-8693(87)90246-8.
- J. P. Labute, “The determination of the Lie algebra associated to the lower central series of a group”, Transactions of the American Mathematical Society 288 (1985), 51–57. DOI: 10.1090/S0002-9947-1985-0773046-8.
- A. I. Suciu e H. Wang, “Cup products, lower central series, and holonomy Lie algebras”, Journal of Pure and Applied Algebra 223 (2019), 3359–3385, Teorema 7.2 e Exemplo 7.7; arXiv:1701.07768.

Bibliografia preliminar e não exaustiva.

## 9. Auditoria computacional

O script scripts/borromean_integral_mildness_audit.py confirma as expansões, líderes, ausência de inclusões/sobreposições e ranks PBW até nove. O script não testa infinitos primos: a uniformidade em p é consequência matemática do coeficiente líder unitário e do critério de Anick.

## 10. Próxima etapa

Etapa 216 — aprofundar o que a mildness integral implica além dos ranks: estrutura do enveloping algebra graduado, resolução de módulos e consequências homológicas; separar cuidadosamente dimensão cohomológica graduada de dimensão cohomológica ordinária do grupo.