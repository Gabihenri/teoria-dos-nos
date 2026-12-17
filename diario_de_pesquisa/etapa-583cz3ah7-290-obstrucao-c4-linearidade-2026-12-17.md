# Etapa 583-CZ.3-AH.7.290 — obstrução de C4 e linearidade dos extremizadores

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## 1. Pergunta

As 16 classes de maximizadores de AH.7.289 têm uma propriedade comum: dois geradores distintos intersectam em no máximo um elemento. Em termos do grafo bipartido de incidência, não há ciclos de comprimento quatro. Nesta etapa, testamos se isso é apenas uma observação das classes ou uma obstrução necessária em todo o espaço 5×5.

## 2. Critério exato

Para a família (B_1,ldots,B_5), o número de ciclos (C_4) do grafo de incidência é
[
c_4(B)=sum_{1le i<jle5}
inom{|B_icap B_j|}{2}.
]
Logo (c_4(B)=0) equivale à linearidade da família:
[
|B_icap B_j|le1quad(i
e j).
]

O censo percorre novamente todas as 31⁵ famílias ordenadas de subconjuntos não vazios, filtra as famílias conectadas e separa linearidade e não linearidade. A contagem (mu) continua sendo calculada por programação dinâmica exata sobre as 32 subfamílias.

## 3. Resultado exato

Entre as 23.679.901 famílias conectadas:

- **866.065** são lineares ((c_4=0)).
- **22.813.836** não são lineares ((c_4>0)).
- O máximo global continua sendo **17**, com **59.640** maximizadores rotulados.
- Os maximizadores lineares são exatamente **59.640**.
- O máximo entre as famílias não lineares é **16**.

Portanto, no universo finito 5×5:
[
oxed{c_4(B)>0Longrightarrowmu(B)le16}
]
e, equivalentemente, todo maximizador de valor 17 é linear.

A obstrução é estrita: a presença de ao menos um (C_4) reduz o máximo possível em pelo menos uma unidade em relação ao valor global 17.

## 4. Linearidade não é suficiente

A condição (c_4=0) não caracteriza sozinha os maximizadores. O histograma exato de (mu) entre as famílias lineares é:

| (mu) | Famílias lineares |
|---:|---:|
| 3 | 25 |
| 5 | 1.800 |
| 6 | 4.800 |
| 7 | 5.400 |
| 8 | 43.200 |
| 9 | 43.200 |
| 10 | 64.800 |
| 11 | 67.200 |
| 12 | 136.800 |
| 13 | 194.400 |
| 14 | 129.600 |
| 15 | 79.200 |
| 16 | 36.000 |
| 17 | 59.640 |
| **Total** | **866.065** |

Assim, a linearidade é necessária para a extremalidade em 5×5, mas não suficiente: 806.425 famílias lineares não atingem 17.

## 5. Compatibilidade com dimensões menores

Os censos exaustivos anteriores fornecem o mesmo padrão:

- 3×3: os 78 maximizadores de valor 5 têm (c_4=0).
- 4×4: os 72 maximizadores de valor 10 têm (c_4=0).
- 5×5: os 59.640 maximizadores de valor 17 têm (c_4=0), e todas as famílias com (c_4>0) ficam abaixo do máximo.

Isto motiva a conjectura geral de que maximizadores conectados de (mu) devem ter grafo de incidência livre de (C_4). Ainda não há demonstração para (mge6).

## 6. Arquivos e validação

O verificador C++ da AH.7.289 foi estendido para contar famílias lineares e não lineares, produzir o histograma linear e registrar (c_4), número de arestas e posto cíclico nas classes extremizantes.

- `scripts/borromean_stage583cz3ah7_289_exact_5x5_census.cpp`
- `.github/workflows/verify-stage583cz3ah7-289.yml`
- Certificado: `ah7289-exact-5x5-census`.

A CI valida as identidades:
[
866.065+22.813.836=23.679.901,
]
[
59.640=59.640,
]
onde o primeiro 59.640 é a contagem dos maximizadores globais e o segundo a contagem dos maximizadores lineares. Também confirma (max_{c_4>0}mu=16).

A enumeração exaustiva certifica a afirmação finita 5×5; não prova a conjectura para ordens maiores.

## 7. Próximo problema

Investigar se a obstrução (C_4) admite uma prova local geral: a partir de dois geradores que compartilham dois elementos, construir uma injeção ou emparelhamento entre covers mínimos que force perda quantitativa. Em paralelo, buscar uma caracterização adicional das famílias lineares que atingem igualdade, usando os perfis de grau e o posto cíclico das 16 classes.

## 8. Homologação

A revalidação da CI [50012945601](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50012945601) foi concluída com sucesso após a inclusão das verificações de linearidade e da obstrução não linear. O programa compilou, percorreu as 28.629.151 famílias candidatas, validou as identidades e publicou o certificado.

- Artefato: `ah7289-exact-5x5-census`
- ID: `17096717868`
- SHA-256: `970c1ac07e2ed547f674d099eec80e6ede88c6149de1a5cde3d63d696f318acb`
- Commit de código e workflow auditado: `b2c6925ce6bba9d52efee3e7131143210128e0cf`

A aprovação da CI valida a execução e os invariantes codificados; a interpretação matemática permanece restrita ao universo finito 5×5.
