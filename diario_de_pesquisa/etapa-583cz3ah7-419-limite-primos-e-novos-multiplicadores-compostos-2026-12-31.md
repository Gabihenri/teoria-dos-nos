# Etapa 583-CZ.3-AH.7.419 — limite dos casos primos e novos multiplicadores em ordens compostas

**Data:** 31/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## 1. Questão herdada

A etapa 418 deixou como próxima pergunta a dependência da torção em multiplicadores admissíveis que não sejam opostos. Antes de procurar tais exemplos nos pares já estudados, é necessário verificar se eles podem existir para a mesma fonte e o mesmo alvo.

## 2. Restrição para ordem prima

Na convenção Davis–Kirk usada nas etapas 405 e 410, para mapas de grau (+1) entre (L(p,1)) e (L(p,q')), o multiplicador (a) deve satisfazer
\[
q'a^2\equiv1\pmod p.
\]
Como (q') é unidade módulo (p), isso equivale a
\[
a^2\equiv(q')^{-1}\pmod p.
\]
Se (p) é primo ímpar, o polinômio (X^2-(q')^{-1}) tem no máximo duas raízes em \(\mathbb F_p\). Se existe uma raiz (a), a outra é (-a), pois
\[
X^2-a^2=(X-a)(X+a)
\]
e um corpo não tem divisores de zero. Como (a
e0), as raízes são distintas.

**Conclusão:** para cada par fixo (L(p,1)\to L(p,q')), com (p) primo ímpar e grau (+1), não existem multiplicadores admissíveis não relacionados por sinal. A questão proposta na etapa 418 é vazia dentro dessa família prima.

Isso cobre precisamente os casos já investigados:
- (p=7,q'=2): (a=\pm2\pmod7);
- (p=11,q'=3): (a=\pm2\pmod{11});
- (p=13,q'=10): (a=\pm2\pmod{13}).

Os pares foram enumerados nas etapas 404 e 415; não foram recalculados aqui.

## 3. Primeiro exemplo composto

A restrição “no máximo duas raízes” falha quando o módulo deixa de ser primo. Para (n=15), considere o caso de autoaplicações de (L(15,1)) de grau (+1). A congruência de admissibilidade é
\[
a^2\equiv1\pmod{15}.
\]
Como (15=3\cdot5), o Teorema Chinês dos Restos dá quatro soluções:
\[
\boxed{a\equiv1,4,11,14\pmod{15}}.
\]
Elas se organizam em dois pares de opostos:
\[
\{1,14\},\qquad\{4,11\}.
\]
Os pares não são relacionados por sinal entre si. Portanto, (L(15,1)\to L(15,1)) é um candidato concreto para comparar torções de multiplicadores admissíveis não opostos.

## 4. O que ainda não se conclui

A existência dos quatro multiplicadores admissíveis não determina suas torções. A etapa seguinte deverá:
1. construir mapas celulares Davis–Kirk para (a=1) e (a=4), usando as mesmas convenções e bases;
2. verificar exatamente as equações de cadeia e as augmentações;
3. reduzir os cones e calcular as classes em \(\operatorname{Wh}(C_{15})\);
4. comparar (a=1) e (a=4), sem presumir igualdade ou diferença.

O caso (a=14=-1) é coberto pela simetria da etapa 418; (a=11=-4) é o oposto de (4). Assim, bastam os representantes (1) e (4) para a primeira comparação entre órbitas de sinal.

## 5. Conclusão

A pergunta sobre multiplicadores não opostos não tem exemplos nos pares de ordem prima já calculados: a própria congruência de grau restringe cada par a uma única órbita de sinal. O primeiro teste natural é a ordem composta (15), onde surgem duas órbitas admissíveis.

**Status:** restrição prima demonstrada; enumeração módulo 15 demonstrada por CRT; torções do caso composto ainda não calculadas. Nenhum cálculo anterior foi refeito e nenhuma CI remota foi executada.
