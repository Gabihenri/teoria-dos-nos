# Etapa 583-CZ.3-AH.7.370 — composição: quociente CW e reconstrução ribbon

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Pergunta

A reconstrução ribbon pode ser obtida de modo efetivo após colar duas patches com fronteira, usando construções já existentes no repositório?

## Auditoria de antecedentes

A leitura conjunta das etapas anteriores distingue três modelos que não devem ser confundidos:

1. **AH.7.357 — darts livres:** emparelha todos os darts de interface ainda não pareados e preserva as rotações locais. É uma cirurgia efetiva para patches cujo contorno é fornecido como darts livres. O próprio escopo não identifica automaticamente esse contorno com os ciclos de fronteira `phi=sigma o alpha` de uma vizinhança ribbon.
2. **AH.7.365 — quociente CW:** identifica vértices e arestas de duas cellulações ao longo de ciclos de arestas orientadas, invertendo a orientação da segunda face na aresta quociente. Produz uma cellulação fechada quando as fronteiras selecionadas esgotam as fronteiras das patches.
3. **AH.7.366 — reconstrução ribbon:** para uma cellulação fechada orientada, constrói a involução de arestas `alpha`, toma a permutação de sucessão nas faces `phi_F` e define `sigma=phi_F o alpha`. A condição de incidência verifica que `sigma` gira darts no mesmo vértice. Logo `sigma o alpha=phi_F`.

A AH.7.369 usa ainda um quarto formato: núcleos ribbon com ciclos de fronteira do espessamento e costura externa. Esse registro não contém, por si só, uma cellulação CW com vértices, arestas e caminhadas de faces pronta para a AH.7.365. Portanto, não se pode declarar que a composição abaixo já converte diretamente qualquer saída da AH.7.369.

## Construção desta etapa

Foi criado um pipeline que compõe os módulos já auditados:

`duas patches CW orientadas`
`-> AH.7.365: quociente reversor das fronteiras`
`-> cellulação fechada`
`-> AH.7.366: alpha e sigma`
`-> validação de permutações, incidência e Euler.`

Hipóteses explícitas:
- cada patch tem exatamente uma componente de fronteira;
- os ciclos selecionados são fronteiras declaradas e têm a mesma subdivisão por arestas;
- os identificadores das duas patches são disjuntos;
- a colagem reversora não cria laços no modelo CW mínimo da AH.7.365;
- as faces orientadas resultantes cobrem cada dart orientado exatamente uma vez.

A família de teste usa dois discos poligonais com (n) lados, (3\leq n\leq8), colados por todos os deslocamentos cíclicos possíveis. O quociente deve ter (V=n), (E=n), (F=2), (chi=2), e a reconstrução deve produzir uma única superfície conexa de gênero zero.

## Resultado computacional

- 6 tamanhos de polígono: (n=3,4,5,6,7,8).
- Todos os (n) deslocamentos cíclicos por tamanho.
- Total: **33 composições colagem–reconstrução**.
- Em cada caso: (V=n), (E=n), (F=2), (C=1), (g=0), (chi=2).
- A involução `alpha` é fixa-livre e satisfaz `alpha²=id`.
- A permutação `sigma` é bijetiva e tem (n) ciclos de vértices.
- Os dois ciclos de faces reconstruídos coincidem com os ciclos da permutação ribbon `sigma o alpha`.

## Resultado matemático e limite

**Demonstrado algebricamente sob as hipóteses de AH.7.366:** se cada dart orientado aparece exatamente uma vez nas faces orientadas e a sucessão facial respeita a incidência, então `sigma=phi_F o alpha` define as rotações locais e `sigma o alpha=phi_F`. A composição preserva a cellulação quociente construída em AH.7.365.

**Verificado computacionalmente:** a composição concreta para pares de discos poligonais com 3 a 8 lados e todos os deslocamentos cíclicos; testes negativos para subdivisão incompatível e número de fronteiras fora do escopo.

**Não demonstrado:** que toda saída da AH.7.367 ou AH.7.369 admite conversão automática para uma cellulação CW com as hipóteses requeridas; patches com múltiplas fronteiras não selecionadas; cellulações com laços ou incidências não regulares; equivalência com o modelo de darts livres da AH.7.357 em geral.

## Consequência para a próxima etapa

O gargalo foi reduzido: a reconstrução única ((alpha,sigma)) está operacional para uma classe explícita de colagens CW fechadas. A próxima tarefa é construir um adaptador matematicamente fiel entre o espessamento ribbon ((D,alpha,sigma)) com fronteira e uma cellulação CW de superfície com bordo, preservando as subdivisões e as rotações. Não se deve simplesmente identificar um ciclo `sigma o alpha` com uma lista de arestas CW sem provar a correspondência entre estados, vértices de bordo e intervalos de bordo.

## Arquivos

- `scripts/verify_stage583cz3ah7_370_cellulation_to_ribbon_pipeline.py`
- `scripts/tests/test_stage583cz3ah7_370_cellulation_to_ribbon_pipeline.py`
- `.github/workflows/verify-stage583cz3ah7-370.yml`

Dependências reutilizadas, sem alteração:
- `scripts/verify_stage583cz3ah7_365_cellulation_quotient.py`
- `scripts/verify_stage583cz3ah7_366_ribbon_reconstruction.py`

## CI

A homologação desta etapa depende da execução do workflow AH.7.370 sobre os arquivos listados. O escopo da CI é a execução do pipeline e dos testes finitos; não substitui a prova geral nem amplia as hipóteses dos módulos anteriores.

**Estado epistemológico:** construção computacional validável em uma família finita; extensão para patches ribbon arbitrárias permanece em aberto.


## Homologação CI

- Execução inicial: [50048279598](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50048279598) — sucesso.
- Execução após o registro do diário: [50048323612](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50048323612) — sucesso.
- O verificador executou as 33 composições; a suíte específica contém **18 testes aprovados**.
- Homologação restrita à família de discos poligonais e às hipóteses CW declaradas. A conversão geral de patches ribbon com bordo permanece aberta.

**Estado:** homologada computacionalmente para o escopo declarado.
