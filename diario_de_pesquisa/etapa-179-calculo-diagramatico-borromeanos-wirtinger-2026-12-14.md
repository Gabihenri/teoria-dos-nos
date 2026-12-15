# Etapa 179 — Cálculo diagramático dos borromeanos por Wirtinger — 14/12/2026

## 1. Objetivo

Obter a longitude de uma componente dos anéis borromeanos a partir das relações de Wirtinger do diagrama, e calcular seu coeficiente de Magnus de grau dois. A meta é verificar diagramaticamente o invariante triplo de Milnor, sem pressupor a palavra comutadora.

## 2. Convenções e apresentação de Wirtinger

Fixamos a escolha de diagrama, orientação, basamentos e rótulos usada no Exemplo 3.6 de Jean-Baptiste Meilhan, *Linking number and Milnor invariants*. Os três meridianos principais são \(m_1,m_2,m_3\); os três arcos adicionais recebem meridianos \(n_1,n_2,n_3\).

Uma apresentação de Wirtinger compatível com esses rótulos é:
\[
\begin{aligned}
n_1&=m_3m_1m_3^{-1},&
n_2&=m_1m_2m_1^{-1},&
n_3&=m_2m_3m_2^{-1},\\
m_2&=n_1^{-1}n_2n_1,&
m_3&=n_2^{-1}n_3n_2,&
m_1&=n_3^{-1}n_1n_3.
\end{aligned}
\]
Cada relação é uma relação de conjugação no cruzamento correspondente. A apresentação e o esquema de rótulos dependem da escolha de diagrama e orientação; não devem ser transplantados para outro desenho sem relabelar os arcos e conferir os sinais.

## 3. Longitude da terceira componente

Para o basamento adotado, o percurso paralelo à terceira componente fornece a longitude preferida
\[
\lambda_3=m_2^{-1}n_2.
\]
Usando a relação \(n_2=m_1m_2m_1^{-1}\), obtemos:
\[
\boxed{\lambda_3=m_2^{-1}m_1m_2m_1^{-1}.}
\]
Esta é a palavra diagramática explícita registrada no Exemplo 3.6 de Meilhan. O ponto-base e os caminhos de basamento fazem parte dos dados: outra escolha pode alterar a palavra por conjugação ou pelas indeterminações próprias da teoria de Milnor.

## 4. Expansão de Magnus até grau dois

Trabalhamos no anel de séries formais não comutativas e usamos:
\[
\begin{aligned}
E(m_1)&=1+X_1,& E(m_2)&=1+X_2,\\
E(m_1^{-1})&=1-X_1+X_1^2+O(3),&
E(m_2^{-1})&=1-X_2+X_2^2+O(3).
\end{aligned}
\]
Então
\[
E(\lambda_3)=
(1-X_2+X_2^2)(1+X_1)(1+X_2)(1-X_1+X_1^2)+O(3).
\]
Multiplicando sem comutar as variáveis e descartando termos de grau pelo menos três:
\[
\boxed{E(\lambda_3)=1+X_1X_2-X_2X_1+O(3).}
\]
Em particular, o coeficiente de \(X_1X_2\) é \(+1\), e o de \(X_2X_1\) é \(-1\).

## 5. Relação com o comutador da etapa anterior

Com a convenção \([x,y]=xyx^{-1}y^{-1}\), a palavra exata obtida é
\[
\lambda_3=[m_2^{-1},m_1].
\]
Ela não é literalmente \([m_1,m_2]\) no grupo livre. Entretanto, no quociente de classe dois \(F/F_3\), os comutadores são centrais e
\[
[m_2^{-1},m_1]=[m_1,m_2]\pmod{F_3}.
\]
A expansão de Magnus confirma a igualdade dos termos de grau dois. Assim, a formulação da Etapa 178 deve ser lida como igualdade no quociente nilpotente relevante, não como igualdade de palavras no grupo livre.

## 6. Invariante triplo

Os números de enlace par a par dos borromeanos são todos zero. Portanto, a indeterminação \(\Delta(123)\), máximo divisor comum dos invariantes de comprimento dois pertinentes, é zero; o coeficiente é um inteiro bem definido.

Com as convenções deste cálculo:
\[
\boxed{\bar\mu(123)=1.}
\]
Pelas relações cíclicas para três componentes algebricamente split:
\[
\bar\mu(123)=\bar\mu(231)=\bar\mu(312)=1,
\]
e
\[
\bar\mu(132)=\bar\mu(213)=\bar\mu(321)=-1.
\]
Reversões de orientação ou convenções de basamento podem alterar a apresentação e os sinais. O resultado invariável a ser destacado é o valor não nulo de módulo um, que distingue os borromeanos do unlink.

## 7. Auditoria e ressalvas

- **Derivação diagramática:** a longitude \(\lambda_3=m_2^{-1}n_2\) é lida no diagrama com o basamento escolhido.
- **Eliminação do arco auxiliar:** a relação de Wirtinger \(n_2=m_1m_2m_1^{-1}\) fornece a palavra apenas nos meridianos principais.
- **Cálculo algébrico:** a expansão não comutativa produz o coeficiente \(+1\) de \(X_1X_2\).
- **Correção de precisão:** a palavra exata é \(m_2^{-1}m_1m_2m_1^{-1}\); sua identificação com \([m_1,m_2]\) vale no quociente \(F/F_3\), não no grupo livre.
- **Independência:** a passagem do coeficiente dependente de escolhas ao invariante de Milnor é garantida pelo teorema geral, e aqui a indeterminação é zero porque os números de enlace par a par desaparecem.
- **Limite:** esta etapa reproduz uma computação publicada; não reivindica nova apresentação nem prova independente do teorema de Milnor.
- **Originalidade/prioridade:** nenhuma reivindicação.
- **Bibliografia:** preliminar e não exaustiva.

## 8. Referências

- J.-B. Meilhan, “Linking number and Milnor invariants”, arXiv:1812.03319, Exemplo 3.6, especialmente a apresentação de Wirtinger, a longitude \(\lambda_3=m_2^{-1}n_2=m_2^{-1}m_1m_2m_1^{-1}\) e a expansão de Magnus. https://arxiv.org/abs/1812.03319
- B. Mellor e P. Melvin, “A geometric interpretation of Milnor’s triple linking numbers”, *Algebraic & Geometric Topology* 3 (2003), 557–568, introdução e §1 para a definição via longitudes e expansão de Magnus; §2, Exemplo da Figura 2, para a leitura de palavras associadas aos anéis borromeanos. https://doi.org/10.2140/agt.2003.3.557
- J. Milnor, “Isotopy of links”, em *Algebraic Geometry and Topology: A Symposium in Honor of S. Lefschetz*, Princeton University Press (1957), 280–306.

Bibliografia preliminar e não exaustiva.

## 9. Próxima etapa

Etapa 180 — Verificação computacional e simbólica da expansão de Magnus e das relações de Wirtinger dos borromeanos, com truncamento por grau e testes de consistência para convenções de comutador, inversão de orientação e permutação dos índices.


## Errata — convenção das relações de Wirtinger (Etapa 186)

Na transcrição inicial desta etapa, as três relações da segunda linha foram escritas com a conjugação invertida. A leitura direta do Exemplo 3.6 de Meilhan (PDF, p. 4) confirma a forma correta:
\[
 m_2=n_1^{-1}n_2n_1,\quad m_3=n_2^{-1}n_3n_2,\quad m_1=n_3^{-1}n_1n_3.
\]
A longitude \(\lambda_3=m_2^{-1}n_2\) e sua palavra após substituir \(n_2\) permanecem corretas. Consulte a Etapa 186 para a eliminação completa dos geradores auxiliares e os relatores reduzidos.
