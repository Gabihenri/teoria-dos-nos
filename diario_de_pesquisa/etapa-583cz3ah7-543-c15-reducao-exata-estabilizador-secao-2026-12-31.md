# AH.7.543-C15 — redução exata do estabilizador da seção

**Data:** 31/12/2026

## Objetivo

Combinar a rede integral de AH.542 com a condição de centralidade em N_c e com a equação da coordenada central de x phi(x)=1.

## Redução

Para cada modelo, escreva v=m b_1+n b_2, onde b_1,b_2 é a base inteira de ker_Z(I+H) calculada em AH.542. Como as condições de centralidade e a coordenada central são tomadas módulo 2, dependem apenas de (m,n) módulo 2. Portanto, há somente quatro resíduos a examinar por tupla de parâmetros.

A centralidade exige [x,t_j]=1 para os quatro geradores. No grupo de classe dois, isso equivale ao sistema linear sobre F2:
[
sum_{i
e j} v_i c_{\min(i,j),\max(i,j)}=0,quad j=0,1,2,3.
]
Depois de impor essa condição, a equação x phi(x)=1 reduz-se à coordenada central em F2; a parte vetorial já se anula por v em ker(I+H). A coordenada k de x=(v,k) cancela em x phi(x), pois phi fixa z e z tem ordem dois.

## Verificador

O arquivo verificadores/ah7543_c15_exact_section_stabilizer.py:
1. percorre todas as tuplas binárias que passam pela auditoria exata de relações AH.531;
2. percorre os quatro resíduos (m,n) módulo 2 da rede de AH.542;
3. impõe centralidade pelos quatro comutadores;
4. verifica a coordenada central de x phi(x).

A execução lista, para cada modelo, o número de parâmetros admissíveis, os candidatos centrais e as soluções do estabilizador. A redução aos quatro resíduos é exata dentro do ansatz, pois os critérios dependem apenas das coordenadas módulo 2.

## Classificação e limites

- **Estruturalmente demonstrado:** redução da condição de estabilizador a quatro resíduos por parâmetro admissível, uma vez estabelecidas as bases integrais de AH.542.
- **Computacionalmente auditado:** contagem e satisfação das equações pelo verificador, sujeitas ao CI.
- **Escopo:** somente o ansatz de classe dois e os parâmetros que satisfazem a auditoria de relações implementada.
- **Em aberto:** classificação de extensões fora do ansatz; identificação com classes ordinárias de H²; classe de Whitehead em C15.

## Próximo passo

AH.544 deve interpretar as soluções do estabilizador como subgrupo da rede integral, explicitar os geradores e estabilizadores por modelo/tupla e verificar se a ação de mudanças de levantamento AH.530 preserva ou permuta essas soluções.
