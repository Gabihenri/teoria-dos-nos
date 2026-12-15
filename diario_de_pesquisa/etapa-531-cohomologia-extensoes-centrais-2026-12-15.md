# Etapa 531 — cohomologia das extensões centrais — 15/12/2026

## Objetivo

Calcular \(H^2(B_\Delta;C_{|p|})\), com ação trivial nos coeficientes, e localizar a classe da extensão central da etapa 530.

## Multiplicadores de Schur dos grupos binários

Os grupos \(B_\Delta\) são subgrupos finitos de \(SU(2)\). Feng, Hanany, He e Prezas demonstram que todos os subgrupos finitos de \(SU(2)\) têm multiplicador de Schur trivial:
\[
H^2(B_\Delta;\mathbb C^\times)=0.
\]
Para grupos finitos, isso implica \(H_2(B_\Delta;\mathbb Z)=0\), pois \(\mathbb C^\times\) é divisível e o multiplicador de Schur é o dual do segundo homólogo integral.

As abelianizações são:
\[
(B_2)_{\rm ab}\cong C_4,\quad
(B_3)_{\rm ab}\cong C_3,\quad
(B_4)_{\rm ab}\cong C_2,\quad
(B_5)_{\rm ab}=0.
\]
No caso binário diedral, \(B_2=\mathrm{Dic}_3\), e a abelianização cíclica de ordem quatro decorre da apresentação dicyclic.

## Cálculo de cohomologia

Pelo teorema dos coeficientes universais para cohomologia de grupos,
\[
0\to \operatorname{Ext}^1(H_1(B_\Delta;\mathbb Z),C_{|p|})
\to H^2(B_\Delta;C_{|p|})
\to \operatorname{Hom}(H_2(B_\Delta;\mathbb Z),C_{|p|})
\to0.
\]
Como \(H_2=0\), resulta
\[
H^2(B_\Delta;C_{|p|})
\cong \operatorname{Ext}^1(H_1(B_\Delta),C_{|p|}).
\]
Para grupos cíclicos, \(\operatorname{Ext}^1(C_m,C_n)\cong C_{\gcd(m,n)}\). A aritmética das inclinações primitivas \(p=6q\pm\Delta\) fornece:
- \(\Delta=2\): \(4\mid p\), portanto \(H^2(B_2;C_{|p|})\cong C_4\).
- \(\Delta=3\): \(3\mid p\), portanto \(H^2(B_3;C_{|p|})\cong C_3\).
- \(\Delta=4\): \(2\mid p\), portanto \(H^2(B_4;C_{|p|})\cong C_2\).
- \(\Delta=5\): \(H^2(B_5;C_{|p|})=0\).

Em síntese:
\[
\boxed{
H^2(B_\Delta;C_{|p|})\cong
\begin{cases}
C_4,&\Delta=2,\\
C_3,&\Delta=3,\\
C_2,&\Delta=4,\\
0,&\Delta=5.
\end{cases}}
\]

## Classe da extensão de cirurgia

A extensão da etapa 530 é não cindida para \(\Delta=2,3,4\), logo sua classe é não nula. Como os grupos de cohomologia nos casos \(\Delta=3,4\) têm ordem prima, a classe é necessariamente geradora.

Para \(\Delta=2\), podemos identificar a classe com mais precisão. A classe de \(x_1\) gera \((B_2)_{\rm ab}\cong C_4\), e na extensão integral \(x_1^2=h\). Portanto
\[
x_1^4=h^2,
\]
que é o gerador escolhido do núcleo \(C_{|p|}=\langle h^2\rangle\). Na descrição de extensões abelianas associada a \(\operatorname{Ext}^1(C_4,C_{|p|})\cong C_4\), isso representa a classe \(1\pmod4\), um gerador. A classe exata depende da identificação escolhida do núcleo com \(C_{|p|}\); inverter o gerador troca \(1\) por \(-1\).

Para \(\Delta=5\), \(H^2=0\), portanto existe uma única classe de extensão central, a classe trivial. Isso recupera a cisão demonstrada na etapa 530.

## Consequência e limite

A etapa determina o grupo de cohomologia e identifica a classe da extensão como geradora nos quatro regimes (classe trivial em \(\Delta=5\)). Não demonstra, por si só, que inclinações diferentes com o mesmo \(\Delta\) e \(|p|\) produzem apresentações isomorfas sob todas as identificações possíveis; essa questão requer estudar automorfismos do quociente e do núcleo e a órbita da classe sob essas ações.

## Verificação computacional

O script testa, para uma faixa simétrica de inclinações primitivas, as divisibilidades necessárias e a ordem dos grupos \(\operatorname{Ext}^1(C_m,C_{|p|})\). A conclusão \(H_2(B_\Delta;\mathbb Z)=0\) é um teorema importado da literatura e está explicitamente separada da verificação aritmética.

## Referência bibliográfica

B. Feng, A. Hanany, Y.-H. He e N. Prezas, “Discrete Torsion, Non-Abelian Orbifolds and the Schur Multiplier”, *Journal of High Energy Physics* 2001(01), 033; preprint arXiv:hep-th/0010023. A seção 3.1 trata dos subgrupos finitos de \(SU(2)\) e conclui a trivialidade de seus multiplicadores de Schur. Conferir a versão publicada e a convenção cohomológica antes de citação formal.

## Homologação

Aguardar CI.
