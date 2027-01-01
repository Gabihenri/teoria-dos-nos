# AH.7.822-C15 — sistema linear para seção global finita

**Data:** 2027-01-01  
**Estado:** verificador e workflow criados; CI pendente.

## Motivação

A enumeração direta de todas as correções lineares dos
cochains de dois geradores é combinatoriamente cara.
Como as relações de apresentação são avaliadas em um
grupo de classe dois e as correções h:V→Z são lineares,
as condições sobre as 24 coordenadas de correção formam
um sistema afim sobre F₂ para cada par de transformações
centrais dos geradores.

## Método

Para cada par de mapas centrais C₁,C₂:
1. construir os levantamentos quadráticos canônicos;
2. avaliar as relações da apresentação no levantamento
   base e nas 24 perturbações lineares elementares;
3. obter a matriz de coeficientes e o termo independente;
4. resolver por eliminação de Gauss em F₂.

As relações testadas são r⁴=s²=1, srs=r⁻¹ para D8,
e s²=t³=(st)⁴=1 para S4. A formulação inclui todas as
correções lineares possíveis dos levantamentos dos geradores.

## Limites

A decisão é para os quocientes finitos de classe dois
dos modelos M2/M3, k=1,2,3. Não decide a cisão integral
de Aut(N_v), nem determina Wh(C15).
