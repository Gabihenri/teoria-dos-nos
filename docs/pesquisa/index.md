# Pesquisa matemática avançada

Esta seção é a camada de leitura científica integrada do projeto. Ela não substitui o caderno cronológico nem os arquivos técnicos: seleciona problemas, fixa convenções, explicita dependências e conecta resultados a demonstrações e certificados.

## Programa matemático

O núcleo é a teoria topológica de nós e enlaces em dimensão três. O trabalho articula quatro níveis que precisam permanecer distintos:

1. **Topologia dos embeddings:** classificação por isotopia ambiente, arcos próprios, enlaces e tangles.
2. **Combinatória dos diagramas:** projeções regulares, cruzamentos, movimentos de Reidemeister e codificações.
3. **Estruturas algébricas:** grupos de tranças, ações sobre espaços de configurações e multicurvas, estabilizadores e invariantes.
4. **Geometria e auditoria computacional:** construções PL explícitas, coordenadas racionais, matrizes, certificados e testes independentes.

A passagem de um nível ao seguinte exige um teorema ou uma construção explicitamente verificada. Um cálculo matricial não prova isotopia; uma triangulação abstrata não certifica automaticamente o embedding espacial concreto; uma CI aprovada certifica apenas as propriedades efetivamente testadas.

## Percurso de leitura

- [Programa e método matemático](01-programa-e-metodo.md): linguagem, hierarquia de afirmações e padrão de demonstração.
- [Estudo de caso AH.7.722](02-estudo-de-caso-ah-722.md): exemplo de cálculo exato, interpretação geométrica e limite lógico de uma conclusão.
- [Teorema de Reidemeister: demonstração e auditoria](03-teorema-reidemeister-demonstracao-auditada.md): equivalência entre isotopia ambiente e movimentos locais, com dependências e ressalvas.
- [Movimentos de Reidemeister: modelos locais](04-movimentos-reidemeister-modelos-locais.md): análise separada dos tipos I, II e III, admissibilidade dos dados de cruzamento e consequências.
- [Nó trivial e enlace de Hopf](05-no-trivial-e-enlace-de-hopf.md): exemplos fundamentais, número de ligação, grupo fundamental e cálculos de Alexander e Jones sob convenções declaradas.
- [Poder de distinção e limites dos invariantes](06-poder-de-distincao-e-limites-dos-invariantes.md): comparação entre Hopf, Borromeu, unlink e um exemplo de pretzel; limites lógicos de Alexander, Jones, Milnor e grupo fundamental.
- [Cirurgias de Dehn e geometria de Seifert](07-cirurgias-dehn-trevo-geometria-seifert.md): inclinação periférica, distância à fibra, Euler orbifold, tabela de regimes e modelo espacial 3D do trevo.
- [Nós toroidais: parametrização e superfícies de Seifert](08-nos-toroidais-parametrizacao-superficies-seifert.md): parametrização 3D de T(p,q), fecho de tranças, cálculo de Euler e gênero.
- [Superfície de Seifert do trevo: modelo ribbon](09-superficie-seifert-trevo-modelo-ribbon.md): dois discos e três bandas, permutações ribbon, fronteira única, característica de Euler e gênero um, com limites explícitos da representação abstrata.
- [Malha triangulada de gênero um](10-malha-triangulada-superficie-genero-um.md): triangulação verificável de um toro perfurado, auditoria de V-E+F, orientabilidade e uma fronteira; sem identificação indevida com o trevo espacial.
- [Triangulação do modelo ribbon](11-triangulacao-ribbon-superficie-seifert.md): quociente de dois hexágonos e três retângulos, triangulação de 17 vértices, 42 arestas e 24 faces; fronteira única e gênero um.
- [Do fecho da trança à superfície de Seifert do trevo](12-fecho-tranca-superficie-seifert-trevo.md): certificado diagramático para o fecho de σ₁³, sinais dos cruzamentos, suavização de Seifert e distinção entre identificação diagramática e realização PL coordenada.
- [Gênero mínimo do trevo: superfície de Seifert e cota de Alexander](13-genero-minimo-trevo-alexander.md): matriz de Seifert, cálculo exato de Δ(t), cota inferior pelo span e prova de que o gênero mínimo é um.
- [Cálculo independente por Fox](14-calculo-fox-trevo.md): apresentação Wirtinger, derivadas de Fox, ideal de Alexander e auditoria cruzada com a matriz de Seifert.
- [Estrutura do grupo do trevo](15-estrutura-grupo-trevo.md): forma \(a^2=b^3\), elemento central infinito, quociente \(C_2*C_3\) e abelianização.

- [Periferia do complemento do trevo](16-periferia-complemento-trevo.md): meridiano, longitude preferida, fibra regular e inclinações de Dehn.

- [Geometria das cirurgias no trevo](17-geometria-cirurgias-trevo.md): distinção entre geometria da base orbifold e geometria tridimensional da variedade preenchida.

- [Preenchimentos excepcionais do trevo](18-preenchimentos-excepcionais-trevo.md): critério lens de Moser, cirurgia paralela à fibra, grupo e homologia dos preenchimentos.\n\n## Corpus técnico

- [Fundamentos](../fundamentos/README.md): definições e resultados estruturantes, incluindo duas abordagens ao teorema de Reidemeister.
- [Fundamentals e registros AH](../fundamentals/): desenvolvimento técnico avançado e registros numerados.
- [Índice-mestre](../indice-mestre.md): sequência cronológica e ligações para os registros individuais.
- [Bibliografia](../bibliografia/README.md): fontes e ressalvas de auditoria.
- [Problemas abertos](../problemas_abertos/README.md): questões candidatas, sem alegação automática de originalidade.

## Estado editorial

Esta camada está em implantação. Os capítulos são sínteses orientadoras e não declaram que todos os registros AH foram auditados como teoremas. A expansão será feita por módulos, preservando as ressalvas e o histórico do repositório.
