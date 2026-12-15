# Etapa 305 — Perfis celulares assinados do núcleo D8 — 15/12/2026

## Objetivo
Refinar a ação do grupo combinatório D8 sobre a cúspide strand, distinguindo os quatro elementos do núcleo C4 da representação em H1.

## Método
Para cada automorfismo, calculamos:
- decomposição em ciclos das permutações de 12 vértices, 36 arestas e 24 triângulos;
- número de células fixadas em cada dimensão;
- traço das matrizes de permutação assinadas em C0, C1 e C2;
- produto dos sinais de orientação ao longo de cada ciclo;
- número de Lefschetz L(f)=tr(C0)-tr(C1)+tr(C2).

A convenção de sinal das arestas usa a orientação global baixo→alto; a dos triângulos usa a orientação coerente previamente certificada.

## Resultados para o núcleo C4
Os índices canônicos são 0,1,6,7, com ordens 1,2,4,4.

| Índice | Ordem | Ciclos em C0 | Ciclos em C1 | Ciclos em C2 | Fixas (C0,C1,C2) | L |
|---:|---:|---|---|---|---|---:|
| 0 | 1 | 1^12 | 1^36 | 1^24 | (12,36,24) | 0 |
| 1 | 2 | 2^6 | 2^18 | 2^12 | (0,0,0) | 0 |
| 6 | 4 | 4^3 | 4^9 | 4^6 | (0,0,0) | 0 |
| 7 | 4 | 4^3 | 4^9 | 4^6 | (0,0,0) | 0 |

Aqui, por exemplo, 4^3 significa três ciclos de comprimento 4. Todos os ciclos dos elementos de C4 têm produto de orientação +1.

Assim, o perfil celular distingue três tipos dentro do núcleo: identidade, involução central e os dois elementos de ordem quatro. Os elementos 6 e 7, inversos um do outro, têm o mesmo perfil de ciclos assinados. Isso é esperado para um invariante de tipo de ciclo e não os separa.

## Complemento do núcleo
Os índices 2 e 3 têm quatro vértices fixos e nenhum lado/triângulo fixo; seus traços são (4,0,0), logo L=4.
Os índices 4 e 5 têm dois vértices e duas arestas fixas; as duas arestas fixas são invertidas, produzindo traços (2,-2,0), também L=4.
Todos os quatro agem por -I em H1.

## Lefschetz
A Etapa 304 dá traço em H0 igual a 1, em H1 igual a 2 para I2 e -2 para -I2, e em H2 igual a 1. Portanto:
\[
L(f)=1-\operatorname{tr}(f_*|H_1)+1
=\begin{cases}0,&f_*|H_1=I_2,\\4,&f_*|H_1=-I_2.\end{cases}
\]
Os traços celulares coincidem com os traços alternados em homologia para os oito automorfismos.

## Correção de auditoria
Uma primeira versão do teste usou incorretamente o escalar ±1 como se fosse o traço da matriz 2×2 em H1. A correção usa tr(I2)=2 e tr(-I2)=-2. A execução subsequente passou em CI. Nenhuma conclusão foi mantida com base no teste incorreto.

## Limites e conclusão
Os perfis distinguem a identidade, a involução central e os dois elementos de ordem quatro apenas por ordem/perfil; não separam r de r^{-1}. O número de Lefschetz também não distingue os quatro elementos do núcleo, pois vale zero em todos eles. Trata-se de informação combinatória da ação simplicial na superfície da cúspide, não de classificação de isometrias hiperbólicas ou isotopias ambientes marcadas.

## Reprodutibilidade
Verificador: `scripts/borromean_semisimplicial_cellular_profiles.py`.
CI [49475298391](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49475298391): success; o log confirma todos os oito perfis, a igualdade dos perfis de 6 e 7 e a fórmula de Lefschetz.

## Próxima etapa
Etapa 306: investigar os elementos inversos de ordem quatro por invariantes combinatórios mais finos que o tipo de ciclo assinado — por exemplo, órbitas de flags (vértice–aresta–face), ação no complexo barycêntrico e comparação de palavras de permutação — e testar se algum dado de marcação adicional quebra a equivalência entre r e r^{-1}.
