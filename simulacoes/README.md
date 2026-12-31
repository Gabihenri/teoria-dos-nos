# Simulações

Experimentos computacionais para gerar diagramas, explorar exemplos, testar conjecturas e produzir visualizações. Todo experimento deverá registrar algoritmo, parâmetros, limitações e instruções de reprodução.

Simulações fornecem evidência e ajudam a encontrar padrões ou contraexemplos; não substituem demonstrações matemáticas.
- `torcao_reidemeister_lens.py`: calcula a família de torções de Reidemeister de espaços lens em anéis ciclotômicos exatos; inclui teste comparativo para `L(7,1)` e `L(7,2)`. Não prova a classificação topológica geral.

- `equivalencia_lens.py`: verifica os critérios modulares de equivalência homotópica e simples-homotópica para espaços lens tridimensionais; não calcula torção de Whitehead.

- `whitehead_c7.py`: verifica aritmética exata das unidades de Bass selecionadas e o posto teórico de `Wh(C7)`; não calcula a torção de uma equivalência homotópica.

- `avaliacoes_bass_c7.py`: avalia unidades de Bass nos caracteres complexos de `C7`; identidades exatas são acompanhadas de diagnósticos numéricos, sem alegar base integral ou torção de uma aplicação.

- `unidades_ciclotomicas_reais.py`: verifica identidades polinomiais no subcampo real de `Q(zeta_7)` e apresenta um diagnóstico numérico do mapa logarítmico; não declara base fundamental de unidades.

- certificado_independencia_unidades.py: usa intervalos racionais e uma série com resto explícito para certificar a independência multiplicativa de duas unidades em Q(zeta_7)^+; não determina o índice do subgrupo.

- `indice_unidades_ciclotomicas.py`: verifica identidades no anel inteiro do campo cúbico e a ação de Galois que transporta o par fundamental clássico para `(-beta,-alpha)`; a fundamentalidade é importada da referência Cohen.

- `determinante_bass_c7.py`: verifica identidades exatas das normas relativas das duas unidades de Bass em `Z[a]/(f)` e calcula determinantes de reticulados; não calcula `SK1` nem o índice global em `Wh(C7)`.

- `quadrado_milnor_c7.py`: verifica aumentos e congruências residuais das duas unidades de Bass e a estrutura de `F_7^*`; não calcula `K_1(O)`, `SK_1(O)` nem o índice em `Wh(C7)`.

- `indice_whitehead_bass_c7.py`: verifica a condição residual em `F_7`, a base do sub-reticulado compatível e o índice 6 das duas unidades de Bass, assumindo os teoremas de K-teoria citados no capítulo 29.
