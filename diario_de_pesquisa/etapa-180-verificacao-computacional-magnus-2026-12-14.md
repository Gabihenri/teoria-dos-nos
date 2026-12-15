# Etapa 180 — Verificação computacional da expansão de Magnus — 14/12/2026

## 1. Objetivo

Implementar uma expansão de Magnus truncada em grau finito, com coeficientes inteiros exatos e variáveis não comutativas, para verificar a longitude dos anéis borromeanos obtida na Etapa 179.

A palavra adotada é
\[
\lambda_3=m_2^{-1}m_1m_2m_1^{-1}.
\]
O cálculo deve reproduzir o termo de grau dois
\[
X_1X_2-X_2X_1,
\]
sem comutar variáveis nem usar aproximações numéricas.

## 2. Representação computacional

Um monômio é representado por uma tupla de índices. Por exemplo:
- \(()\) representa a unidade \(1\);
- \((1,2)\) representa \(X_1X_2\);
- \((2,1)\) representa \(X_2X_1\);
- \((1,2,1)\) representa \(X_1X_2X_1\).

Uma série truncada é um dicionário que associa cada tupla a um coeficiente inteiro. A multiplicação concatena tuplas, preservando a ordem, e descarta monômios cujo grau excede o limite escolhido.

A expansão dos geradores e inversos é:
\[
E(m_i)=1+X_i,\qquad
E(m_i^{-1})=\sum_{r=0}^{N}(-1)^rX_i^r+O(N+1).
\]

## 3. Resultado exato

Para \(N=4\), o programa obtém:
\[
\begin{aligned}
E(\lambda_3)={}&1
+X_1X_2-X_2X_1\\
&-X_1X_2X_1+X_2X_1X_1
-X_2X_1X_2+X_2X_2X_1\\
&+X_1X_2X_1X_1-X_2X_1X_1X_1
+X_2X_1X_2X_1\\
&-X_2X_2X_1X_1+X_2X_2X_1X_2
-X_2X_2X_2X_1
+O(5).
\end{aligned}
\]
O termo de grau um é zero. O coeficiente de \(X_1X_2\) é \(+1\), e o de \(X_2X_1\) é \(-1\).

Assim, para as orientações e basamentos fixados:
\[
\bar\mu(123)=1.
\]

## 4. Testes de consistência

O script em scripts/magnus_borromeanos.py executa verificações exatas:

1. Confere os coeficientes de \(X_1X_2\) e \(X_2X_1\).
2. Confere que não há termo de grau um e que o termo constante é \(1\).
3. Confere \(E(m_i)E(m_i^{-1})=1\) até o grau de truncamento.
4. No termo líder de grau dois, simula a reversão de orientação de uma componente por \(X_i\mapsto-X_i\): o sinal muda.
5. Simula a reversão simultânea das duas componentes: o termo de grau dois permanece.
6. Troca os rótulos \(1\leftrightarrow2\): o termo antissimétrico troca de sinal.

Esses testes verificam a aritmética formal e o comportamento esperado do termo líder. Não constituem, por si só, uma prova de que uma apresentação de Wirtinger representa qualquer diagrama arbitrário dos borromeanos.

## 5. Limites e precisão matemática

- A expansão é truncada: \(O(5)\) significa que os graus maiores ou iguais a cinco foram descartados.
- Os coeficientes são inteiros exatos; não há erro de ponto flutuante.
- A não comutatividade é preservada pela concatenação de tuplas.
- O cálculo depende da palavra da longitude estabelecida na Etapa 179 e das convenções ali registradas.
- O script não verifica automaticamente a topologia do diagrama nem deriva as relações de Wirtinger a partir de uma imagem.
- O resultado confirma computacionalmente o coeficiente de Magnus; a validade topológica da palavra da longitude depende da derivação diagramática e do teorema de Milnor já citados.

## 6. Classificação

- **Verificação algébrica:** executável e reproduzível com Python padrão.
- **Coeficiente:** \(+1\) para \(X_1X_2\), \(-1\) para \(X_2X_1\).
- **Orientação:** reversão de uma componente troca o sinal do termo líder; reversão das duas preserva.
- **Permutação:** trocar os índices \(1\) e \(2\) troca o sinal do termo antissimétrico.
- **Limite:** não é uma verificação independente do diagrama nem uma classificação de enlaces.
- **Originalidade/prioridade:** nenhuma reivindicação.
- **Bibliografia:** preliminar e não exaustiva.

## 7. Referências

- J.-B. Meilhan, “Linking number and Milnor invariants”, arXiv:1812.03319, Exemplo 3.6, para a longitude diagramática dos borromeanos. https://arxiv.org/abs/1812.03319
- B. Mellor e P. Melvin, “A geometric interpretation of Milnor’s triple linking numbers”, *Algebraic & Geometric Topology* 3 (2003), 557–568. https://doi.org/10.2140/agt.2003.3.557
- J. Milnor, “Isotopy of links”, em *Algebraic Geometry and Topology: A Symposium in Honor of S. Lefschetz*, Princeton University Press (1957), 280–306.

Bibliografia preliminar e não exaustiva.

## 8. Próxima etapa

Etapa 181 — Auditoria da apresentação de Wirtinger e das escolhas de orientação/basamento: distinguir o que foi efetivamente verificado por álgebra formal do que depende do diagrama publicado, e procurar uma segunda derivação independente da longitude.
