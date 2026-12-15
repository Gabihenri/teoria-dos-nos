# Etapa 216 — Resolução graduada e homologia da álgebra envelopante — 15/12/2026

## 1. Objetivo e distinção de escopo

A Etapa 215 estabeleceu a mildness integral da apresentação dos Borromeanos. Nesta etapa extraímos uma consequência homológica concreta: a álgebra graduada associada possui dimensão cohomológica graduada dois e uma resolução livre explícita do módulo trivial.

É essencial não confundir esse resultado com a dimensão cohomológica ordinária do grupo discreto. Anick observa expressamente que mildness de grupos discretos não implica, em geral, dimensão cohomológica dois; seu artigo dá exemplos mild com dimensão cohomológica infinita e três. A conclusão desta etapa diz respeito à álgebra graduada A=gr(ZG), não automaticamente aos módulos sobre ZG nem a H^*(G;M).

## 2. Álgebra graduada

Pela Etapa 215 e pelo Teorema 1.1 de Anick, temos

    A=gr(ZG) ≅ U(g) ≅ Z<x,y,z>/(rho1,rho2')

com

    rho1  = xyz - xzy - yzx + zyx
    rho2' = yzx - yxz - zxy + xzy.

Os dois relatores são homogêneos de grau três. O Hilbert series é

    H_A(t)=1/(1-3t+2t^3).

## 3. Resolução livre explícita

Considere módulos livres graduados à direita sobre A. Escrevemos A(-d) para o módulo livre cujo gerador tem grau d. Defina

    0 -> A(-3)^2 --d2--> A(-1)^3 --d1--> A --epsilon--> Z -> 0.

Com bases e_x,e_y,e_z no termo A(-1)^3 e f_1,f_2 no termo A(-3)^2, os mapas são

    d1(e_x)=x,  d1(e_y)=y,  d1(e_z)=z,

    d2(f1)= e_x (yz-zy) - e_y zx + e_z yx,
    d2(f2)= e_y (zx-xz) - e_z xy + e_x zy.

Os coeficientes estão à direita, como exige a convenção de módulos à direita.

A composição é nula:

    d1 d2(f1) = x(yz-zy)-yzx+zyx = rho1,
    d1 d2(f2) = y(zx-xz)-zxy+xzy = rho2'.

Esses elementos são zero em A por definição.

**Exatidão.** A sequência não é declarada exata apenas porque a composição é zero. A exatidão decorre do teorema de inércia de Anick. Em seu artigo de 1987, Corolário 1.7, a inércia caracteriza a exatidão da sequência de módulos associada à apresentação; Corolário 1.8 aplica o resultado à álgebra graduada do anel de grupo de um grupo mild. Como os dois relatores são inertes sobre Z pela Etapa 215, a sequência acima é uma resolução livre do módulo trivial.

Assim, a dimensão projetiva graduada do módulo trivial é exatamente dois: o termo de homologia em grau homológico dois não é zero, pois possui dois geradores.

## 4. Tor e Ext graduados

Tensorizando a resolução com o módulo trivial Z, à esquerda, os diferenciais induzidos se anulam: todos os coeficientes de d1 e d2 pertencem ao ideal de augmentation. Portanto,

    Tor_0^A(Z,Z) = Z                 em grau interno 0,
    Tor_1^A(Z,Z) = Z^3               em grau interno 1,
    Tor_2^A(Z,Z) = Z^2               em grau interno 3,
    Tor_i^A(Z,Z) = 0                 para i >= 3.

O polinômio de Poincaré bigraduado é

    P_A(s,t)=1+3st+2s^2t^3.

A resolução também implica Ext_A^i(Z,M)=0 para todo módulo graduado M e todo i>2, na categoria graduada considerada por Anick. Esse é o sentido preciso de dimensão cohomológica graduada dois.

## 5. Recuperação do Hilbert series

A característica de Euler graduada da resolução dá

    1=H_A(t)(1-3t+2t^3),

logo

    H_A(t)=1/(1-3t+2t^3).

A identidade coincide com a série obtida pela mildness e pelo PBW na Etapa 210. Agora ela aparece também como consequência da resolução livre explícita.

## 6. O que não foi concluído

Não concluímos que cd(G)=2 a partir da resolução acima. O anel A é o graduado de ZG, enquanto a dimensão cohomológica ordinária requer uma resolução projetiva sobre o anel de grupo ZG (ou uma prova topológica independente). Anick, no final da seção 1, afirma que a tentativa de deduzir a dimensão cohomológica ordinária de um grupo discreto mild a partir da dimensão graduada não funciona em geral. Ele apresenta contraexemplos explícitos.

Para o grupo dos Borromeanos, uma prova topológica independente pode ser investigada usando o exterior do enlace como variedade tridimensional hiperbólica com bordo não vazio e sua estrutura de tipo de homotopia. Isso será tratado separadamente; não é usado nesta etapa.

## 7. Auditoria computacional

O script scripts/borromean_graded_resolution_audit.py verifica com aritmética inteira:
- as duas decomposições dos relatores pelos geradores iniciais;
- as identidades d1*d2(f_i)=rho_i;
- a identidade de Hilbert até grau 20.

O script não prova exatidão em todos os graus. Essa parte é fornecida pelo teorema de inércia de Anick (Corolários 1.7 e 1.8), aplicado à apresentação integral da Etapa 215.

## 8. Referências

- D. J. Anick, “Inert sets and the Lie algebra associated to a group”, Journal of Algebra 111 (1987), 154–165, em especial Corolários 1.7 e 1.8 e a observação subsequente sobre dimensão cohomológica graduada versus ordinária. DOI: 10.1016/0021-8693(87)90246-8.
- A. I. Suciu e H. Wang, “Cup products, lower central series, and holonomy Lie algebras”, Journal of Pure and Applied Algebra 223 (2019), 3359–3385, Exemplo 7.7; arXiv:1701.07768.

Bibliografia preliminar e não exaustiva.

## 9. Próxima etapa

Etapa 217 — investigar separadamente a dimensão cohomológica ordinária do grupo dos Borromeanos por via topológica, identificando com precisão o modelo K(G,1), o bordo do exterior do enlace e a dimensão geométrica mínima.