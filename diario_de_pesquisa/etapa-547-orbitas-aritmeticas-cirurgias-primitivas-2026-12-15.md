# Etapa 547 — órbitas aritméticas das cirurgias primitivas — 15/12/2026

## Objetivo

Determinar quais sinais \(s\) são possíveis para uma cirurgia primitiva com \(\Delta\) e \(|p|\) fixados, e comparar as órbitas conjuntas das classes em coordenadas uniformes da etapa 546.

## 1. Critério de primitividade simplificado

A relação da cirurgia é
\[
p-6q=s\Delta,\qquad s\in\{\pm1\}.
\]
Como \(s=\pm1\),
\[
\gcd(p,q)=\gcd(6q+s\Delta,q)=\gcd(\Delta,q).
\]
Logo:
\[
\boxed{\gcd(p,q)=1\iff\gcd(q,\Delta)=1.}
\]
Para \(|p|=P>0\), podemos escolher o representante \(p=P\), pois trocar \((p,q)\) por \((-p,-q)\) também troca \(s\) por \(-s\) e preserva \(sq\), portanto preserva a classe cirúrgica.

Para cada sinal \(s\), a única possibilidade é
\[
q_s=\frac{P-s\Delta}{6}.
\]
Ela existe se e somente se \(P\equiv s\Delta\pmod6\), e é primitiva se e somente se
\[
\gcd\left(\frac{P-s\Delta}{6},\Delta\right)=1.
\]

## 2. Quando os dois sinais são possíveis?

As duas congruências
\[
P\equiv\Delta\pmod6,\qquad P\equiv-\Delta\pmod6
\]
são simultaneamente satisfeitas exatamente quando
\[
2\Delta\equiv0\pmod6,
\]
isto é, quando \(3\mid\Delta\).

Assim:
- \(g=\gcd(6,\Delta)=2\): no máximo um sinal é aritmeticamente possível;
- \(g=3\) ou \(g=6\): ambos os sinais podem ser congruentemente possíveis, mas a primitividade deve ser testada separadamente.

Para cada sinal admissível, a classe em coordenadas da etapa 546 é
\[
\boxed{(\tau,\nu)=\left(1,\frac{sP}{g}\right).}
\]
A integralidade de \(P/g\) decorre de \(g\mid P\), já que \(P=6q+s\Delta\).

## 3. Órbitas conjuntas

A ação de sinal considerada nas etapas anteriores é
\[
(\tau,\nu)\mapsto(-\tau,-\nu).
\]
Se os dois sinais \(s=\pm1\) são primitivos para o mesmo \((\Delta,P)\), as classes são
\[
(1,P/g),\qquad(1,-P/g).
\]
Para \(P>0\), elas têm órbitas disjuntas quando \(g=3\) ou \(g=6\), pois \(1\not\equiv-1\pmod g\). Para \(g=2\), a congruência torsional não distingue os sinais, mas a análise aritmética já mostra que não há dois candidatos \(s\) distintos.

Exemplo:
\[
\Delta=9,\quad P=3.
\]
Os dois sinais produzem:
\[
s=+1,\ q=-1,\quad (1,1);
\qquad
s=-1,\ q=2,\quad (1,-1).
\]
Ambos são primitivos, pois \(\gcd(-1,9)=\gcd(2,9)=1\), e suas órbitas conjuntas por sinal são disjuntas.

Isso é uma distinção de órbitas de classes de extensão sob o grupo de ações já calculado. Não se afirma ainda, sem a etapa de controle total dos isomorfismos, que ela por si só classifique os grupos totais abstratos.

## 4. Caso \(p=0\)

Se \(p=0\), então
\[
-6q=s\Delta,\qquad q=-s\Delta/6.
\]
A integridade exige \(6\mid\Delta\), e a primitividade exige
\[
1=\gcd(0,q)=|q|=\Delta/6.
\]
Logo:
\[
\boxed{p=0\text{ é primitivo somente para }\Delta=6,\quad q=\pm1.}
\]
Isso confirma que a exceção euclidiana primitiva é isolada. Para \(\Delta=6k\), \(k>1\), não há cirurgia primitiva com \(p=0\).

## 5. Conclusões por regime

- \(g=2\): no máximo uma classe cirúrgica para cada \((\Delta,P)\), antes de qualquer equivalência geométrica.
- \(g=3\): podem existir duas classes primitivas com o mesmo \((\Delta,P)\), e suas órbitas conjuntas por sinal são disjuntas.
- \(g=6\): a mesma possibilidade de dois sinais e órbitas disjuntas ocorre; o caso \(P=0\) é possível apenas em \(\Delta=6\).

A condição \(\gcd(q,\Delta)=1\) é a restrição aritmética exata. Não há um terceiro sinal ou uma escolha adicional de \(q\): para cada \((P,s,\Delta)\), \(q_s\) é determinado.

## 6. Verificação computacional

O script testa todos os \(\Delta\) e \(P\) entre 1 e 300:
- equivalência entre as duas condições de primitividade;
- congruências para existência de cada sinal;
- impossibilidade de dois sinais para \(g=2\);
- disjunção das órbitas quando \(g=3,6\) e ambos são primitivos;
- exemplo \((\Delta,P)=(9,3)\);
- unicidade do caso primitivo \(p=0\).

As identidades algébricas das seções 1–4 são as provas gerais; a enumeração é uma auditoria de implementação.

## Conclusão

Para \(|p|=P>0\), as classes cirúrgicas possíveis são parametrizadas pelos sinais
\[
s\in\{\pm1\},\quad
P\equiv s\Delta\pmod6,\quad
\gcd\left(\frac{P-s\Delta}{6},\Delta\right)=1,
\]
e têm coordenadas
\[
\boxed{(1,sP/g).}
\]
Para \(g=3,6\), os dois sinais, quando ambos primitivos, produzem órbitas conjuntas disjuntas. Isso fornece uma descrição aritmética precisa das classes candidatas.

## Próxima etapa

Investigar a passagem de isomorfismos abstratos dos grupos totais para equivalências das extensões centrais: demonstrar quais características intrínsecas recuperam o subgrupo central, o quociente triangular e a ação permitida sobre a classe de extensão, com tratamento separado de \(\Delta=6\).

## Referências internas

- Etapa 534 — centro e recuperação de \(\Delta,|p|\).
- Etapa 542 — reflexão e ação no cokernel.
- Etapa 543 — centro característico.
- Etapa 546 — coordenadas uniformes do cokernel.

## Homologação

CI aprovada nas execuções `49619473966` e `49619465881`; job `verify` concluído com `success` em ambas.
