# Etapa editorial Livro Volume I — 013: auditoria geométrica derivada dos SVGs e refinamento do RII

**Data:** 2027-01-01  
**Escopo:** revisão matemática de TN-V-006, TN-V-007, TN-V-008 e TN-V-009; exportações PDF/EPS.  
**Estado:** CI editorial 53178293399 aprovada; exportação de produção 53177387242 aprovada; Pages 53178293400 aprovada.

## 1. RII — refinamento das lacunas

A auditoria identificou que a lacuna direita estava centrada em x=1240, enquanto a interseção real do último segmento cúbico com o ramo horizontal ocorre em x=1242,5. Além disso, as lacunas anteriores não acompanhavam as tangentes dos subpassantes.

Correção em `diagramas/reidemeister-II.svg`:
- Caminho do subpassante nomeado `rii-underpassing-arc`.
- Caminho do sobrepassante nomeado `rii-overpassing-arc`.
- Lacunas nomeadas `rii-underpass-gaps`.
- Lacuna esquerda: (898,291)–(902,309), centrada em (900,300), vetor paralelo à tangente (60,270).
- Lacuna direita: (1240,309)–(1245,291), centrada em (1242,5;300), vetor paralelo à tangente (75,−270).

Os determinantes dos dois cruzamentos continuam +270 e −270; portanto, os sinais permanecem opostos para as orientações indicadas.

## 2. Auditoria RII derivada do SVG

O verificador agora lê o caminho cúbico real pelo ID XML e recupera os quatro segmentos Bézier. Resolve numericamente as interseções com y=300, calcula as tangentes e testa:
- pontos exatos (900,300) e (1242,5;300);
- transversalidade e sinais opostos;
- centro das lacunas coincidente com cada interseção;
- vetores das lacunas paralelos às tangentes dos ramos subpassantes.

## 3. Auditoria RIII derivada do SVG

Foram adicionados IDs semânticos aos seis caminhos A, B e C e às lacunas de subpassagem nos dois painéis. O verificador lê os comandos M/L do próprio SVG, recompõe cada traço através das lacunas e calcula as interseções.

Resultados:
- Before: AB=(230,250), AC=(450,250), BC=(22800/67,20760/67).
- After: AB=(1250,370), AC=(1030,370), BC=(144680/127,39355/127).
- Cada par cruza exatamente uma vez em cada painel.
- As lacunas cobrem os cruzamentos nos ramos inferiores correspondentes: B em AB; C em AC e BC.
- A ordem dos cruzamentos se inverte ao longo de A, B e C.
- A informação de sobre/baixo mantém A acima de B e C, e B acima de C.

O ponto triplo continua sendo somente a projeção crítica intermediária. Não há alegação de ponto triplo no enlace espacial.

## 4. CI e produção

- Primeira execução do verificador-fonte falhou porque a contagem de segmentos cúbicos RII estava superestimada; a leitura do SVG mostrou quatro segmentos, não cinco.
- Correção aplicada.
- CI editorial **53177875871**: sucesso, incluindo Verify editorial dossier e Audit Reidemeister crossing geometry.
- CI editorial final após atualização de inventário/índices **53178293399**: sucesso.
- Publicação Pages após atualização documental **53178293400**: sucesso.
- Exportação PDF/EPS regenerada após o ajuste de RII: workflow **53177387242**, artefato **18417290112**, oito arquivos validados.

## 5. Limites

As verificações agora derivam geometria de elementos identificados nos SVGs e reduzem o risco de divergência entre desenho e modelo auxiliar. Elas não constituem uma prova de isotopia ambiente, nem substituem revisão independente da realização tridimensional dos movimentos. A revisão de acessibilidade, legibilidade em escala impressa e aprovação editorial permanece.

A identificação da colagem C15 e `Wh(C15)` permanece em aberto.
