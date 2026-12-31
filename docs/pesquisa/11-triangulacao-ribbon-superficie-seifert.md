# Triangulação do espessamento ribbon: dois discos e três bandas

## 1. Da descrição ribbon a um complexo simplicial

O modelo ribbon do capítulo 09 pode ser convertido em uma triangulação finita sem introduzir uma superfície diferente. Representamos cada disco de Seifert por um hexágono com três lados de fixação alternados. Cada uma das três bandas é um retângulo; seus dois lados curtos são colados aos lados de fixação dos hexágonos.

A colagem é feita com reversão da orientação induzida nos lados colados. Assim, a orientação dos discos e das bandas é compatível. Os lados longos dos retângulos e os lados não usados dos hexágonos formam a fronteira.

## 2. Colagem dos polígonos

Para (k=0,1,2), o lado (2k\to 2k+1) do hexágono (D_0) é colado ao primeiro lado curto de (B_k), e o lado correspondente de (D_1) ao segundo lado curto. Em cada colagem, os extremos são identificados em ordem inversa, como exige a compatibilidade das orientações.

Cada hexágono e cada retângulo é então triangulado por um vértice central, ligando-o a todos os vértices do polígono. A identificação dos vértices nas seis colagens produz uma triangulação global.

## 3. Contagem exata

| Células | Quantidade |
|---|---:|
| Vértices (V) | 17 |
| Arestas (E) | 42 |
| Triângulos (F) | 24 |
| Arestas de fronteira | 12 |
| Componentes de fronteira (b) | 1 |

Portanto,
[
\chi=V-E+F=17-42+24=-1.
]
Pela classificação das superfícies compactas, conexas e orientáveis,
[
-1=2-2g-1\quad\Longrightarrow\quad\boxed{g=1}.
]

A fronteira é um ciclo combinatório com 12 arestas. A auditoria também verifica que cada aresta interna pertence a exatamente dois triângulos, com orientações opostas, enquanto cada aresta de fronteira pertence a exatamente um triângulo.

## 4. Verificador

O programa [`simulacoes/triangulacao_ribbon_trevo.py`](../simulacoes/triangulacao_ribbon_trevo.py) constrói o quociente dos vértices dos polígonos, triangula as cinco regiões e verifica:
- contagens (V=17), (E=42), (F=24);
- incidência das arestas;
- compatibilidade de orientação;
- conectividade;
- uma única componente de fronteira;
- característica de Euler (-1) e gênero (1).

Para reproduzir:
```bash
python simulacoes/triangulacao_ribbon_trevo.py
python simulacoes/triangulacao_ribbon_trevo.py --json triangulacao-ribbon.json
```

## 5. Alcance matemático e ressalva espacial

Esta é uma triangulação explícita do **espessamento ribbon abstrato** de dois discos e três bandas. Ela fecha a lacuna entre a descrição ribbon e uma triangulação combinatória auditável da superfície abstrata.

Ela ainda não é uma triangulação PL embutida em (mathbb R^3). Em particular, o ciclo de 12 arestas não foi realizado como curva espacial do trevo e os dados de cruzamento do diagrama não foram convertidos em coordenadas de bandas. Para afirmar que a fronteira é o trevo em uma realização espacial, será necessário construir o embedding das bandas e verificar a projeção regular com seus sinais de cruzamento.

A conclusão autorizada é, portanto:
[
\boxed{\text{superfície ribbon abstrata: conexa, orientável, }b=1,\ g=1.}
]
Não se afirma ainda uma construção espacial certificada da superfície de Seifert do trevo.

## Referências

- Adams, C. C. *The Knot Book*. American Mathematical Society, 2004.
- Lickorish, W. B. R. *An Introduction to Knot Theory*. Springer, 1997.
- Rolfsen, D. *Knots and Links*. Publish or Perish, 1976.
