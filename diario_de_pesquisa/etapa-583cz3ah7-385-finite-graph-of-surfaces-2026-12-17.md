# Etapa 583-CZ.3-AH.7.385 — grafos finitos de superfícies

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Questão

AH.7.384 tratou dois espaços conexos com várias componentes circulares de interseção. A generalização natural é um grafo finito de espaços: cada vértice representa uma superfície conexa e cada aresta representa uma identificação de duas circunferências de fronteira.

Para um grafo conexo (G), a escolha de uma árvore geradora separa as arestas em:
- arestas da árvore, que conectam os grupos dos espaços-vértice por relações de identificação;
- arestas fora da árvore, cada uma contribuindo com um gerador estável.

O número de geradores estáveis é o número ciclomático:
[
eta_1(G)=|E(G)|-|V(G)|+1.
]

## Implementação

Arquivos:
- `scripts/verify_stage583cz3ah7_385_finite_graph_of_surfaces.py`
- `scripts/tests/test_stage583cz3ah7_385_finite_graph_of_surfaces.py`
- `.github/workflows/verify-stage583cz3ah7-385.yml`

O construtor algébrico:
1. calcula uma árvore geradora do grafo de espaços;
2. extrai apresentações celulares dos grupos dos vértices;
3. identifica as palavras dos laços de fronteira;
4. impõe relações nas arestas da árvore;
5. introduz uma letra estável para cada aresta fora da árvore.

Também foi implementado um construtor do quociente CW, que identifica simultaneamente vértices e arestas das fronteiras, reescreve as palavras das faces e classifica a superfície resultante. A comparação algébrico-geométrica usa a rotina limitada de reduções elementares de Tietze de AH.7.383.

## Experimentos

### Ciclo triangular de três anéis

Três anéis são ligados em ciclo, usando as duas componentes de fronteira de cada anel uma única vez. O grafo tem três vértices e três arestas. A orientação de cada mapa de fronteira é um dado geométrico independente: a configuração testada como toro usa graus `[+1, -1, -1]`. A escolha `[-1, -1, -1]` produz, neste modelo de ciclos parametrizados, uma superfície não orientável com duas crosscaps (a garrafa de Klein), não um toro. Essa distinção foi descoberta durante a auditoria da primeira execução e incorporada ao parâmetro `degrees` do quociente CW.
[
eta_1(G)=3-3+1=1.
]

Resultados esperados e submetidos à verificação:
- um gerador estável;
- quociente uma superfície orientável fechada de gênero 1;
- (chi=0);
- posto da abelianização racional igual a 2;
- assinatura reduzida algébrica coincidente com a apresentação celular.

### Controle: cadeia de três anéis

O grafo é uma árvore com três vértices e duas arestas:
- nenhum gerador estável;
- quociente orientável com gênero 0 e duas componentes de fronteira;
- (chi=0);
- posto da abelianização racional igual a 1;
- comparação de assinaturas reduzidas com o quociente CW.

## Testes automatizados

Cinco testes cobrem:
1. ciclo triangular e gerador estável;
2. cadeia em árvore sem gerador estável;
3. rejeição de grafo desconexo;
4. rejeição de reutilização de componente de fronteira;
5. rejeição de grau de mapa inválido.

## Hipóteses e limites

**Modelo teórico:** para um grafo de espaços conexos, a apresentação usa os grupos dos vértices, as imagens dos grupos das arestas e letras estáveis correspondentes às arestas fora da árvore geradora.

**Escopo computacional desta etapa:** superfícies poligonais conexas, colagens circulares pareadas, identificações com graus (+1) ou (-1), e grafos de espaços conexos. A implementação verifica os exemplos de ciclo triangular e árvore de três vértices.

**Limitação importante:** os caminhos de transporte entre pontos-base são tratados na convenção de árvores geradoras dos complexos celulares. A implementação não é ainda um construtor irrestrito de grupoides fundamentais para espaços arbitrários, nem um decisor geral de equivalência de apresentações. A coincidência das assinaturas reduzidas é evidência para os fixtures verificados, não prova de equivalência algorítmica universal.

## Próxima investigação

Testar grafos com posto ciclomático maior que 1 e superfícies-vértice de tipos distintos. Em particular, construir um grafo com quatro vértices e cinco arestas para obter dois geradores estáveis, e verificar se o número de letras estáveis acompanha (eta_1(G)) e se a apresentação coincide com o quociente CW.


## Homologação

- [CI 50054011202](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50054011202) — sucesso.
- Verificador principal aprovado.
- Cinco testes automatizados aprovados.
- Ciclo triangular com graus (+1, -1, -1): um gerador estável, superfície orientável de gênero 1, característica de Euler zero, posto da abelianização racional 2 e assinatura reduzida coincidente com a apresentação CW.
- Cadeia de três anéis: grafo-árvore, nenhum gerador estável, superfície de gênero 0 com duas fronteiras e assinatura reduzida coincidente.
- A variante com graus (-1, -1, -1) foi identificada como não orientável, com duas crosscaps; o resultado foi preservado como observação de orientação, não confundido com o caso toro.

**Estado:** AH.7.385 homologada para os dois grafos de três vértices testados.
