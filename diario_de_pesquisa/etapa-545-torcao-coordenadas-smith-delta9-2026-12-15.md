# Etapa 545 — torção em coordenadas de Smith: caso \(\Delta=9\) — 15/12/2026

## Objetivo

Determinar a componente torsional da classe cirúrgica em um caso hiperbólico concreto e testar se ela distingue cirurgias com os mesmos valores de \((\Delta,|p|)\). A etapa usa a apresentação cohomológica e a ação por sinal estabelecidas nas etapas 540 e 542, sem extrapolar automaticamente o cálculo de \(\Delta=9\) para todo \(\Delta\ge7\).

## 1. Cokernel para \(\Delta=9\)

A matriz de mudanças de levantamentos é
\[
A_9=\begin{pmatrix}
1&1&1\\
2&0&0\\
0&3&0\\
0&0&9
\end{pmatrix}.
\]
Considere a matriz inteira
\[
U=\begin{pmatrix}
1&0&0&0\\
-2&1&1&0\\
-6&3&2&1\\
-18&9&6&2
\end{pmatrix}.
\]
Temos \(\det U=1\), logo \(U\) é unimodular. Além disso,
\[
UA_9=
\begin{pmatrix}
1&1&1\\
0&1&-2\\
0&0&3\\
0&0&0
\end{pmatrix}.
\]
As duas primeiras coordenadas são eliminadas livremente pela imagem; a terceira coordenada da imagem é exatamente \(3\mathbb Z\); a quarta é sempre zero. Portanto:
\[
\boxed{\operatorname{coker}(A_9)\cong\mathbb Z\oplus\mathbb Z/3.}
\]
Para um vetor \(v=(d,a,b,c)\), as coordenadas do cokernel são:
\[
\boxed{
\tau(v)=-6d+3a+2b+c\pmod3,\qquad
\nu(v)=-18d+9a+6b+2c.
}
\]
Aqui \(\tau\) é a coordenada torsional e \(\nu\) a coordenada livre.

## 2. Duas cirurgias primitivas com os mesmos \((\Delta,|p|)\)

Considere:
\[
(p,q)=(3,-1),\quad s=+1,
\]
e
\[
(p,q)=(3,2),\quad s=-1.
\]
Ambos são primitivos:
\[
\gcd(3,-1)=\gcd(3,2)=1,
\]
e satisfazem \(p-6q=s\Delta\) com \(\Delta=9\).

As classes cirúrgicas são:
\[
e_1=(0,1,-1,-1),\qquad e_2=(0,1,-1,-2).
\]
Aplicando as coordenadas de Smith:
\[
(\tau(e_1),\nu(e_1))=(0,1),
\]
\[
(\tau(e_2),\nu(e_2))=(2,-1).
\]

A coordenada livre difere apenas por sinal, como esperado para o mesmo \(|p|\). Contudo, a coordenada torsional é diferente.

## 3. Órbitas sob inversões

As etapas 538 e 542 identificaram, no regime hiperbólico considerado, a ação geométrica do automorfismo de reflexão do quociente como \(-\mathrm{id}\) na classe integral; a inversão do gerador central também atua por \(-1\). Assim, as ações de sinal relevantes levam:
\[
(\tau,\nu)\longmapsto(-\tau,-\nu).
\]
As órbitas dos dois exemplos são:
\[
\mathcal O_1=\{(0,1),(0,-1)\},
\]
\[
\mathcal O_2=\{(2,-1),(1,1)\}.
\]
Elas são disjuntas. Logo, dentro do quadro de equivalência de extensões centrais estabelecido nas etapas anteriores, essas classes não são equivalentes por tais ações.

**Consequência condicional importante:** se toda isomorfia abstrata dos grupos totais induz exatamente uma das ações de base e fibra já classificadas, os grupos dos dois exemplos não são isomorfos, apesar de terem \((\Delta,|p|)=(9,3)\). O passo de identificação entre isomorfias abstratas totais e equivalências de extensões deve permanecer explícito; esta etapa não o substitui por uma suposição.

## 4. O que o exemplo demonstra — e o que não demonstra

O cálculo demonstra rigorosamente que a componente torsional não pode ser descartada ao comparar classes de extensão com \(\Delta=9\). A componente livre sozinha registra \(|p|\), mas não distingue os dois exemplos.

Não se conclui que a classificação de todos os grupos totais para \(\Delta\ge7\) esteja resolvida. Ainda é necessário:
1. formalizar completamente a passagem de isomorfismos abstratos dos grupos totais para equivalências das extensões centrais;
2. calcular as coordenadas torsionais para cada classe de divisibilidade de \(\gcd(6,\Delta)\);
3. determinar todas as órbitas admissíveis para cada \(\Delta\);
4. tratar \(\Delta=6\) separadamente.

## 5. Verificação computacional

O script verifica:
- unimodularidade de \(U\);
- a forma da imagem \(UA_9\);
- as coordenadas \(\mathbb Z\oplus C_3\);
- a primitividade dos dois pares de cirurgia;
- as coordenadas de Smith e a disjunção das órbitas por sinal.

A demonstração de \(U\) unimodular e da forma de \(UA_9\) é uma verificação algébrica exata. O código é uma auditoria reprodutível desses cálculos, não uma prova de que todas as isomorfias abstratas dos grupos totais sejam capturadas pela ação considerada.

## Conclusão

Para \(\Delta=9\), a componente torsional da classe cirúrgica é:
\[
\tau(e_{p/q})=1+sq\pmod3.
\]
Os pares primitivos \((3,-1)\) e \((3,2)\) produzem, respectivamente, as coordenadas \((0,1)\) e \((2,-1)\) em \(C_3\oplus\mathbb Z\). Suas órbitas por sinal são disjuntas.

A etapa estabelece uma obstrução cohomológica concreta à equivalência das extensões, e indica que \((\Delta,|p|)\) não contém toda a informação da classe central.

## Próxima etapa

Construir uma descrição uniforme da componente torsional para os três casos \(g=\gcd(6,\Delta)\in\{2,3,6\}\), com coordenadas de Smith adaptadas a \(\Delta\), e depois comparar as órbitas das classes cirúrgicas.

## Referências internas

- Etapa 540 — restrição e grupo \(H^2\).
- Etapa 542 — ação da reflexão no cokernel.
- Etapa 543 — centro característico e recuperação de \(\Delta\).
- Etapa 544 — coordenada livre da classe cirúrgica.

## Homologação

CI aprovada na execução `49618213134`; job `verify` concluído com `success`. As duas execuções anteriores falharam por uma expectativa de sinal incorreta na coordenada livre; a convenção foi corrigida e a execução final passou.
