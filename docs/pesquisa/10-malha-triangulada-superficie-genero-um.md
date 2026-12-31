# Triangulação de uma superfície de gênero um: auditoria de malha

## 1. Construção

Construímos uma triangulação finita de uma superfície compacta, conexa e orientável com gênero um e uma componente de fronteira. Começamos com uma triangulação periódica do toro (4\times4): há 16 vértices, 32 faces triangulares e 48 arestas. Removemos o interior de uma face, mantendo suas três arestas.

O complexo resultante é uma triangulação de um toro perfurado. A remoção de uma face aberta não altera o conjunto de vértices nem as arestas, mas reduz o número de faces de 32 para 31.

## 2. Contagem celular

| Células | Quantidade |
|---|---:|
| Vértices (V) | 16 |
| Arestas (E) | 48 |
| Faces (F) | 31 |
| Arestas de fronteira | 3 |
| Componentes de fronteira (b) | 1 |

A característica de Euler é
[
\chi=V-E+F=16-48+31=-1.
]
Como a superfície é conexa e orientável,
[
\chi=2-2g-b.
]
Com (b=1), obtemos
[
-1=2-2g-1\quad\Longrightarrow\quad\boxed{g=1}.
]

## 3. Verificações computacionais

O programa [`simulacoes/malha_toro_perfurado.py`](../simulacoes/malha_toro_perfurado.py) verifica:
- incidência de cada aresta em uma ou duas faces;
- existência de exatamente três arestas de fronteira;
- uma única componente de fronteira, de grau dois em cada vértice;
- conectividade do 1-esqueleto;
- compatibilidade das orientações nas arestas internas;
- identidade de Euler e gênero.

A execução opcional `--plot` desenha a malha no toro padrão; `--obj arquivo.obj` exporta a triangulação para inspeção em software 3D.

## 4. Limite essencial: ainda não é a superfície espacial do trevo

Esta construção estabelece, de modo explícito e verificável, o **tipo topológico abstrato** de uma superfície de gênero um com uma borda. A curva de fronteira da malha é um pequeno ciclo triangular no toro parametrizado. Ela **não é o nó trevo**.

Portanto, a malha não deve ser apresentada como uma realização em \(\mathbb R^3\) da superfície de Seifert do trevo. Para chegar a essa realização, ainda é necessário construir as três bandas com as posições e os dados de cruzamento herdados do diagrama do trevo, e demonstrar que a fronteira espacial resultante é o trevo. A contagem (V-E+F=-1) não resolve essa identificação.

## 5. Relação com o modelo ribbon

O capítulo anterior descreveu dois discos ligados por três bandas e obteve (\chi=-1), (b=1) e (g=1). A triangulação atual é uma segunda representação do mesmo **tipo topológico** de superfície. Não há, neste estágio, uma equivalência PL explícita entre as duas estruturas nem uma aplicação que leve a fronteira triangular ao diagrama do trevo.

## 6. Reprodução

```bash
python simulacoes/malha_toro_perfurado.py
python simulacoes/malha_toro_perfurado.py --plot
python simulacoes/malha_toro_perfurado.py --obj toro-perfurado.obj
```

A geração de gráficos requer `matplotlib`; a auditoria combinatória padrão usa apenas a biblioteca padrão do Python.

## Referências

- Lickorish, W. B. R. *An Introduction to Knot Theory*. Springer, 1997.
- Stillwell, J. *Classical Topology and Combinatorial Group Theory*. Springer, 1993.
