# Etapa 517 — centro do grupo do trevo — 15/12/2026

## Objetivo

Estudar o centro de
\[
G=\langle u,v\mid u^2=v^3\rangle
\]
e relacioná-lo à estrutura de Seifert do complemento do nó trevo.

## Elemento central

Defina
\[
z=u^2=v^3.
\]
Como (z=u^2), ele comuta com (u). Como (z=v^3), ele comuta com (v). Uma vez que (u,v) geram (G), segue que
\[
\langle z\rangle\subseteq Z(G).
\]

## O quociente

Impondo (z=1), obtemos
\[
G/\langle z\rangle
\cong\langle \bar u,\bar v\mid \bar u^2=1,\bar v^3=1\rangle
\cong C_2*C_3.
\]
O produto livre (C_2*C_3) tem centro trivial. Pelo teorema da forma normal de produtos livres, uma palavra reduzida alternada não trivial não pode comutar com todos os elementos dos dois fatores; portanto seu centro é trivial.

Isso também permite determinar o centro de (G), e não apenas exibir um elemento central: se (g\in Z(G)), sua imagem no quociente está no centro de (C_2*C_3), logo é trivial. Assim (g\in\ker(G\to G/\langle z\rangle)=\langle z\rangle). Concluímos:
\[
\boxed{Z(G)=\langle z\rangle.}
\]

A conclusão usa o fato de (z) ser central, de modo que seu subgrupo normal gerado coincide com (langle z\rangle).

## Interpretação geométrica

O complemento do trevo admite uma estrutura de espaço de Seifert sobre um disco com dois pontos excepcionais de ordens 2 e 3. A fibra regular representa, a nível de grupo, o elemento central (z). Ao passar ao quociente pelo subgrupo da fibra, obtém-se o grupo orbifold
\[
C_2*C_3.
\]
A identificação geométrica da fibra regular com (z) depende das convenções de orientação e da escolha dos geradores; a estrutura algébrica do centro acima não depende dessa escolha.

## Verificador

`scripts/trefoil_center_stage517.py` confere que (u^2) e (v^3) representam o mesmo elemento central, verifica as relações no quociente e testa formas normais reduzidas em exemplos. Os testes computacionais são ilustrativos; a afirmação geral de que o centro de (C_2*C_3) é trivial é sustentada pelo argumento de palavras reduzidas, não por amostragem finita.

## Bibliografia preliminar

- D. Rolfsen, *Knots and Links*, grupos de nós e fibragem de Seifert.
- C. C. Adams, *The Knot Book*, grupo do trevo.
- J. Hempel, *3-Manifolds*, estruturas de Seifert e grupos fundamentais.

Referências preliminares; edição e paginação devem ser conferidas antes de citação formal. Nenhuma alegação de originalidade ou prioridade.

## Homologação

CI `49608467120` concluída com sucesso; job `verify` aprovado. O verificador confirmou as relações centrais e os exemplos de formas normais no quociente. A prova geral de trivialidade do centro de `C₂*C₃` permanece o argumento algébrico por palavras reduzidas, explicitado acima.
