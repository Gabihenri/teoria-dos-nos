# Etapa 583-CZ.3-AH.7.458 — observabilidade direta das figuras originais G2, L=3

**Data:** 18/12/2026  
**Branch:** `research/ah7-458-g2-source-figure-observability`  
**Base:** `main` em `f41ed6db5c4a1ad3dd315d4bfb01298cd037fcc7`.

## 1. Fonte primária reinspecionada

Foi reaberto o PDF oficial Carmi–Cohen, arXiv:2606.22410v1, e inspecionadas diretamente as páginas impressas 45 e 46 em renderização integral. A página 45 mostra o patch local R3→R1 e a página 46 mostra a sequência global de conversão para L=3.

## 2. Leitura corrigida e granular da página 46

A prancha tem seis painéis em três linhas:
- P1: estado inicial;
- P2: após (2R3);
- P3: repetição do estado P2, entrada da transição (2R1);
- P4: após (2R1);
- P5: repetição do estado P4, entrada da transição (R2);
- P6: após (R2).

Portanto, são seis renderizações e quatro estados distintos. A leitura visual permite identificar os dois fios externos aproximadamente verticais, setas de orientação para cima, região central do twist e duas regiões circuladas em verde junto aos clasps. Os painéis P2/P3 e P4/P5 são visualmente repetidos para separar as transições.

A legenda textual da figura dá (([s,s;s,s];Z=(s,s,s))) no início e (([s,s;s,s];Z=(-s,s,s))) no fim. O texto da página anterior explicita a sequência de dois R3 e dois R1 nos cruzamentos extremos distintos, seguida da inserção de um par R2 ((s,-s)).

## 3. Patch local da página 45

O patch R3 desenha quatro rótulos de fronteira: 1 inferior-esquerdo, 2 superior-esquerdo, 3 superior-direito e 4 inferior-direito. Na orientação da imagem, a ordem horária dos rótulos é 2,3,4,1; a anti-horária é 2,1,4,3.

Isso é apenas ordem de rótulos no contorno do patch local. Não permite inferir pares de strands, over/under, sinais ou identidade com qualquer um dos sete crossings do ledger externo.

## 4. Limites de observabilidade

Mesmo na renderização integral de alta resolução do PDF, a figura é um desenho esquemático com linhas manuscritas e sem os dados combinatórios necessários para uma codificação PD independente. Não é legítimo atribuir centros precisos aos sete crossings, nem deduzir o understrand dos pequenos cruzamentos por leitura de pixel. Os círculos verdes indicam regiões de suporte dos movimentos, não são discos topológicos formalmente parametrizados.

**Conclusão visual:** a fonte confirma a sequência e a estrutura global de regiões/ramificações descrita acima, mas não fornece, por si só, uma transcrição legível e inequívoca dos sete cruzamentos com rotação cíclica e over/under. Assim, a correspondência figura→ledger externo continua indeterminada.

## 5. Artefatos

- `data/carmi_cohen_g2_source_figure_observability_L3.json`: inventário de seis painéis, regiões aproximadas e limites inferenciais.
- `scripts/verify_g2_source_figure_observability.py`: verificador estrutural.
- `scripts/tests/test_g2_source_figure_observability.py`: testes adversariais de limites.
- Workflow dedicado.
- Este diário e índice.

O verificador não certifica planaridade, isotopia ou a correspondência figura→PD.

## 6. Próxima etapa AH.7.459

Não continuar tentando extrair crossing IDs de um raster esquemático sem suporte. A próxima via de maior valor é uma auditoria documental da proveniência: obter a versão-fonte vetorial/TeX da figura ou confirmação dos autores sobre os diagramas intermediários e o mapa de crossings. Em paralelo, formalizar qual dado mínimo de embedding permitiria decidir se o ledger externo corresponde ao desenho. Não promover a objeção a refutação enquanto a correspondência não for confirmada.


## 7. CI e correção adversarial

A primeira execução (`50192785676`) passou no verificador principal, mas falhou em um teste adversarial: o validador ainda aceitava a remoção da proibição explícita de inferir identidades globais a partir dos portos locais. Corrigimos o verificador para exigir exatamente a lista completa de inferências proibidas. A execução seguinte (`50192807359`) concluiu com sucesso; a execução mais recente sobre o HEAD documental (`50192822160`) também concluiu com sucesso. Cinco testes passaram. A CI valida a integridade do inventário e suas barreiras de inferência, não a geometria dos diagramas.
