# Etapa 583-CZ.3-Q — holonomia alternada de ciclos C8 com coeficientes em F5

**Data:** 16/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`, branch `main`  
**Status:** homologada por duas execuções CI independentes.

## Motivação

A etapa CZ.3-P contou ciclos C8 no grafo bipartido de incidência, mas a projeção para o grafo simples descarta os valores dos coeficientes não nulos da matriz sobre (\mathbb F_5). Esta etapa define um descritor algébrico que recupera parte dessa informação.

## Definição

Para um ciclo rotulado
[
C_0-R_0-C_1-R_1-C_2-R_2-C_3-R_3-C_0,
]
com coeficientes não nulos (a_{r,c}\in\mathbb F_5^*\), define-se a holonomia orientada:
[
h(C)=
\frac{a_{R_0,C_0}a_{R_1,C_1}a_{R_2,C_2}a_{R_3,C_3}}
{a_{R_0,C_1}a_{R_1,C_2}a_{R_2,C_3}a_{R_3,C_0}}
\pmod 5.
]

A inversão da orientação troca (h) por (h^{-1}). Portanto, para ciclos não orientados, o descritor natural é a classe de inversão:
- ({1,4}), representada por 1;
- ({2,3}), representada por 2.

## Propriedade de gauge

Sob reescala diagonal independente das linhas e colunas,
[
a_{r,c}\longmapsto u_r a_{r,c}v_c,
qquad u_r,v_c\in\mathbb F_5^*,
]
cada fator de linha e coluna aparece uma vez no numerador e uma vez no denominador. Logo (h(C)) é invariante sob essa ação.

As quatro decomposições de um ciclo C8 em dois caminhos de três arestas e duas arestas cruzadas produzem, por rotação cíclica, (h,h^{-1},h,h^{-1}). Assim, a classe de inversão é independente da decomposição escolhida.

## Verificação computacional

O verificador `scripts/verify_stage583cz3q_f5_c8_holonomy.py`:
- examinou exaustivamente os (2^{16}=65.536) suportes de grafos bipartidos (4\times4);
- verificou 18.432 ciclos C8 rotulados nessas instâncias;
- verificou 100 matrizes retangulares aleatórias ponderadas, com 16.618 ciclos C8;
- aplicou reescalas diagonais aleatórias de linhas e colunas e confirmou a invariância da classe em todos os ciclos verificados.

Resultados das instâncias exaustivas (4\times4), com rótulos determinísticos não nulos:
- classe ({1,4}): 10.240 ciclos;
- classe ({2,3}): 8.192 ciclos.

Nas 100 matrizes retangulares aleatórias:
- classe ({1,4}): 8.410 ciclos;
- classe ({2,3}): 8.208 ciclos.

As frequências acima são apenas resultados das famílias de teste construídas; não são estimativas da distribuição na matriz de origem.

## CI e reprodutibilidade

Duas execuções independentes foram concluídas com sucesso:
- Run `49741826904`, job `153232081976`, artifact `16971359330`.
- Run `49741835501`, job `153232108922`, artifact `16971309955`.

## Limites e próxima etapa

A identidade algébrica e a invariância de gauge foram validadas em instâncias pequenas e aleatórias, mas **a distribuição de holonomia ainda não foi calculada na matriz completa da Etapa 583-CC**. A próxima etapa deverá adaptar o censo componente a componente para acumular as duas classes ({1,4}) e ({2,3}) sobre os 157.435.838.818 ciclos, com inclusão-exclusão ponderada e oráculo direto em amostras.

Mesmo que essa distribuição global seja calculada, ela será inicialmente um descritor da matriz de incidência rotulada e de sua classe de gauge. Não será chamada de invariante topológico do enlace Borromeano sem uma demonstração independente de invariância sob as transformações topológicas relevantes.

**Conclusão:** Etapa 583-CZ.3-Q homologada como identidade algébrica e verificação de gauge para a holonomia alternada de C8 sobre (\mathbb F_5).
