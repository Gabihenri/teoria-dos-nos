# Etapa 583-CZ.3-AH.7.422 — limite explícito para a fronteira K₁(C₀) → K₀(R) em C15

**Data:** 31/12/2026  
**Repositório:** \`Gabihenri/teoria-dos-nos\`  
**Branch:** \`main\`

## 1. Escopo

Continuamos a sequência de Mayer–Vietoris do quadrado externo \(R=A\times_{C_0}B\), sem repetir as fatorações nem os grupos K₁ e K₀ já calculados. O alvo é obter um limite rigoroso para a imagem da fronteira
\[
\partial:K_1(C_0)\longrightarrow K_0(R).
\]
Não presumimos conhecer todo o grupo de unidades de A ou B.

## 2. Grupo de partida

Da etapa AH.7.408,
\[
C_0=\mathbb F_3\times\mathbb F_{81},
\qquad
K_1(C_0)\cong\mathbb F_3^\times\times\mathbb F_{81}^\times.
\]
Logo
\[
|K_1(C_0)|=2\cdot80=160.
\]
A identificação \(K_1(F)=F^\times\) para corpos é feita pelo determinante.

## 3. Subgrupo que certamente se levanta

No bloco
\[
A=\mathbb Z[t]/(t^5-1),
\]
os elementos \(-1\) e \(t\) são unidades, pois \((-1)^{-1}=-1\) e \(t^{-1}=t^4\).

Sob a redução \(A\to C_0\cong\mathbb F_3\times\mathbb F_{81}\), suas imagens são
\[
-1\longmapsto(-1,-1),\qquad
t\longmapsto(1,\bar t),
\]
onde \(\bar t\) tem ordem exatamente 5 no fator \(\mathbb F_{81}^{\times}\). A primeira imagem tem ordem 2; a segunda tem ordem 5. Como suas ordens são coprimas, geram um subgrupo
\[
H=\langle(-1,-1),(1,\bar t)\rangle
\cong C_2\times C_5,
\qquad |H|=10.
\]

A aplicação de redução \(K_1(A)\to K_1(C_0)\) contém H na sua imagem. Portanto, a aplicação de diferença
\[
\Delta:K_1(A)\oplus K_1(B)\to K_1(C_0)
\]
também tem imagem contendo H: basta tomar os elementos de \(K_1(A)\) acima e a identidade em \(K_1(B)\). O sinal escolhido para a diferença não altera o subgrupo gerado.

## 4. Consequência exata para a fronteira

Pela exatidão do quadrado de Milnor,
\[
\operatorname{im}\partial=\ker\!\left(
K_1(C_0)\to K_0(R)\right)
\cong K_1(C_0)/\operatorname{im}\Delta.
\]
Como \(|K_1(C_0)|=160\) e \(|\operatorname{im}\Delta|\) é múltiplo de 10, segue que
\[
\boxed{|\operatorname{im}\partial|\ \text{divide}\ 16.}
\]
Em particular, a imagem da fronteira tem ordem no máximo 16. Isto é um limite superior, não uma determinação do grupo nem uma prova de que a fronteira seja nula.

A conclusão usa apenas as unidades explícitas \(\pm1,t\) do bloco A. Unidades adicionais de A ou B podem aumentar a imagem de \(\Delta\) e diminuir a imagem da fronteira; não foram classificadas nesta etapa.

## 5. O que ainda falta

Para determinar \(\operatorname{im}\partial\) exatamente, é necessário calcular a imagem completa de
\[
K_1(A)\oplus K_1(B)\longrightarrow
\mathbb F_3^\times\times\mathbb F_{81}^\times.
\]
Isso exige controlar unidades e possíveis contribuições de \(SK_1\) dos blocos integrais, além das reduções correspondentes. O cálculo não pode ser substituído pela lista \(\{\pm t^j\}\) sem provar que ela gera toda a imagem relevante.

Mesmo que a fronteira externa seja determinada, ainda será necessário compatibilizar as duas colagens internas e passar de \(K_1(R)\) ao quociente \(\operatorname{Wh}(C_{15})\), controlando as unidades triviais \(\{\pm t^j\}\).

## 6. Classificação

**Demonstrado:** existe um subgrupo de ordem 10 na imagem de \(\Delta\); consequentemente, \(|\operatorname{im}\partial|\) divide 16.

**Não demonstrado:** valor exato de \(|\operatorname{im}\partial|\), estrutura de \(K_0(R)\), grupo \(K_1(R)\) e classe de \(F_3^{(4)}\) em \(\operatorname{Wh}(C_{15})\).

Nenhum script foi alterado ou executado. Nenhuma CI remota foi executada.

## 7. Referência

- H. Bass, *Algebraic K-Theory*, Theorem 2.6, sequência de Mayer–Vietoris para quadrados de Milnor. A aplicação da exatidão nesta etapa usa somente o trecho \(K_1(A)\oplus K_1(B)\to K_1(C_0)\to K_0(R)\).
