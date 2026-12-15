# Etapa 548 — isomorfismos abstratos e equivalência de extensões — 15/12/2026

## Objetivo

Fechar a passagem necessária entre um isomorfismo dos grupos totais e a equivalência das extensões centrais estudadas nas etapas 540–547. A conclusão é uma obstrução necessária à existência de isomorfismos; não se afirma uma classificação suficiente.

## 1. Centro característico

Para \(\Delta\ge6\), as etapas 526 e 543 estabeleceram:
\[
Z(G_{p/q})=\langle h\rangle\cong\mathbb Z.
\]
Como o centro é definido intrinsecamente, qualquer isomorfismo
\[
F:G_{p/q}\longrightarrow G_{p'/q'}
\]
leva centro sobre centro. Portanto:
\[
F(h)=h'^\varepsilon,\qquad \varepsilon\in\{+1,-1\}.
\]
Ele induz um isomorfismo dos quocientes:
\[
\bar F:\Gamma(2,3,\Delta)\longrightarrow
\Gamma(2,3,\Delta').
\]
As etapas 537–543 recuperam \(\Delta\) a partir do quociente (e, em particular, preservam a ordem do cone de ordem máxima no regime hiperbólico). Assim, necessariamente \(\Delta=\Delta'\).

## 2. Naturaleza da condição de equivalência de extensões

Considere uma extensão central com núcleo identificado a \(\mathbb Z\):
\[
1\to\mathbb Z\overset{\iota}{\longrightarrow}G
\overset{\pi}{\longrightarrow}\Gamma\to1.
\]
Com ação trivial de \(\Gamma\) no núcleo, sua classe pertence a \(H^2(\Gamma;\mathbb Z)\).

Um isomorfismo \(F\) dos grupos totais que leva o núcleo sobre o núcleo induz:
- um automorfismo \(\phi\) do quociente;
- o automorfismo de coeficientes \(\varepsilon:\mathbb Z\to\mathbb Z\), \(n\mapsto\varepsilon n\).

A naturalidade da classificação de extensões centrais implica a condição necessária
\[
\boxed{\phi^*[e']=\varepsilon[e]\quad\text{em }H^2(\Gamma;\mathbb Z),}
\]
com a convenção de pullback correspondente à identificação escolhida. A eventual troca de convenção substitui \(\phi\) por \(\phi^{-1}\), sem alterar a órbita considerada.

Isso não é uma hipótese geométrica adicional: decorre do próprio isomorfismo total e da característica do centro.

## 3. Ação da parte geométrica no regime hiperbólico

Para \(\Delta\ge7\), o quociente é o grupo de um orbifold hiperbólico \(S^2(2,3,\Delta)\). Os três pontos cônicos têm ordens distintas. Pelas etapas 537–538, automorfismos abstratos, módulo automorfismos internos, são realizados por homeomorfismos do orbifold; a componente orientável preserva as classes periféricas e a componente reversora inverte sua orientação.

A etapa 542 calculou a ação da reflexão em coordenadas do grupo de extensões. Para
\[
v=(d,a,b,c),
\]
ela é
\[
T_\Delta(v)=(a,a,-b,\Delta d-c).
\]
Se \(r_1,r_2,r_3\) são as colunas da matriz de mudanças de levantamento
\[
A_\Delta=
\begin{pmatrix}
1&1&1\\
2&0&0\\
0&3&0\\
0&0&\Delta
\end{pmatrix},
\]
temos
\[
T(r_1)=r_1+r_3,\quad
T(r_2)=-r_2+r_3,\quad
T(r_3)=0,
\]
e, para todo \(v=(d,a,b,c)\),
\[
T(v)+v=a r_1+d r_3.
\]
Logo, no cokernel:
\[
[T(v)]=-[v].
\]
A componente geométrica age, portanto, por \(+I\) ou \(-I\) em \(H^2\), conforme a orientação.

## 4. Ação no núcleo e órbita necessária

O isomorfismo do núcleo é \(n\mapsto\varepsilon n\), com \(\varepsilon=\pm1\), e induz multiplicação por \(\varepsilon\) na classe cohomológica. Combinando a ação geométrica e a ação nos coeficientes, a ação total necessária sobre a classe pertence a
\[
\boxed{\{+I,-I\}.}
\]
As duas inversões podem cancelar-se; por isso, não se deve tratar a inversão do gerador central como uma ação independente que automaticamente cria novas classes fora dessa órbita.

Consequentemente, para \(\Delta\ge7\), um isomorfismo dos grupos totais exige que as classes de extensão estejam na mesma órbita de sinal no cokernel. Em coordenadas uniformes da etapa 546:
\[
(\tau,\nu)\sim(-\tau,-\nu).
\]
Para \(\Delta=9\), as classes primitivas da etapa 547 com \((\Delta,|p|)=(9,3)\) têm representantes \((1,1)\) e \((1,-1)\), cujas órbitas são disjuntas. Portanto, **os grupos totais correspondentes não são isomorfos**, sob as hipóteses e a identificação cohomológica explicitadas acima.

Esta é uma conclusão de não isomorfismo abstrato, não apenas uma distinção com o fibrado e a base fixados.

## 5. Limites e casos ainda separados

- A redução geométrica por realização de automorfismos foi usada no regime hiperbólico \(\Delta\ge7\).
- \(\Delta=6\) é euclidiano e requer análise própria do grupo de automorfismos do quociente; não se transfere automaticamente o argumento hiperbólico.
- Os casos esféricos \(1\le\Delta\le5\) já têm tratamento independente nas etapas 531–533.
- A condição de mesma órbita é necessária. Não foi provado que ela seja suficiente para isomorfismo dos grupos totais em toda a família.
- A auditoria computacional abaixo verifica identidades matriciais; a realização de automorfismos e a naturalidade da classificação de extensões são argumentos teóricos, não consequências do script.

## 6. Verificação computacional

O script testa para \(1\le\Delta\le300\):
- a ação \(T_\Delta\) nas três relações de mudança de levantamento;
- a identidade \(T_\Delta(v)+v=a r_1+d r_3\) em uma malha de vetores;
- o caráter involutivo das ações de inversão;
- a compatibilidade da ação de sinal com as órbitas conjuntas.

A faixa finita é uma auditoria de implementação, não substitui a prova algébrica geral.

## Conclusão

Para \(\Delta\ge7\), o centro característico força qualquer isomorfismo total a induzir um isomorfismo do quociente e uma equivalência de extensões. A ação permitida sobre a classe cohomológica é a órbita de sinal já calculada. Isso fecha a lacuna lógica que separava as órbitas disjuntas de uma conclusão sobre não isomorfismo abstrato, ao menos para os pares em que a disjunção foi demonstrada.

## Próxima etapa

Examinar cuidadosamente a hipótese de realização dos automorfismos abstratos do grupo triangular por homeomorfismos do orbifold e formalizar a aplicação ao caso \(\Delta=9\), com referências primárias e sem ampliar indevidamente a conclusão para \(\Delta=6\) ou para suficiência geral.

## Homologação

CI aprovada: execução `49619931754`, job `verify` concluído com `success`. Uma execução inicial (`49619811312`) falhou por uma asserção de auditoria excessivamente forte; a verificação foi corrigida e a execução final passou.
