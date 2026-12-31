# Etapa 583-CZ.3-AH.7.523-C15 — núcleos exatos do pareamento cup restrito

**Data:** 31/12/2026  
**Verificador:** `verificadores/ah7523_c15_cup_pairing_kernels.py`  
**Workflow:** [AH.7.523-C15](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53055769316)

## 1. Objetivo

Refinar a auditoria AH.522 calculando, por eliminação exata em \(\mathbb F_2\), os núcleos à esquerda e à direita das matrizes de avaliação dos produtos de classes de grau um nos ciclos bar selecionados. O propósito é localizar quais linhas são invisíveis ao conjunto de produtos e quantas combinações de produtos se anulam em todos os ciclos listados.

## 2. Construção

As linhas são ordenadas pelos seis ciclos de comutadores, na ordem
\[
(0,1),(0,2),(0,3),(1,2),(1,3),(2,3),
\]
seguidos dos ciclos Tor de AH.516. As colunas são os 16 produtos ordenados dos quatro caracteres de M1, ou os nove produtos ordenados dos três caracteres de M2/M3, em ordem lexicográfica.

Para cada matriz \(A\), calculam-se \(\ker(A^T)\) e \(\ker(A)\) por redução de Gauss em \(\mathbb F_2\). Os ciclos Tor são novamente submetidos à verificação de fronteira antes das avaliações.

## 3. Resultados

| Modelo | Tamanho | Posto | Núcleo à esquerda | Núcleo à direita |
|---|---:|---:|---:|---:|
| M1 | 8 × 16 | 5 | 3 | 11 |
| M2 | 7 × 9 | 2 | 5 | 7 |
| M3 | 7 × 9 | 2 | 5 | 7 |

Os núcleos à esquerda têm bases particularmente simples:
- M1: vetores unitários correspondentes às linhas dos ciclos \((0,2),(1,2),(2,3)\);
- M2 e M3: vetores unitários correspondentes às linhas dos ciclos \((0,1),(0,2),(1,2),(1,3),(2,3)\).

Isto significa que, para os caracteres e produtos testados, essas linhas têm avaliação identicamente nula. As demais linhas fornecem, respectivamente, cinco, duas e duas direções independentes de avaliação.

Os núcleos à direita têm dimensões 11, 7 e 7: são as combinações lineares dos produtos ordenados que se anulam em todos os ciclos selecionados.

## 4. Interpretação e limites

**Verificado computacionalmente:** as dimensões e bases dos dois núcleos, os postos e as avaliações exatas em \(\mathbb F_2\).

**Demonstrado como álgebra linear finita:** as afirmações sobre os núcleos das matrizes restritas, uma vez fixadas as matrizes de AH.522.

**Não demonstrado:** que os vetores do núcleo à esquerda sejam relações em \(H_2(M_i;\mathbb F_2)\); que o núcleo à direita seja o núcleo do produto cup global; ou que suas dimensões representem dimensões de grupos globais de cohomologia. Essas identificações exigiriam prova de que os ciclos selecionados geram o homologia relevante e de que a avaliação considerada é não degenerada no espaço apropriado.

Portanto, AH.523 não constrói ainda cociclos globais adicionais de grau dois. Ela fornece um diagnóstico mais preciso da limitação do pareamento já calculado.

## 5. Classificação

**Verificado computacionalmente:** bases dos núcleos à esquerda e à direita das três matrizes restritas.

**Em aberto:** construção de cociclos globais adicionais, geração de \(H_2\), identificação do núcleo global do produto cup e determinação do anel cohomológico completo.

**Não alterado:** a classe e a torção de Whitehead em C15 continuam não determinadas.

## 6. Fontes e dependências

AH.500 (dimensões UCT), AH.514 (caracteres), AH.516 (ciclos Tor), AH.517 (pareamento conjunto), AH.522 (postos das matrizes restritas).

## 7. Próximo passo

A próxima etapa deve deixar de inferir informação global a partir apenas das avaliações restritas. O alvo é construir e testar cociclos globais de grau dois no complexo bar normalizado, certificando diretamente a condição \(\delta c=0\) e distinguindo cociclos de cobordos.
