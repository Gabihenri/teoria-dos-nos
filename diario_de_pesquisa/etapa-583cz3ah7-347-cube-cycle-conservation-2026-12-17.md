# Etapa 583-CZ.3-AH.7.347 — cubo tridimensional e conservação nos ciclos

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos` — branch `main`  
**Base:** AH.7.335, AH.7.325, AH.7.343, AH.7.344 e AH.7.346.

## 1. Pergunta

A compatibilidade combinatória observada na AH.7.346 deixa aberta a questão de como os sete rótulos se organizam no grafo essencial. Nesta etapa, verificamos se as transições nas arestas e o fechamento dos ciclos admitem uma descrição coordenada exata.

## 2. Identificação com o cubo

Na testemunha AH.7.335, o gerador redundante é (B_4=\{1,2,3\}). Os rótulos dos sete vértices essenciais são exatamente:
[
\{1\},\{2\},\{3\},\{1,2\},\{1,3\},\{2,3\},\{1,2,3\}.
]
A aplicação que envia cada vértice ao seu rótulo é bijetiva sobre os subconjuntos não vazios de (B_4). Duas etiquetas são adjacentes exatamente quando diferem em um elemento. Assim, o grafo essencial é isomorfo ao grafo induzido do cubo (Q_3) após a remoção do vértice correspondente ao conjunto vazio.

O grafo tem sete vértices, nove arestas e número ciclomático:
[
\beta_1=|E|-|V|+1=9-7+1=3.
]

## 3. Regra exata de transição

Se uma aresta acrescenta (B_j) à cobertura interna, o rótulo residual diminui por:
[
R(K\cup\{j\})=R(K)\setminus B_j.
]
Na testemunha, as interseções com o gerador redundante são:
[
B_1\cap B_4=\{1\},\quad
B_2\cap B_4=\{2\},\quad
B_3\cap B_4=\{3\}.
]
Consequentemente, cada uma das nove arestas remove exatamente uma coordenada do rótulo, e essa coordenada é a única interseção correspondente ao gerador alternado daquela aresta.

Isto é uma propriedade específica da testemunha com incidências unitárias da AH.7.344; não é consequência automática de qualquer representação com três bloqueadores.

## 4. Ciclos independentes e conservação

O verificador identifica três quadrados independentes:
[
8\to9\to11\to10\to8,
]
[
8\to9\to13\to12\to8,
]
[
8\to10\to14\to12\to8.
]
Em cada ciclo, cada coordenada removida numa orientação é restaurada quando a aresta é percorrida no sentido inverso. Para cada (x\in B_4), a soma assinada das variações da função indicadora
[
\mathbf 1_{\{x\in R(K)\}}
]
ao longo de um ciclo é zero, pois o percurso retorna ao rótulo inicial. O certificado verifica essa conservação coordenada por coordenada nos três geradores do espaço de ciclos.

A conservação é uma identidade de fechamento, não uma obstrução nova por si só. O resultado útil é a descrição simultânea: o grafo é o cubo puncturado, as arestas têm coordenadas identificadas pelos geradores (B_1,B_2,B_3), e os três ciclos fundamentais fecham exatamente.

## 5. Resultado e alcance

**Demonstrado a partir das definições:** a regra algébrica de transição por remoção de (B_j) e o fechamento de qualquer ciclo implicam balanço assinado zero para cada elemento do universo residual.

**Verificado exaustivamente na testemunha AH.7.335:** isomorfismo com (Q_3\setminus\{\varnothing\}), nove transições unitárias e três ciclos independentes com balanço coordenado nulo.

**Não demonstrado:** que essas condições selecionem uma realização geométrica, ou que excluam uma das mutações disjuntas AH.7.346.

## 6. Limite topológico importante

Os dados (B_1,\ldots,B_{10}) são uma família de subconjuntos. Eles não especificam:
- curvas ou arcos no espaço;
- pontos de cruzamento de um diagrama;
- informação de sobre/baixo;
- orientação de componentes;
- equivalência por isotopia ambiente;
- movimentos de Reidemeister.

Portanto, não podemos chamar a família AH.7.335 de diagrama de nó, nem interpretar a conservação combinatória como invariante topológico. Para obter uma restrição geométrica legítima, será necessário construir explicitamente uma aplicação entre os geradores e dados de um diagrama ou de um enlace e provar que ela preserva as relações relevantes.

## 7. Arquivos

- `scripts/verify_stage583cz3ah7_347_cube_cycle_conservation.py`
- `scripts/tests/test_stage583cz3ah7_347_cube_cycle_conservation.py`
- `.github/workflows/verify-stage583cz3ah7-347.yml`

**Estado inicial:** verificador e testes registrados; CI pendente.
