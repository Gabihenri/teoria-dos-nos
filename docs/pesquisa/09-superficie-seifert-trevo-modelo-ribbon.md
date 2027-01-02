# Superfície de Seifert do trevo: modelo ribbon e auditoria combinatória

## 1. Objetivo e escopo

Este capítulo constrói e audita o **modelo combinatório orientável** associado à superfície de Seifert obtida pelo algoritmo de Seifert aplicado ao diagrama usual do trevo. O diagrama suavizado tem dois círculos de Seifert; os três cruzamentos originais correspondem a três bandas. O modelo é, portanto, um espessamento de um grafo com dois vértices e três arestas paralelas (grafo θ).

A auditoria abaixo verifica a característica de Euler, o número de componentes da fronteira e o gênero da superfície abstrata. Ela **não** fornece, por si só, coordenadas de um embedding em ℝ³, nem certifica por inspeção numérica que a curva de fronteira de uma malha seja isotópica ao trevo. A informação de cruzamento do diagrama original é necessária para identificar a fronteira como o nó trevo.

## 2. Dados combinatórios

Denotem-se os dois discos de Seifert por (D_0,D_1), e as três bandas por (B_0,B_1,B_2). O grafo de retração tem
[
V=2,\qquad E=3.
]
A superfície obtida ao espessar o grafo com discos nos vértices e bandas nas arestas tem
[
\chi=V-E=2-3=-1.
]

Para especificar a estrutura ribbon orientável, consideramos os seis semiarcos (darts)
[
H={0,1,2,3,4,5}.
]
A involução sem pontos fixos que emparelha os lados de cada banda é
[
alpha=(0 3)(1 4)(2 5),
]
e a permutação cíclica dos darts incidentes nos dois discos é
[
sigma=(0 1 2)(3 4 5).
]
Adotamos a convenção de fronteira (arphi=sigmacircalpha), isto é, primeiro atravessamos a banda e depois seguimos ao próximo intervalo na ordem cíclica do disco.

O cálculo dá um único ciclo:
[
arphi=(0 4 2 3 1 5).
]
Logo, a fronteira do espessamento tem uma componente, (b=1).

## 3. Cálculo do gênero

A superfície é conexa e orientável por construção ribbon. Para uma superfície compacta, conexa e orientável de gênero (g), com (b) componentes de fronteira,
[
\chi=2-2g-b.
]
Substituindo (\chi=-1) e (b=1):
[
-1=2-2g-1
quadLongrightarrowquad
oxed{g=1}.
]

Assim, o modelo combinatório tem uma componente de fronteira e gênero um. Isso coincide com os dados da superfície de Seifert produzida pelo algoritmo aplicado ao diagrama do trevo.

## 4. Tabela de auditoria

| Objeto | Valor | Interpretação |
|---|---:|---|
| Discos / vértices | 2 | Círculos de Seifert espessados |
| Bandas / arestas | 3 | Uma banda por cruzamento suavizado |
| Darts | 6 | Dois lados por banda |
| Ciclos de σ | 2 | Dois discos |
| Ciclos de α | 3 | Três bandas |
| Ciclos de φ | 1 | Uma componente de fronteira |
| χ | -1 | (V-E=2-3) |
| Gênero | 1 | Superfície orientável conexa |

## 5. O que foi e o que não foi estabelecido

**Estabelecido pelo modelo e pela auditoria:**
- a estrutura ribbon especificada é conexa e orientável;
- a permutação de fronteira tem um ciclo;
- a característica de Euler é (-1);
- o gênero da superfície abstrata é (1).

**Não estabelecido por este cálculo isolado:**
- uma parametrização suave ou triangulação embutida da superfície em ℝ³;
- a isotopia ambiente entre uma curva espacial construída numericamente e o trevo;
- a minimalidade do gênero entre todas as superfícies de Seifert do nó, que exige um argumento independente (por exemplo, um limite inferior por um invariante apropriado).

A identificação com o trevo usa o contexto do algoritmo de Seifert aplicado ao diagrama do trevo: a superfície é construída a partir do diagrama original, preservando a informação de cruzamento nas bandas. O ribbon graph sem essa decoração registra a topologia da superfície, mas não determina sozinho o tipo de nó de sua fronteira.

## 6. Verificador reproduzível

O arquivo [`simulacoes/superficie_seifert_trevo.py`](../simulacoes/superficie_seifert_trevo.py) implementa as permutações, enumera os ciclos e verifica as identidades
[
#mathrm{cyc}(sigma)=2,quad
#mathrm{cyc}(alpha)=3,quad
#mathrm{cyc}(arphi)=1,quad
chi=-1,quad g=1.
]
A execução padrão não depende de bibliotecas externas. Com `--plot`, gera um esquema planar do grafo ribbon; esse desenho é apenas uma representação combinatória, não uma superfície embutida nem um diagrama de nó com cruzamentos.

```bash
python simulacoes/superficie_seifert_trevo.py
python simulacoes/superficie_seifert_trevo.py --plot
```

## Referências

- Adams, C. C. *The Knot Book*. American Mathematical Society, 2004.
- Rolfsen, D. *Knots and Links*. Publish or Perish, 1976.
- Lickorish, W. B. R. *An Introduction to Knot Theory*. Springer, 1997.
