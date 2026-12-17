# Etapa 583-CZ.3-AH.7.381 — apresentações celulares dos grupos fundamentais

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Questão

Depois de classificar superfícies obtidas por colagens (AH.7.379–380), a etapa constrói apresentações finitas de seus grupos fundamentais a partir dos complexos CW resultantes.

## Método

Para um complexo CW conexo de dimensão 2:

1. Escolhe-se uma árvore geradora (T) do 1-esqueleto.
2. Cada aresta fora de (T) fornece um gerador.
3. Cada 2-célula fornece uma relação: percorre-se sua palavra de incidência e substituem-se as arestas da árvore por identidade.
4. As palavras de fronteira também são expressas nos geradores, respeitando a orientação efetiva de cada aresta.

A apresentação resultante é a apresentação celular padrão de (pi_1): a árvore geradora contrai-se a um ponto e as 2-células impõem suas relações de colagem.

O verificador calcula também (b_1=dim_{mathbb Q}H_1(X;mathbb Q)), por meio dos postos exatos das matrizes celulares (d_1) e (d_2):

[
b_1=dim C_1-operatorname{rank}(d_1)-operatorname{rank}(d_2).
]

Esse cálculo é uma verificação da abelianização racional, não um substituto para a apresentação não abeliana de (pi_1).

## Resultados de referência

| Espaço | Grupo fundamental esperado | (b_1) |
|---|---|---:|
| Disco | trivial | 0 |
| Anel | (mathbb Z) | 1 |
| Esfera obtida por colagem disco–disco | trivial | 0 |
| Toro | (mathbb Z^2) | 2 |
| Anel tampado por disco | trivial | 0 |

Para o toro com uma 0-célula, duas 1-células e uma 2-célula, o verificador recupera:

[
pi_1(T^2)=
langle a,bmid aba^{-1}b^{-1}=1angle
congmathbb Z^2.
]

Os exemplos de colagem são processados a partir dos complexos quocientes AH.7.379, sem reconstruir manualmente a topologia final.

## Relação com Seifert–van Kampen

O teorema de Seifert–van Kampen descreve a colagem de espaços conexos por meio de um produto livre amalgamado, quando se dispõe de coberturas abertas adequadas e da conectividade necessária da interseção. Em colagens de superfícies ao longo de círculos, a relação algébrica correspondente identifica as imagens dos laços de fronteira, com os caminhos de base e os mapas de colagem devidamente transportados.

Esta etapa produz a apresentação celular exata do espaço quociente e as palavras das componentes de fronteira. **Ainda não implementa um construtor geral explícito do produto livre amalgamado**, com mudança de caminhos de base e transporte de cada mapa de fronteira entre apresentações independentes. Essa é a continuação algébrica natural.

## Arquivos

- `scripts/verify_stage583cz3ah7_381_fundamental_group_presentations.py`
- `scripts/tests/test_stage583cz3ah7_381_fundamental_group_presentations.py`
- `.github/workflows/verify-stage583cz3ah7-381.yml`

## Estado epistemológico

**Demonstrado pelo método celular:** a árvore geradora elimina os geradores correspondentes às arestas da árvore; as palavras de incidência das 2-células geram as relações da apresentação de (pi_1).

**Verificação computacional:** extração de apresentações e cálculo exato de (b_1) para disco, anel, esfera obtida por colagem, toro e anel tampado.

**Não demonstrado nesta etapa:** simplificação automática geral de apresentações por transformações de Tietze, decisão do problema da palavra, ou equivalência de grupos a partir de apresentações arbitrárias.

## Limites e próxima questão

A etapa considera superfícies compactas conexas, finitamente apresentadas por complexos CW poligonais. A escolha da árvore geradora não é canônica: apresentações distintas podem representar o mesmo grupo.

AH.7.382 deverá construir, sob hipóteses explícitas, o produto livre amalgamado das apresentações dos operandos, identificando as palavras dos laços de fronteira segundo o mapa de colagem. O resultado deverá ser comparado com a apresentação extraída diretamente do complexo quociente.


## Homologação computacional

- [CI 50052239762](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50052239762) — sucesso na primeira execução completa do verificador e dos testes.
- [CI 50052261488](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50052261488) — sucesso após correção da orientação das palavras de fronteira.
- [CI 50052294577](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50052294577) — sucesso com o diário e o índice mestre presentes.
- Cinco testes automatizados aprovados. O verificador também concluiu os cinco exemplos de referência.

**Homologação limitada:** a CI valida a extração da apresentação celular e os cálculos racionais de (H_1) nos fixtures incluídos. Não valida um algoritmo geral de simplificação de grupos nem a construção completa de produtos livres amalgamados.
