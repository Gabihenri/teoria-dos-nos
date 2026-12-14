# Etapa 75 — Correção da orientação cíclica e auditoria da ação modular — 14/12/2026

**Motivação:** auditar a convenção geométrica usada na Etapa 74 antes de usá-la para identificar a rotação de T_b.

## 1. Correção necessária na Etapa 74

A Etapa 74 chamou de positiva a sequência
\[
(T_0,T_1,B_1,B_0).
\]
Isso está incorreto para o retângulo orientado pela forma padrão dx∧dy, com x para a direita e y para cima. Essa sequência percorre a borda no sentido horário.

A orientação positiva (anti-horária), começando no canto superior esquerdo, é
\[
\boxed{(T_0,B_0,B_1,T_1)}.
\]
A Etapa 74 deve ser lida com essa correção. A contagem de oito permutações continua correta, mas a codificação numérica das permutações muda.

## 2. Emparelhamentos na ordem corrigida

Numeramos:
\[
0=T_0,\quad 1=B_0,\quad 2=B_1,\quad 3=T_1.
\]

Então:
- para T4_1, o emparelhamento horizontal é
\[
H=\{\{0,3\},\{1,2\}\};
\]
- para T_b, o emparelhamento vertical é
\[
V=\{\{0,1\},\{2,3\}\}.
\]

Uma permutação sigma em S4 leva H a V se e somente se sigma(H)=V.

## 3. Enumeração corrigida

A enumeração exaustiva das 24 permutações dá exatamente:
\[
\boxed{0231,\ 0321,\ 1230,\ 1320,\ 2013,\ 2103,\ 3012,\ 3102.}
\]

A contagem continua sendo oito, conforme esperado: o estabilizador de um emparelhamento perfeito de quatro pontos tem ordem 2²·2!=8.

O script independente scripts/compatible_boundary_permutations.py enumera as 24 permutações, verifica a imagem do emparelhamento e testa por assert a lista resultante.

## 4. O que a literatura efetivamente fornece sobre a ação

Na seção 3 do artigo de Kotelskiy–Watson–Zibrowius, os autores dizem que a ação linear de SL(2,Z) no recobrimento planar R²\\Z² corresponde a Dehn twists em S²_4, ou, equivalentemente, a adicionar twists nas extremidades do tangle. A observação remete a Zib23b, Observation 3.2.

Isso confirma que a parametrização da fronteira é essencial para traduzir torções das extremidades em transformações de slopes. Não fornece, porém, a identificação específica da rotação de pi/2 usada para formar T_b com uma matriz particular na base adotada.

A seção 7.8 apenas afirma que T_b é a soma de duas cópias de T4_1, depois de girar uma delas por pi/2. O texto consultado não especifica ali uma marcação nomeada dos quatro punctures, a identificação com a parametrização auxiliar da seção 3, nem a imagem dos arcos de referência.

## 5. Distinções preservadas

- A sequência cíclica corrigida é uma convenção geométrica explícita para o retângulo kht++.
- As oito permutações são compatibilidades combinatórias entre dois emparelhamentos.
- Uma permutação não determina a classe de mapeamento da esfera quatro-pontuada.
- A ação de twists puros pode ser não trivial mesmo quando os punctures são fixados.
- A rotação de pi/2 em §7.8 não deve ser identificada automaticamente com a rotação vertical da Figura 1 nem com a rotação planar padrão que induz s ↦ -1/s.

## 6. Próximo passo

A investigação deve agora localizar a convenção precisa de Zib23b, Observation 3.2 e a marcação auxiliar usada para os dados de T4_1 em KWZ21a. O alvo é obter a correspondência entre:
1. os quatro endpoints da apresentação kht++;
2. os quatro punctures da esfera S²_4;
3. os arcos parametrizantes e o puncture distinguido;
4. os geradores de SL(2,Z) usados para representar twists nas extremidades.

Somente com essa cadeia de identificações poderemos calcular a matriz da rotação com sinal e convenções verificáveis.

## 7. Fontes

- Kotelskiy, Watson, Zibrowius, Thin links and Conway spheres, seção 3, especialmente a discussão do recobrimento planar e ação de SL(2,Z): https://doi.org/10.1112/S0010437X24007152
- Mesmo artigo, seção 7.8, descrição da construção de T_b por soma de duas cópias de T4_1 após rotação por pi/2.
- Código kht++ para palavras Morse e cortes: https://github.com/cbz20/khtpp/blob/main/sources/modules/Tangles.cpp

## 8. Classificação

- **Correção formal:** sequência positiva na borda retangular é T0,B0,B1,T1, não T0,T1,B1,B0.
- **Demonstrado por enumeração:** oito permutações compatíveis, agora na codificação corrigida.
- **Confirmado na literatura:** SL(2,Z) age no recobrimento planar e corresponde a twists nas extremidades.
- **Não determinado:** matriz específica da rotação de §7.8.
- **Não determinado:** identificação entre endpoints kht++ e punctures/arcos parametrizantes KWZ.

A correção não invalida a contagem nem a distinção dos emparelhamentos da Etapa 73; corrige a orientação declarada e a codificação das permutações. Pesquisa em andamento, sem alegação de novidade.
