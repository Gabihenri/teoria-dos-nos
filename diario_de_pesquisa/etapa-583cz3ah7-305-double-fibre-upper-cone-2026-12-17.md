# Etapa 583-CZ.3-AH.7.305 — cone superior de uma fibra dupla

**Data:** 17/12/2026  
**Branch:** main

## 1. Lema estrutural

Seja Y uma união com fibra exatamente dupla:
\[
\Phi^{-1}(Y)=\{S,S\cup\{i\}\}.
\]
Como as duas representações têm a mesma união:
\[
B_i\subseteq Y=\bigcup_{j\in S}B_j.
\]

Seja Z⊇Y uma união pertencente à imagem de Φ, e escolha uma representação T de Z. Defina:
\[
Q=S\cup(T\setminus\{i\}).
\]
Então:
\[
\Phi(Q)=Z,\qquad \Phi(Q\cup\{i\})=Z.
\]

De fato, se i∉T, retirar i não altera T. Se i∈T, retirar i não altera a união de S∪T, pois B_i⊆Y e S já cobre Y. Em ambos os casos, adicionar i a Q também não altera a união, pois B_i⊆Y⊆Z. Além disso, i∉Q, de modo que Q e Q∪{i} são distintos.

Concluímos:
\[
\boxed{Y\subseteq Z\in\operatorname{Im}\Phi
\Longrightarrow |\Phi^{-1}(Z)|\geq2.}
\]

## 2. Rigidez quando a fibra superior também é dupla

Se |Φ⁻¹(Z)|=2, as duas representações construídas acima são necessariamente todas as representações de Z. Portanto:
\[
\boxed{\Phi^{-1}(Z)=\{Q,Q\cup\{i\}\}.}
\]
Assim, se Y⊊Z e ambas são fibras duplas, o índice redundante é o mesmo.

**Importante:** não se conclui que toda fibra superior tenha multiplicidade par, nem que seja grande. A multiplicidade pode ser 2, 3 ou maior. A construção fornece um par, não uma partição de toda a fibra em pares.

## 3. Consequência para a estrutura de inclusão

As uniões com fibra dupla formam um poset por inclusão, estratificado pelo índice de alternância i. Ao longo de qualquer cadeia de fibras duplas, esse índice permanece constante.

Isto separa dois fenômenos:
- cadeias de fibras duplas, nas quais a mesma coordenada i permanece redundante;
- transições para fibras de multiplicidade pelo menos 3, nas quais podem surgir representações adicionais e a rigidez deixa de determinar toda a fibra.

A segunda classe é precisamente onde a capacidade Hall pode começar a aparecer: somente multiplicidades ≥4 contribuem para P; multiplicidade 3 ainda tem contribuição zero.

## 4. Censo exato 5×5

O verificador examinou os 324.632 multiconjuntos de cinco geradores não vazios sobre universo de cinco elementos. Entre eles, 246.239 são conectados, cobridores e possuem C4; 167.065 dessas famílias possuem fibras duplas.

Em todas as 167.065 famílias, foram verificadas todas as incidências Y⊆Z entre uma fibra dupla Y e uma união representada Z.

| Medida | Resultado |
|---|---:|
| Incidências Y⊆Z verificadas | 951.920 |
| Pares ordenados estritos de fibras duplas Y⊊Z | 104.280 |
| Violações da persistência do índice i | 0 |
| Maior cadeia de fibras duplas | 3 |
| Máximo de fibras duplas por família | 8 |

Distribuição do número de índices i distintos presentes nas fibras duplas de cada família:

| Índices distintos | Famílias |
|---:|---:|
| 1 | 134.935 |
| 2 | 31.770 |
| 3 | 360 |

No mesmo censo, a multiplicidade da fibra da união total U foi pelo menos 4 em todas as famílias com D>0 (mínimo observado: 4). Este último fato é apenas empírico nesta etapa; não foi usado na demonstração do lema do cone superior.

## 5. Testemunha de uma cadeia de fibras duplas

Considere os geradores em máscaras:
\[
(B_1,\ldots,B_5)=(1,2,3,13,21).
\]
As uniões Y=13 e Z=29 satisfazem Y⊊Z e ambas têm exatamente duas representações:
\[
\Phi^{-1}(13)=\{8,9\},\qquad
\Phi^{-1}(29)=\{24,25\}.
\]
As duas fibras diferem pelo mesmo índice 0 (indexação iniciada em zero no código). O exemplo mostra concretamente a persistência do índice ao subir no poset de uniões.

## 6. O que o lema ainda não resolve

O lema garante que nenhuma união acima de uma fibra dupla é singleton e que as fibras duplas comparáveis conservam o índice de alternância. Entretanto, não fornece sozinho uma injeção de fibras duplas em vagas de capacidade:
- fibras superiores de multiplicidade 2 não têm capacidade P;
- fibras de multiplicidade 3 também não contribuem para P;
- várias fibras duplas podem compartilhar uma mesma união superior.

A etapa seguinte deve estudar como as cadeias de multiplicidade 2 terminam e como as ramificações para multiplicidades 3 e ≥4 alimentam a vizinhança capacitada. A condição de Hall e P≥D continuam conjecturais em dimensão arbitrária.

## 7. Artefatos e CI

- scripts/verify_stage583cz3ah7_305_double_fibre_upper_cone.py
- scripts/tests/test_stage583cz3ah7_305_double_fibre_upper_cone.py
- .github/workflows/verify-stage583cz3ah7-305.yml

O verificador constrói as fibras, extrai o índice único de alternância de cada fibra dupla, audita todos os cones superiores representados e calcula as cadeias de fibras duplas. Os testes incluem uma cadeia explícita e a construção das duas representações superiores.

## 8. Próxima etapa AH.7.306

Investigar a transição entre fibras duplas e fibras de multiplicidade 3 ou ≥4:
1. caracterizar as representações extras que surgem quando uma fibra superior deixa de ser dupla;
2. determinar se essas representações extras podem ser organizadas em blocos associados às fibras duplas abaixo;
3. buscar uma desigualdade local entre a quantidade de fibras duplas em uma região do poset e a capacidade das fibras grandes na fronteira;
4. tentar derivar uma condição de Hall por decomposição em cadeias de índice fixo.

A conjectura P≥D e a conjectura principal permanecem abertas.
