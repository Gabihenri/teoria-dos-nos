# Etapa editorial Livro Volume I — 010: auditoria geométrica vinculada às fontes SVG

**Data:** 2027-01-01  
**Escopo:** validação dos movimentos RI, RII e RIII a partir dos caminhos SVG versionados.  
**Estado:** CI geométrica aprovada; inspeção visual pública pós-deploy ainda não confirmada por esta interface; revisão topológica independente pendente.

## 1. Reidemeister I

O verificador deixou de usar vetores tangentes normalizados digitados manualmente. Calcula as derivadas das duas cúbicas que chegam ao ponto repetido (915,270):
- ramo sobrepassante: (120,-75);
- ramo subpassante: (60,60);
- determinante: 11700, não nulo.

Isso verifica transversalidade do ponto duplo no modelo de curvas de Bézier do SVG.

## 2. Reidemeister II

A etapa 009 foi integrada: os pontos médios das duas cúbicas do ramo subpassante são (900,300) e (1242.5,300), com tangentes (60,270) e (75,-270). Os determinantes em relação ao sobrepassante horizontal são +270 e −270.

## 3. Reidemeister III

O verificador agora usa os vértices efetivos dos caminhos do SVG e preenche apenas os pequenos intervalos brancos pelos seus extremos.

- Before: A-B (230,250), A-C (450,250), B-C (22800/67, 20760/67), aproximadamente (340.299,309.851).
- After: A-B (1250,370), A-C (1030,370), B-C (144680/127,39355/127), aproximadamente (1139.213,309.882).

Cada par de ramos cruza exatamente uma vez em cada painel. As ordens de cruzamento ao longo de A, B e C são invertidas entre os dois estados; as lacunas indicam os subpassantes, mantendo A>B>C.

## 4. Vinculação à fonte

O script verificadores/reidemeister_diagram_geometry.py agora lê os três arquivos SVG e confirma a presença dos segmentos e lacunas que alimentam os cálculos. Isso evita que o verificador continue passando se os caminhos-fonte forem alterados sem atualizar o modelo geométrico.

## 5. Histórico de CI

- O primeiro teste de coordenadas RII em 53171067264 falhou porque uma avaliação aritmética intermediária estava incorreta; a CI detectou o erro.
- A fórmula de Bézier foi reavaliada; os valores corretos (900,300) e (1242.5,300) foram restaurados e testados.
- A primeira tentativa de vincular os caminhos SVG falhou por duas strings de comandos SVG escritas como se fossem comandos M independentes, quando eram continuações C. As asserções foram alinhadas ao caminho real.
- CI editorial 53172381556: sucesso, incluindo “Verify editorial dossier” e “Audit Reidemeister crossing geometry”.

## 6. Limites

O verificador confirma geometria planar declarada, transversalidade local e lacunas de sobre/baixo vinculadas aos SVGs. Não prova isotopia ambiente, parametrização de uma família completa de projeções ou equivalência de enlaces em 3D. A revisão matemática independente dos diagramas permanece necessária.

A pesquisa C15/Wh(C15) continua em aberto e não é objeto desta etapa.
