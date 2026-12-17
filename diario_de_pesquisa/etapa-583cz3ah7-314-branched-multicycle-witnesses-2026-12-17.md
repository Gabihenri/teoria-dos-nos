# Etapa 583-CZ.3-AH.7.314 — grafos essenciais ramificados e multicíclícos em 7×7

**Data:** 17/12/2026  
**Branch:** main  
**Base confirmada:** HEAD 54cc8f9942909405662cd9682af9a52bfc0ec8f3 (AH.313); última CI anterior 50026349431 concluída com sucesso.

## 1. Objetivo e método de descoberta

A AH.313 não encontrou grafos essenciais ramificados ou com mais de um ciclo em amostra 6×6. Nesta etapa, ampliamos para sete geradores em universo de sete elementos e fizemos busca pseudoaleatória direcionada, com semente 7314, entre famílias ordenadas de geradores não vazios. A busca encontrou duas testemunhas que foram então reconstruídas e verificadas por enumeração exata de todos os 128 subconjuntos de índices.

As duas famílias são conectadas, cobridoras e possuem pelo menos um par de geradores com interseção de tamanho ≥2. Em ambas há fibra inferior exatamente dupla, representantes diferindo em um único índice, e uma única cobertura externa para a união superior selecionada.

A busca aleatória foi instrumento de descoberta; os certificados abaixo são verificações exatas das testemunhas, não uma enumeração exaustiva de todas as famílias 7×7.

## 2. Testemunha A — grafo essencial ramificado com ciclo-rank 1

Máscaras dos geradores:
\[
(B_1,\ldots,B_7)=(46,33,65,81,68,66,117).
\]
Em conjuntos:
\[
\begin{aligned}
B_1&=\{2,3,4,6\},&B_2&=\{1,6\},\\
B_3&=\{1,7\},&B_4&=\{1,5,7\},\\
B_5&=\{3,7\},&B_6&=\{2,7\},\\
B_7&=\{1,3,5,6,7\}.
\end{aligned}
\]

A fibra inferior:
\[
Y=103,\qquad \Phi^{-1}(Y)=\{50,54\}.
\]
Os representantes diferem pelo índice 3 (indexação humana, começando em 1), e \(I=54\). A única fatia externa que cobre \(Z\setminus Y\), para \(Z=111\), é \(J=1\).

As coberturas internas são:
\[
\mathcal K_J=\{4,6,18,20,22,34,36,38,50,52,54\}.
\]
As essenciais:
\[
\mathcal E_J=\{4,6,20,36,52\}.
\]
Arestas:
\[
(4,6),(4,20),(4,36),(20,52),(36,52).
\]
Graus:
\[
(3,1,2,2,2).
\]
O grafo é conexo, tem cinco vértices, cinco arestas, um ciclo independente e um vértice de grau 3. Topologicamente é um quadrado com uma folha ligada a um dos vértices.

A fibra superior tem:
\[
n_Z=11.
\]
Portanto, já existe ciclo essencial com multiplicidade superior diferente de 12.

Perfil global de fibras:
\[
\{1:12,\ 2:9,\ 3:1,\ 11:1,\ 18:2,\ 48:1\}.
\]
Energia/deficiência:
\[
D=9,\quad P=2705,\quad P-D=2696.
\]

## 3. Testemunha B — dois ciclos essenciais que compartilham uma aresta

Máscaras:
\[
(B_1,\ldots,B_7)=(17,4,48,108,79,65,82).
\]
Em conjuntos:
\[
\begin{aligned}
B_1&=\{1,5\},&B_2&=\{3\},\\
B_3&=\{5,6\},&B_4&=\{3,4,6,7\},\\
B_5&=\{1,2,3,4,7\},&B_6&=\{1,7\},\\
B_7&=\{2,5,7\}.
\end{aligned}
\]

A fibra inferior:
\[
Y=117,\qquad \Phi^{-1}(Y)=\{38,39\}.
\]
Os representantes diferem pelo índice 1; \(I=39\). Para \(Z=125\), a única fatia externa é \(J=8\).

Coberturas internas:
\[
\mathcal K_J=\{1,3,5,7,33,35,36,37,38,39\}.
\]
Coberturas essenciais:
\[
\mathcal E_J=\{1,3,5,7,33,35\}.
\]
Arestas:
\[
\begin{aligned}
&(1,3),(1,5),(1,33),\\
&(3,7),(3,35),(5,7),(33,35).
\end{aligned}
\]
Graus:
\[
(3,3,2,2,2,2).
\]
O grafo é conexo, tem seis vértices e sete arestas:
\[
\beta_1=7-6+1=\boxed{2}.
\]
Ele contém dois quadrados:
\[
1-3-7-5-1,\qquad 1-3-35-33-1,
\]
que compartilham a aresta \((1,3)\). Portanto, a topologia essencial pode ter dois ciclos independentes e vértices de grau 3.

A fibra superior tem:
\[
n_Z=10.
\]
Perfil global:
\[
\{1:16,\ 2:5,\ 3:4,\ 4:3,\ 10:1,\ 12:1,\ 56:1\}.
\]
E:
\[
D=5,\quad P=3086,\quad P-D=3081.
\]

## 4. Conclusões científicas

As duas testemunhas refutam várias regularidades observadas nas amostras 6×6:

1. **Grau máximo 2 não é universal:** há vértices essenciais de grau 3.
2. **Ciclo-rank máximo 1 não é universal:** a testemunha B tem ciclo-rank 2.
3. **Quatro vértices essenciais não é limite universal:** a testemunha B tem seis.
4. **Ciclo essencial não força \(n_Z=12\):** as fibras superiores têm tamanhos 11 e 10.

Logo, a classe de grafos essenciais é mais rica do que caminhos e C4. A amostragem 6×6 era insuficiente para revelar ramificação e múltiplos ciclos.

**Ainda não provado:** qualquer limite geral para número de vértices, grau, ciclo-rank ou multiplicidade superior em função de \(m\); tampouco há prova de Hall/P≥D ou da conjectura principal.

## 5. Verificação reproduzível

- Verificador exato: scripts/verify_stage583cz3ah7_314_branched_multicycle_witnesses.py
- Testes: scripts/tests/test_stage583cz3ah7_314_branched_multicycle_witnesses.py
- Workflow: .github/workflows/verify-stage583cz3ah7-314.yml

O verificador recalcula as 128 uniões de cada família, todas as fibras, a conectividade, os pares C4, as fibras duplas inferiores, as fatias externas, as coberturas internas, os grafos essenciais, os histogramas de multiplicidade e \(D,P\).

## 6. Próxima etapa AH.7.315

Buscar sistematicamente:
1. grau essencial ≥4;
2. ciclo-rank ≥3;
3. grafos essenciais desconexos ou com três ou mais blocos cíclicos;
4. limites inferiores para \(n_Z\) em função de \(|\mathcal E_J|\), grau e ciclo-rank;
5. redução por simetrias e busca de famílias menores para cada tipo de grafo.

A conjectura de Hall/P≥D e a conjectura principal permanecem abertas.
