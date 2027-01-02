# Auditoria do Capítulo 9 — superfície de Seifert do trevo e modelo ribbon

**Data:** 02/01/2027  
**Fonte:** `docs/pesquisa/09-superficie-seifert-trevo-modelo-ribbon.md`  
**Blob SHA após correção:** `be12a5ece5482b3bf9639e509d3edbc2f003c8bf`  
**Classificação:** **CORRIGIR ANTES DA LIBERAÇÃO EDITORIAL**. O cálculo combinatório é consistente; a fonte continha caracteres de controle e comandos matemáticos corrompidos, agora reescritos.

## 1. Dados e convenções

O modelo usa dois discos (D_0,D_1), três bandas (B_0,B_1,B_2), seis darts e o grafo de retração theta. As permutações são:
[
\alpha=(0\ 3)(1\ 4)(2\ 5),\qquad
\sigma=(0\ 1\ 2)(3\ 4\ 5).
]
Adota-se explicitamente a convenção de fronteira (arphi=\sigma\circ\alpha), isto é, aplicar primeiro (alpha), depois (sigma).

## 2. Verificação exata da fronteira

Aplicando a composição:
- (0\mapsto3\mapsto4);
- (4\mapsto1\mapsto2);
- (2\mapsto5\mapsto3);
- (3\mapsto0\mapsto1);
- (1\mapsto4\mapsto5);
- (5\mapsto2\mapsto0).

Portanto:
[
\varphi=(0\ 4\ 2\ 3\ 1\ 5),
]
um único ciclo. O número de componentes da fronteira é (b=1).

A involução (alpha) tem três ciclos de comprimento dois, correspondentes às três bandas; (sigma) tem dois ciclos de comprimento três, correspondentes aos dois discos. A estrutura ribbon descrita é conexa e orientável sob a convenção de espessamento sem torções.

## 3. Euler e gênero

O espessamento retrai-se no grafo com (V=2), (E=3), logo:
[
\chi=V-E=-1.
]
Para superfície compacta, conexa e orientável:
[
\chi=2-2g-b.
]
Com (b=1), obtém-se (g=1). O cálculo é correto para a superfície abstrata especificada.

## 4. Escopo topológico

O modelo ribbon codifica a superfície abstrata, mas, sem a decoração de cruzamentos do diagrama original, não determina o tipo de nó de sua fronteira. A identificação com o trevo depende da construção via algoritmo de Seifert aplicada ao diagrama usual do trevo. O capítulo reconhece corretamente que não fornece embedding espacial, isotopia de uma malha numérica nem prova independente de minimalidade do gênero.

## 5. Script

O verificador `simulacoes/superficie_seifert_trevo.py` implementa composição (\sigma\circ\alpha), enumera ciclos e verifica (V=2,E=3,b=1,\chi=-1,g=1). O código e sua docstring limitam corretamente o resultado ao modelo ribbon abstrato. O gráfico opcional é apenas um esquema do grafo theta.

## 6. Correções editoriais aplicadas

A fonte continha caracteres de controle em `\bar\varphi`, `\boxed` e expressões como `#mathrm`, além de delimitadores matemáticos sem barras invertidas. A fonte foi reescrita com LaTeX válido, notação consistente e composição explicitada. Nenhuma afirmação topológica mais forte foi acrescentada.

## 7. Decisão

A conversão LaTeX é apropriada como capítulo de trabalho, mantendo a ressalva de que o modelo ribbon não é embedding em (\mathbb R^3). A compilação, as referências, a paginação e a auditoria visual ainda precisam ser verificadas. Não há alegação de originalidade ou prioridade.
