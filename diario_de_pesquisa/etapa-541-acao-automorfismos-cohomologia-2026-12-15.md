# Etapa 541 — ação dos automorfismos nas classes de extensão — 15/12/2026

## Objetivo

Determinar a ação sobre
\[
H^2(\Gamma;\mathbb Z)\cong\mathbb Z\oplus
\mathbb Z_{\gcd(6,\Delta)}
\]
e estabelecer a equivalência das classes centrais da cirurgia sob inversão da fibra e automorfismos do quociente, para \(\Delta\ge7\).

## Ação geométrica na base

Para o orbifold hiperbólico fechado de assinatura \((0;2,3,\Delta)\), com ordens distintas, a realização de Nielsen utilizada na etapa 538 reduz os automorfismos exteriores às classes de homeomorfismos do orbifold. A esfera com três pontos marcados individualmente não tem classes preservadoras de orientação não triviais; a classe que inverte orientação induz inversão nos geradores periféricos.

Em particular, na cohomologia com coeficientes triviais \(\mathbb Z\), a ação da reversão de orientação é a ação de grau \(-1\) no termo fundamental de dimensão dois. Nas restrições aos estabilizadores cônicos, a inversão do gerador cíclico atua por multiplicação por \(-1\) em \(H^2(C_m;\mathbb Z)\cong\mathbb Z/m\). Portanto a ação induzida no grupo \(H^2(\Gamma;\mathbb Z)\) é a multiplicação global por \(-1\). A classe preservadora de orientação atua como identidade.

Esta conclusão usa que os três pontos cônicos são individualmente preservados e que não há uma classe de mapeamento preservadora de orientação não trivial da esfera com três pontos marcados. Não se afirma que todo automorfismo abstrato de uma extensão total já foi classificado.

## Ação na fibra e classes de extensões

O núcleo central \(\langle h\rangle\cong\mathbb Z\) admite os dois automorfismos \(h\mapsto h^{\epsilon}\), \(\epsilon=\pm1\). Trocar a identificação do núcleo por sua inversa multiplica a classe de extensão por \(-1\).

Assim, para extensões centrais com identificações do quociente e do núcleo, a ação combinada de um automorfismo da base e de um automorfismo da fibra é:
\[
[e]\longmapsto \epsilon\,\eta\,[e],
\qquad \epsilon,\eta\in\{\pm1\},
\]
onde \(\eta=1\) para a classe exterior preservadora de orientação e \(\eta=-1\) para a reversora.

A órbita da classe é, portanto, \(\{[e],-[e]\}\). Como a inversão da fibra está disponível independentemente, a ação combinada pode também fixar a classe. Isso significa que os invariantes de extensão não identificada são classes módulo o sinal global, e não módulo unidades arbitrárias de \((\mathbb Z/\Delta)^\times\).

## Cálculo no cokernel integral

A matriz de mudanças de levantamentos é
\[
A_\Delta=
\begin{pmatrix}
1&1&1\\
2&0&0\\
0&3&0\\
0&0&\Delta
\end{pmatrix}.
\]
A classe da cirurgia na convenção da etapa 540 é
\[
e_c=[(0,1,-1,c)],\qquad c=sq.
\]

Se \(e_c=e_{c'}\), a diferença
\[
(0,0,0,c'-c)
\]
deve ser combinação inteira das colunas de \(A_\Delta\). As três últimas coordenadas forçam os coeficientes \(u=v=0\) e \(w=(c'-c)/\Delta\); a primeira coordenada força \(w=0\). Logo \(c'=c\) como inteiros na normalização, ou, após a escolha canônica do expoente de \(Z^\Delta\), \(c'\equiv c\pmod\Delta\).

Para comparar com a classe negativa, a diferença entre \((0,1,-1,c')\) e \(-(0,1,-1,c)\) tem coordenadas \((0,2,-2,c'+c)\). A coordenada de ordem 3 seria \(-2\), que não é divisível por 3. Assim, a comparação de vetores com os mesmos geradores levantados não implementa por si só a ação da reflexão na base: é necessário aplicar o mapa induzido completo antes de reduzir por mudanças de levantamento. Por isso, a igualdade do cokernel com identificações fixadas não deve ser confundida com a equivalência sob automorfismos do quociente.

## Resultado seguro sobre a terceira restrição

O resultado geométrico das etapas 536–538 dá, na componente de ordem \(\Delta\), apenas \(c\mapsto\pm c\). A inversão da fibra também troca o sinal da classe total. Portanto qualquer equivalência de extensões identificadas que venha dessas ações exige que os resíduos da terceira restrição estejam na mesma órbita de sinal:
\[
c'\equiv c\quad\text{ou}\quad c'\equiv-c\pmod\Delta.
\]
É uma condição necessária, não suficiente, até a ação integral completa sobre o cokernel ser escrita em uma base canônica e compatibilizada com os mapas de geradores.

Para \(\Delta=9\):
\[
\operatorname{Orb}(8)=\{8,1\},\qquad
\operatorname{Orb}(7)=\{7,2\}.
\]
As órbitas são disjuntas. Logo as duas classes de cirurgia não podem ser relacionadas por uma equivalência que preserve a identificação do estabilizador de ordem 9 até conjugação e inversão.

## Limite: grupos totais abstratos

Para concluir não-isomorfismo dos grupos totais, ainda se deve provar que:
1. o centro infinito \(\langle h\rangle\) é característico para toda a família considerada;
2. qualquer isomorfismo total induz um automorfismo do quociente triangular;
3. o mapa induzido no núcleo e a ação no cokernel são exatamente os descritos acima;
4. a ação integral completa não permite alterar a coordenada livre escondida pelo mapa de restrição.

As etapas 526 e 534 fornecem o resultado do centro para os casos tratados, mas a etapa atual não fecha sozinha todos os casos nem substitui a análise da ação integral. Assim, não se proclama ainda um teorema de não-isomorfismo abstrato para os grupos totais.

## Verificação computacional

O script verifica:
- equivalência no cokernel para representantes de cirurgia com identificações fixadas;
- órbitas de sinal em \(\mathbb Z/\Delta\);
- disjunção das órbitas 8 e 7 para \(\Delta=9\);
- invariância aritmética de \(\gcd(c,\Delta)\).

O programa não prova realização de Nielsen, a ação integral completa da reflexão no cokernel, nem a caracteristicidade do centro de todo grupo total.

## Conclusão

A ação geométrica na base e a inversão do núcleo só fornecem sinais; não há justificativa para quocientar os resíduos por todo o grupo de unidades. Para \(\Delta=9\), os resíduos 8 e 7 continuam em órbitas distintas sob sinal.

A equivalência integral completa das classes sob o mapa induzido da reflexão e a passagem para isomorfismos abstratos dos grupos totais permanecem como lacunas explicitamente registradas.

## Próxima etapa

Construir as matrizes integrais induzidas pelos representantes da identidade e da reflexão sobre o cokernel de \(A_\Delta\), usando uma apresentação de grupo Fuchsiano e cociclos explícitos. Em seguida, verificar se a coordenada livre preserva ou altera o critério obtido pelas restrições cônicas.

## Referências

- Hughes, S. “Cohomology of Fuchsian groups and non-Euclidean crystallographic groups.” *manuscripta mathematica* 170 (2023), 659–676.
- Zieschang, H. “On the Homeotopy Groups of Surfaces.” *Mathematische Annalen* 206 (1973), 1–21.

## Homologação

CI aprovada nas execuções `49616334214` e `49616328075`; job `verify` concluído com `success` em ambas.
