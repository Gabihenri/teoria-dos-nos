# Etapa 583-CZ.3-AH.7.303 — emparelhamento capacitado entre fibras duplas e fibras grandes

**Data:** 17/12/2026  
**Branch:** main

## 1. Motivação

A AH.7.302 mostrou que a contribuição da fibra da união total não basta, isoladamente, para compensar todas as fibras duplas. A testemunha (1,3,5,9,19) tem D=7, P=12, mas a fibra total contribui somente 3 unidades. As outras fibras grandes precisam participar da compensação.

A hipótese investigada nesta etapa é que cada fibra dupla pode ser associada a uma unidade de capacidade de alguma fibra grande que contenha sua união.

## 2. Formulação como problema de emparelhamento

Para cada união Y, escreva n_Y=|Φ^{-1}(Y)|. Defina:
\[
D=\{Y:n_Y=2\},\qquad
p_Z=(n_Z-1)(n_Z-3)\quad\text{se }n_Z\geq4.
\]

Construa um grafo bipartido capacitado:
- lado esquerdo: as uniões Y com fibra dupla;
- lado direito: para cada união Z com n_Z≥4, crie p_Z vagas distintas;
- ligue Y a cada vaga de Z exatamente quando Y⊆Z.

Um emparelhamento que cobre todo o lado esquerdo atribui a cada fibra dupla Y uma vaga de uma fibra grande Z que contém Y. Como as vagas são distintas, nenhuma unidade de capacidade é usada duas vezes. Consequentemente:
\[
\boxed{D\leq\sum_{Z:n_Z\geq4}(n_Z-1)(n_Z-3)=P.}
\]

Pelo teorema de Hall, tal emparelhamento existe se, e somente se, para todo subconjunto A⊆D:
\[
\boxed{|A|\leq
\sum_{\substack{Z:n_Z\geq4\\\exists Y\in A:\,Y\subseteq Z}}
(n_Z-1)(n_Z-3).}
\]
Essa condição é uma formulação equivalente do problema de emparelhamento, não uma prova de que ela vale para toda família admissível.

## 3. Censo exato 5×5

Foram examinados todos os 324.632 multiconjuntos de cinco geradores não vazios sobre universo de cinco elementos. Entre eles, 246.239 são conectados, cobridores e possuem C4.

Resultados:
- 167.065 famílias possuem pelo menos uma fibra dupla;
- em todas as 167.065, o algoritmo de caminhos aumentantes encontrou emparelhamento completo;
- nenhuma falha de Hall foi encontrada;
- o máximo de fibras duplas em uma família foi 8;
- o menor valor global observado de P−D entre as famílias com D>0 foi 5.

Distribuição do número D de fibras duplas:

| D | Famílias |
|---:|---:|
| 1 | 77.120 |
| 2 | 47.865 |
| 3 | 25.850 |
| 4 | 9.965 |
| 5 | 4.410 |
| 6 | 1.540 |
| 7 | 300 |
| 8 | 15 |

Número de fibras grandes distintas efetivamente usadas pelo emparelhamento:

| Fibras grandes usadas | Famílias |
|---:|---:|
| 1 | 123.515 |
| 2 | 40.740 |
| 3 | 2.570 |
| 4 | 240 |

A prova de correção do algoritmo é combinatória padrão: o procedimento de caminhos aumentantes encontra emparelhamento máximo em grafo bipartido finito. Como o algoritmo terminou cobrindo todas as fibras duplas em cada instância, cada censo individual fornece um certificado de emparelhamento completo. O resultado agregado continua sendo um censo finito, não uma demonstração universal.

## 4. Certificado explícito para a testemunha AH.7.302

Para a família de máscaras:
\[
(B_1,\ldots,B_5)=(1,3,5,9,19),
\]
as fibras duplas correspondem às uniões:
\[
D=\{3,5,7,9,11,13,15\}.
\]

As fibras grandes são as uniões 19, 23, 27 e 31, cada uma com multiplicidade quatro e capacidade:
\[
(4-1)(4-3)=3.
\]

Um emparelhamento completo é:

| União da fibra grande Z | Fibras duplas Y atribuídas | Capacidade usada |
|---:|---|---:|
| 19 | 3 | 1 de 3 |
| 23 | 5, 7 | 2 de 3 |
| 27 | 9, 11 | 2 de 3 |
| 31 | 13, 15 | 2 de 3 |

Cada atribuição respeita Y⊆Z. Nenhuma vaga é reutilizada. A fibra total Z=31 absorve apenas duas das sete fibras duplas; as outras cinco são absorvidas por três fibras grandes não totais.

Assim:
\[
D=7,\qquad P=4\cdot3=12,\qquad P-D=5.
\]

Isso torna explícita a distribuição da compensação que a AH.7.302 havia identificado apenas pelo perfil de multiplicidades.

## 5. Estado lógico

**Demonstrado:** se existir o emparelhamento capacitado descrito, então P≥D. A equivalência com a condição de Hall também é demonstrada.

**Verificado exatamente em 5×5:** o emparelhamento existe em todas as 167.065 famílias conectadas, cobridoras, com C4 e com ao menos uma fibra dupla.

**Ainda conjectural:** a condição de Hall para toda família admissível, em qualquer dimensão. Não alegamos prova de P≥D em dimensão arbitrária.

## 6. Artefatos

- scripts/verify_stage583cz3ah7_303_fibre_matching.py
- scripts/tests/test_stage583cz3ah7_303_fibre_matching.py
- .github/workflows/verify-stage583cz3ah7-303.yml

O verificador constrói todas as fibras, cria as vagas de capacidade p_Z, conecta cada fibra dupla às fibras grandes que a contêm e executa caminhos aumentantes. O teste também valida o certificado explícito da testemunha AH.7.302.

## 7. Próxima etapa AH.7.304

A próxima pergunta é estrutural: por que a condição de Hall parece sempre satisfeita no censo?

Prioridades:
1. procurar um limite inferior para a vizinhança capacitada de qualquer subconjunto A de fibras duplas;
2. explorar a inclusão entre uniões e as representações S e S∪{i} das fibras duplas;
3. testar famílias pequenas adicionais e, se computacionalmente viável, dimensões maiores;
4. tentar uma prova direta da condição de Hall sem enumerar todas as famílias.

Até existir demonstração geral, a conjectura P≥D e a conjectura principal permanecem abertas.

## 8. CI, correção e homologação

A primeira execução falhou apenas na comparação da ordem das listas de uniões atribuídas a cada fibra grande: o emparelhamento estava completo, mas o certificado serializado preservava a ordem de augmentação. Canonicalizamos as listas em ordem crescente, sem alterar o algoritmo nem os resultados matemáticos.

A execução final [50020464146](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50020464146) foi concluída com sucesso. Tanto o censo exato 5×5 quanto os três testes unitários passaram.
