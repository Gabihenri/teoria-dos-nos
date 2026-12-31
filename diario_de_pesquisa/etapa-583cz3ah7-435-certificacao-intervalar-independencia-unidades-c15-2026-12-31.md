# Etapa 583-CZ.3-AH.7.435 — certificação intervalar da independência das três unidades candidatas

**Data:** 31/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## 1. Questão

A AH.7.434 obteve a relação exata \(\eta_4u_5^4=\eta_2\eta_7\), reduzindo os quatro geradores a \(\eta_2,\eta_4,u_5\). A independência tinha apenas suporte numérico. Nesta etapa certificamos o determinante logarítmico por intervalos racionais para os quatro embeddings reais.

## 2. Isolamento algébrico das raízes

O polinômio mínimo é
\[
q(X)=X^4-X^3-4X^2+4X+1.
\]
O isolamento racional exato fornece quatro intervalos disjuntos, cada um contendo exatamente uma raiz real simples. O total de raízes reais é quatro. Os intervalos são calculados pelo algoritmo de isolamento real de raízes de SymPy, com largura menor que \(10^{-70}\); as extremidades são racionais.

## 3. Matriz de logaritmos e intervalo do determinante

Para os três primeiros embeddings ordenados, consideramos
\[
L_{ij}=\log|\sigma_i(\varepsilon_j)|,
\qquad
(\varepsilon_1,\varepsilon_2,\varepsilon_3)
=(\eta_2,\eta_4,u_5).
\]
A avaliação intervalar dirigida, aplicada diretamente aos intervalos racionais isoladores e às expressões polinomiais exatas, produz
\[
\boxed{
-4.661820777296684383760868991298812929088093320631320372410487097745196271
<\det L<
-4.661820777296684383760868991298812929088093320631320372410487097745178014.
}
\]
O intervalo está estritamente contido em \(( -\infty,0)\). Portanto \(\det L\ne0\), sem depender de arredondamento decimal.

## 4. Consequência demonstrada

A não nulidade do determinante implica independência multiplicativa de \(\eta_2,\eta_4,u_5\): uma relação multiplicativa integral não trivial produziria a mesma relação linear entre as colunas logarítmicas. Como o grupo de unidades de \(K^+\) tem posto 3, essas três unidades geram um subgrupo de posto completo e índice finito.

**Limite importante:** independência e posto completo não demonstram índice 1. Logo, a família ainda não está homologada como base integral do grupo completo de unidades. A fórmula de Sinnott e a identificação explícita de todos os geradores circulares precisam ser reconciliadas com a família escolhida; nenhuma coordenada inteira da torção é anunciada.

## 5. Verificador

O arquivo `verificadores/ah7435_c15_logdet_interval.py`:
- verifica exatamente \(\eta_4u_5^4=\eta_2\eta_7\) módulo \(q\);
- verifica que as quatro normas algébricas são 1;
- isola as quatro raízes reais em intervalos racionais;
- calcula uma inclusão intervalar do determinante;
- exige por asserção que o intervalo seja estritamente negativo.

**Execução local:** as asserções algébricas e intervalares passaram nesta sessão. Não houve CI remota.

## 6. Estado epistemológico

- **Demonstrado exatamente:** identidade multiplicativa e normas 1.
- **Demonstrado por certificação intervalar:** independência multiplicativa das três unidades e posto 3 do subgrupo que geram.
- **Em aberto:** índice desse subgrupo no grupo completo de unidades; construção de base integral; coordenadas da torção residual.
- **Não alegado:** que independência implique geração integral ou que a família seja já uma base.

## 7. Encadeamento editorial

Complementa o capítulo 30, seção 30.12. A redação deve atualizar “independência numérica” para “independência multiplicativa certificada por intervalos”, mas manter “base integral candidata” até a determinação do índice. Não há alegação de originalidade ou prioridade.
