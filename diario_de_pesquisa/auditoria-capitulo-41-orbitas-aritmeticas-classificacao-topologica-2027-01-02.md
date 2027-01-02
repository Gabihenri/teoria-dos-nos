# Auditoria editorial e de apelos visuais — Capítulo 41

Data: 02/01/2027.

## Plano e fontes

O plano editorial reserva o Capítulo 41 a “Órbitas aritméticas versus classificação topológica”. A síntese usa como fontes internas o Capítulo 31 (órbitas aritméticas dos multiplicadores em ordens ímpares, AH.7.449) e o Capítulo 21 (equivalência homotópica, simples e torção de Whitehead). A comparação C15/C21 remete aos capítulos 39 e 40.

## Artefatos e integração

- `docs/pesquisa/41-orbitas-aritmeticas-classificacao-topologica-limites.md`
- `latex/volume-I/chapters/ch41-arithmetic-orbits-topological-classification.tex`
- incluído em `latex/volume-I/main.tex`, depois do Capítulo 40.
- atualizados matriz editorial, índice do Volume I, índice de pesquisa, índice mestre, navegação MkDocs e verificador editorial para 41 capítulos.

## Auditoria de conteúdo

A prova aritmética usa fatoração prima, CRT e a ausência de pontos fixos de (a\mapsto-a) entre as unidades quando (n>1) é ímpar. Conclui (2^{\omega(n)}) raízes e (2^{\omega(n)-1}) órbitas de sinal. Não deduz torção a partir da contagem.

Os critérios de equivalência homotópica e simples-homotópica são explicitamente limitados à família de espaços lens tridimensionais e às convenções citadas no Capítulo 21. O exemplo (L(7,1),L(7,2)) é deduzido por congruências. O capítulo ressalva que uma congruência não calcula as coordenadas da torção de uma equivalência específica.

## Auditoria de apelos visuais

Não foram introduzidas figuras ou diagramas: a matéria é uma distinção lógica entre níveis de classificação, e um diagrama geométrico poderia sugerir equivalências não demonstradas. Foi incluída uma única tabela de cinco linhas, comparando dado/relacão, conclusão válida e conclusão não autorizada.

Critérios para a futura inspeção do PDF:
- tabela dentro da mancha de texto, sem ultrapassar margens;
- colunas legíveis, sem quebra que separe a condição matemática da sua interpretação;
- símbolos de congruência e parâmetros legíveis;
- distinção clara entre “homotópica”, “simples-homotópica” e “torção de Whitehead”;
- ressalva C15 visível e sem destaque gráfico que sugira resolução.

A inspeção visual do PDF renderizado ainda está pendente. A fonte foi verificada textualmente e não usa imagens externas.

## Classificação epistemológica

- Demonstrado: contagem das raízes e órbitas para todo (n>1) ímpar.
- Teoremas clássicos aplicados: critérios de classificação lens e critério de Whitehead, no escopo citado.
- Deduzido: exemplo (L(7,1)\simeq L(7,2)), não simples-homotópicos; órbitas C15 e C21.
- Computacional: testes finitos de congruências são auxiliares, não prova dos teoremas gerais.
- Em aberto: torção explícita de equivalência específica em (Wh(C_7)), classificações mais gerais de mapas e torção da colagem original C15.

## Ressalva

A torção da colagem geométrica original C15 permanece em aberto. Não se transfere a ela nenhum resultado de unidades residuais, órbitas aritméticas ou modelos auxiliares. AH.854 continua não homologada; AH.886 permanece limitada ao escopo restrito homologado.

## Estado

Síntese de trabalho integrada. Build, revisão bibliográfica e inspeção visual efetiva do PDF pendentes; não aprovada para submissão.
