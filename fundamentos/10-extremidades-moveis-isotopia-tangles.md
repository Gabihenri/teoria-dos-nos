# Extremidades móveis e isotopia de tangles

**Autor:** Leandro Sabino dos Santos  
**Data:** 14/12/2026  
**Estado:** formalização do espaço de configurações de extremidades e proposição de normalização por isotopia ambiente; não se afirma classificação completa das órbitas.

## 1. Por que a equivalência relativa precisa ser alterada

No modelo anterior, os pontos marcados da fronteira \(\partial B^3=S^2\) eram fixados ponto a ponto durante a isotopia. Se as extremidades se movem, essa relação deixa de descrever a evolução.

Fixemos \(k\) extremidades rotuladas. Sua configuração no instante \(t\) é
\[
q(t)=(q_1(t),\ldots,q_k(t))\in F_k(S^2),
\]
onde
\[
F_k(S^2)=\{(x_1,\ldots,x_k)\in(S^2)^k:x_i\ne x_j\text{ se }i\ne j\}
\]
é o espaço de configurações ordenadas de \(k\) pontos distintos.

A condição \(q(t)\in F_k(S^2)\) impede colisões entre extremidades. Se as pontas não forem rotuladas, deve-se usar o quociente por \(S_k\), o espaço de configurações não ordenadas. Essas duas escolhas não são equivalentes: a segunda permite permutações dos rótulos.

## 2. Isotopia ambiente induzida pelo movimento da fronteira

Considere uma trajetória suave \(q:[0,1]\to F_k(S^2)\). Pela propriedade de extensão de isotopia para subvariedades (aplicada ao conjunto finito de pontos na esfera), existe uma isotopia de difeomorfismos
\[
g_t:S^2\to S^2,\qquad g_0=\operatorname{id}_{S^2},
\]
tal que
\[
g_t(q_i(0))=q_i(t),\qquad i=1,\ldots,k.
\]

Essa isotopia da fronteira pode ser estendida a uma isotopia de difeomorfismos
\[
G_t:B^3\to B^3,\qquad G_0=\operatorname{id}_{B^3},
\]
com \(G_t|_{S^2}=g_t\). Uma construção é estender o campo de velocidade de \(g_t\) a um colar \(S^2\times[0,\epsilon)\), multiplicá-lo por uma função de corte que se anula na borda interior do colar e integrá-lo no tempo. Assim, \(G_t\) move os pontos de fronteira prescritos sem deixar de ser difeomorfismo.

## 3. Proposição — normalização de uma isotopia com extremidades móveis

Seja \(T_t\subset B^3\) uma família suave de tangles próprios, com \(k\) extremidades rotuladas que seguem a configuração \(q(t)\in F_k(S^2)\). Suponha que:
1. cada \(T_t\) seja uma união de embeddings próprios, localmente planos/suaves;
2. não haja autointerseções nem interseções entre componentes durante a evolução;
3. os extremos de cada componente correspondam continuamente aos rótulos fixados;
4. a família seja uma isotopia própria, isto é, \(T_t\cap S^2=\{q_1(t),\ldots,q_k(t)\}\), sem outros contatos com a fronteira.

Escolha uma extensão ambiente \(G_t\) da trajetória de fronteira como na Seção 2 e defina
\[
\widehat T_t=G_t^{-1}(T_t).
\]
Então \(\widehat T_t\) tem todas as extremidades fixas nos pontos \(q_i(0)\). A família \(\widehat T_t\) é uma isotopia de tangles na categoria relativa à fronteira fixa.

**Demonstração.** Como \(G_t\) é difeomorfismo e \(G_t(q_i(0))=q_i(t)\), temos
\[
G_t^{-1}(q_i(t))=q_i(0).
\]
Logo, os extremos de \(\widehat T_t\) são constantes. Difeomorfismos preservam injetividade, disjunção entre componentes e propriedade de ser próprio; portanto, as hipóteses de ausência de interseções e de contato proibido são preservadas pela aplicação \(G_t^{-1}\). A dependência suave em \(t\) decorre da suavidade das famílias. Assim, \(\widehat T_t\) é uma isotopia relativa aos pontos iniciais fixos. \(\square\)

## 4. Consequência: ação do movimento das extremidades

A proposição separa dois dados:
- a trajetória \(q(t)\) das extremidades no espaço de configurações;
- a evolução residual \(\widehat T_t\) depois de remover o movimento da fronteira.

Se \(q(0)=q(1)\), a trajetória das extremidades é um laço em \(F_k(S^2)\). Classes de laços — elementos de \(\pi_1(F_k(S^2),q(0))\), o grupo de tranças esféricas puras — podem induzir ações sobre classes relativas de tangles. Para extremidades não rotuladas, entram as tranças esféricas completas, associadas ao espaço de configurações não ordenadas.

A ação depende do tangle e da classe do laço; não se afirma que seja fiel, livre ou não trivial em todos os casos. Também não se afirma que todo movimento de extremidades altere a classe relativa: trajetórias contráteis podem ser removidas por isotopia da fronteira, e certos laços podem agir trivialmente sobre classes específicas.

**Observação importante para o modelo de um único arco:** com exatamente dois extremos rotulados na esfera \(S^2\), o espaço \(F_2(S^2)\) é simplesmente conexo. De fato, a projeção \(F_2(S^2)\to S^2\), \((x,y)\mapsto x\), é um fibrado cuja fibra sobre \(x\) é \(S^2\setminus\{x\}\cong\mathbb R^2\), contrátil. Pela sequência de homotopia do fibrado, a projeção induz isomorfismo em \(\pi_1\); como \(\pi_1(S^2)=0\), segue \(\pi_1(F_2(S^2))=0\). Não se afirma um produto global \(F_2(S^2)\cong S^2\times\mathbb R^2\). Portanto, não há laços de configuração não triviais de dois pontos rotulados que produzam uma trança esférica pura não trivial. Isso não substitui a análise da classe do arco nem cobre modelos com mais pontos de fronteira, extremidades não rotuladas ou restrições adicionais sobre o movimento.

## 5. Três relações de equivalência que não devem ser confundidas

### 5.1 Fronteira fixa ponto a ponto
\[
H_t|_{S^2}=\operatorname{id}_{S^2}.
\]
É a equivalência relativa já adotada nos fundamentos anteriores. Cada ponto marcado permanece no mesmo lugar.

### 5.2 Fronteira móvel por isotopia iniciada na identidade
\[
H_0=\operatorname{id}_{B^3},\qquad H_t(S^2)=S^2,
\]
sem exigir \(H_t|_{S^2}=\operatorname{id}\). Os pontos marcados podem percorrer trajetórias sem colisão. A normalização da Seção 3 converte uma evolução desse tipo em uma evolução relativa fixa, mas a identificação final depende do movimento de fronteira escolhido.

### 5.3 Equivalência por difeomorfismos arbitrários da fronteira
Permitir qualquer reparametrização/difeomorfismo de \(S^2\), sem exigir que pertença à componente da identidade, é uma relação ainda mais ampla. Ela pode identificar configurações que não são relacionadas por uma isotopia de fronteira iniciada na identidade. Não será usada sem declaração explícita.

## 6. Limitações e próximos problemas

O resultado exige uma trajetória de configurações sem colisões e uma isotopia própria. Não abrange:
- colisão de extremidades;
- passagem de uma ponta através de outra;
- ponta que atravessa a fronteira para o exterior;
- corte, reconexão ou mudança do número de componentes;
- extremidades não rotuladas sem tratar a ação de permutações;
- classificação das órbitas da ação das tranças esféricas sobre tangles.

O próximo problema matemático é determinar o estabilizador de uma classe de tangle sob essa ação e construir exemplos em que a ação seja não trivial. Isso requer especificar o número de extremidades e a classe inicial do tangle.

## Referências

- A. Ray et al., *Topological Manifolds*, notas de curso, seção 19.3, Teorema 19.9: extensão de isotopia própria localmente plana a isotopia ambiente; a versão relativa fixa a fronteira quando a isotopia é estacionária perto de \(\partial X\). Texto: https://www.maths.gla.ac.uk/~mpowell/Topological-manifolds-lecture-notes-after-seminar.pdf.
- M. Palmer e U. Tillmann, “Point-pushing actions for manifolds with boundary”, 2022, DOI/arXiv: https://arxiv.org/abs/2007.11613. Contexto de grupos de tranças, espaços de configurações e ações de monodromia; a aplicação aqui é à configuração de pontos na fronteira, não uma identificação direta com o teorema de point-pushing do artigo.
- Fundamentos IV, “Arcos relativos e tangles”, neste repositório: convenção de isotopia relativa à fronteira fixa.
