# Etapa 583-CZ.3-AH.7.382 — Seifert–van Kampen e produto livre amalgamado

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Questão

AH.7.381 extraiu apresentações celulares de (pi_1) dos complexos CW. Esta etapa constrói a apresentação algébrica prevista pelo teorema de Seifert–van Kampen para a união de duas superfícies ao longo de uma única componente circular conexa da fronteira.

## Construção

Sejam (X) e (Y) superfícies conexas, com uma componente circular de fronteira identificada por um homeomorfismo (f:S^1	o S^1). Escolhidos caminhos de base para transportar os laços de fronteira aos pontos-base das apresentações, o pushout é apresentado por:

[
pi_1(X)*_{pi_1(S^1)}pi_1(Y)
cong
rac{pi_1(X)*pi_1(Y)}
{langle!langle i_X(c)i_Y(f_*(c))^{-1}angle!angle}.
]

A implementação:

1. obtém as apresentações celulares dos operandos via AH.7.381;
2. escolhe a árvore geradora já usada em cada apresentação;
3. expressa os laços de fronteira nos geradores não pertencentes à árvore;
4. renomeia separadamente os geradores dos operandos;
5. preserva as relações internas de cada apresentação;
6. acrescenta a relação de identificação da fronteira;
7. permite especificar o grau (+1) ou (-1) do mapa entre os ciclos orientados escolhidos.

Como os caminhos na árvore geradora são triviais na apresentação baseada na árvore contraída, as palavras dos laços de fronteira são transportadas ao ponto-base sem introduzir geradores adicionais.

## Resultados

Foram construídos três pushouts de uma única componente circular:

| Colagem | Consequência algébrica verificada |
|---|---|
| Disco + disco | posto da abelianização racional 0 |
| Anel + disco | posto da abelianização racional 0 |
| Anel + anel, por uma fronteira | posto da abelianização racional 1 |

Interpretação esperada:
- disco colado a disco: grupo trivial;
- anel tampado por disco: o gerador do anel é morto pela relação da fronteira;
- dois anéis colados por uma fronteira: o pushout identifica os geradores cíclicos de fronteira e conserva um gerador livre.

O verificador calcula o posto da abelianização sobre (mathbb Q). Isso é um teste necessário de consistência, mas não prova por si só a isomorfia de grupos não abelianos.

## Hipóteses e limites do teorema

O uso do produto livre amalgamado requer uma interseção conexa e hipóteses de conectividade apropriadas para Seifert–van Kampen. Nesta implementação, a interseção é uma única circunferência de fronteira, e os mapas são codificados pelo grau entre as orientações escolhidas dos ciclos.

**Não se cobre nesta etapa** a colagem simultânea por várias componentes circulares. Quando a interseção é desconexa, o pushout simples de grupos baseado em uma única componente não basta, em geral: é necessário registrar caminhos entre componentes e a estrutura de grafo de espaços/grupoide. Por isso, a função rejeita explicitamente mais de um par de fronteiras por chamada.

Também não há decisão geral do problema da palavra, simplificador de apresentações por transformações de Tietze nem algoritmo geral de isomorfismo de grupos.

## Arquivos

- `scripts/verify_stage583cz3ah7_382_van_kampen_pushout.py`
- `scripts/tests/test_stage583cz3ah7_382_van_kampen_pushout.py`
- `.github/workflows/verify-stage583cz3ah7-382.yml`

## Estado epistemológico

**Teorema aplicado:** sob as hipóteses de Seifert–van Kampen, a apresentação construída é a apresentação do pushout dos grupos fundamentais com as imagens dos laços da interseção identificadas.

**Verificado computacionalmente:** três pushouts de uma única fronteira e seus postos de abelianização racional; orientação de mapa (+1/-1); rejeição de interseções com múltiplas componentes.

**Aberto para a próxima etapa:** comparar sistematicamente a apresentação algébrica com a apresentação extraída diretamente do complexo quociente, incluindo transporte explícito de mapas de fronteira, e tratar interseções desconexas por grupoides ou grafos de grupos.

## Critério de homologação

A CI deve aprovar o verificador e os testes. A homologação cobre a implementação e os fixtures finitos, não uma solução geral de equivalência de apresentações.


## Homologação computacional

- [Execução 50052721683](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50052721683) — sucesso após correção da redução dos caminhos na árvore geradora.
- Verificador principal aprovado.
- Cinco testes automatizados aprovados.
- Casos: disco–disco, anel–disco e anel–anel, cada par unido por uma única componente circular.
- A tentativa inicial revelou uma falha de implementação: o caminho da árvore geradora ainda era referenciado após a contração da árvore. A correção remove esses termos, pois são identidade na apresentação celular baseada na árvore.

**Homologação limitada:** a implementação produz os pushouts apresentados e valida os casos e postos abelianos incluídos. A comparação algorítmica completa com apresentações extraídas dos quocientes CW e o tratamento de interseções desconexas permanecem trabalho futuro.
