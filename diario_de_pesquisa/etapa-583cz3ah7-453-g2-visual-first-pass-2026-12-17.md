# Etapa 583-CZ.3-AH.7.453 — primeira auditoria visual estruturada de G2, L=3

**Data:** 17/12/2026  
**Frente:** reconstrução independente de G2  
**Branch:** `research/ah7-453-g2-visual-first-pass`  
**Fonte primária:** Carmi–Cohen, *On trivial Jones–Vassiliev polynomials*, arXiv:2606.22410v1, pp. impressas 45–46 (páginas PDF zero-based 44–45).

## 1. Objetivo e regra de independência

Converter a leitura direta das páginas 45–46 em um registro estruturado de fatos visuais e textuais que possam ser conferidos sem importar os códigos PD da auditoria de Caleb Barnett. Esta etapa não tenta preencher dados que a figura não determina inequivocamente.

A fonte foi reaberta como PDF e as páginas foram inspecionadas em imagem. A p. 45 contém a descrição textual do colapso excepcional G2; a p. 46 ilustra o caso (L=3).

## 2. Sequência afirmada pela fonte

A p. 45 define o estado excepcional
[
\Xi_s=([s,s,s,s]; Z=\{s\}^{L}).
]
Os dois crossings terminais (z_L,z_R), adjacentes aos clasps esquerdo e direito, são distintos quando (L\geq3). A descrição afirma:
- no extremo esquerdo, um movimento (R3) desliza (z_L) através do seed strand e depois um (R1) remove esse crossing;
- a versão com sinal invertido é usada no extremo direito quando (s=-);
- repetindo a sequência no extremo direito, remove-se (z_R);
- depois se insere um par (R2) de sinais ((s,-s)) dentro do disco do twist residual;
- após reindexação, a palavra residual tem (L-1) sinais (s) e um sinal (-s).

Essas são afirmações textuais da fonte. A etapa não as converte automaticamente em uma certificação dos discos de suporte.

## 3. Contabilidade de cruzamentos para L=3

A sequência permite uma consequência aritmética independente da transcrição planar:
- estado A, inicial: quatro crossings de clasp mais três residuais, total 7;
- estado B, após dois (R3): total 7, pois (R3) preserva o número de crossings;
- estado C, após dois (R1): total 5, pois cada (R1) remove um crossing;
- estado D, após um (R2): total 7, pois (R2) acrescenta dois crossings.

Assim, a contagem prevista é
[
7\longrightarrow7\longrightarrow5\longrightarrow7.
]
Para (L=3), a palavra residual reindexada indicada no texto é ((-s,s,s)) na legenda da figura, ou ((s,s,-s)) sob a reindexação textual descrita na p. 45. A diferença de posição exige fixar a orientação e o sentido de enumeração do eixo; não constitui por si só contradição.

## 4. Leitura visual da p. 46

A página organiza a ilustração em três linhas de transições:
1. estado inicial e resultado após (2R3);
2. estado antes/depois de (2R1);
3. estado antes/depois de (R2).

As configurações de entrada das linhas posteriores parecem reapresentar o resultado da linha anterior, com os círculos verdes destacando os suportes locais. Para evitar contar uma repetição gráfica como novo estado topológico, o ledger registra quatro estados distintos A–D e três transições. Esta identificação de estados repetidos é uma leitura visual de trabalho, não uma transcrição combinatória certificada.

Os círculos verdes indicam as regiões locais relevantes no desenho. A figura, sem coordenadas e sem um código de incidências, não basta para determinar de modo inequívoco:
- a ordem cíclica completa dos quatro semiarcos em cada crossing;
- os pares over/under;
- a identificação de todos os arcos entre crossings e portos;
- a convenção completa de sinais derivada da orientação do plano;
- a correspondência inequívoca dos quatro portos em todos os estados.

Por isso, não foram atribuídos crossing IDs, rotação planar ou códigos PD.

## 5. Artefatos e verificação

- `data/g2_l3_visual_ledger.json`: registro estruturado da fonte, estados, transições e lacunas.
- `scripts/verify_g2_l3_visual_ledger.py`: verifica contagem de crossings, sequência de movimentos e coerência aritmética.
- `scripts/tests/test_g2_l3_visual_ledger.py`: cinco testes, incluindo rejeição de PD inventado e de contagens/transições inconsistentes.
- `.github/workflows/verify-g2-l3-visual-ledger.yml`: CI dedicada.

O verificador não interpreta embeddings planares, não gera PD e não prova isotopia. A sua função é proteger a fronteira entre o que foi lido da fonte e o que ainda não foi reconstruído.

## 6. Relação com a objeção externa

Somente após uma transcrição independente de cada estado será feita a comparação com os códigos PD publicados na auditoria externa. O bracket calculado a partir de um PD externo pode reproduzir corretamente uma conta e ainda assim não provar que aquele PD corresponde à figura. A correspondência figura→PD permanece a questão central.

## 7. Próxima etapa

AH.7.454 deverá fixar uma convenção gráfica de orientação do plano e dos quatro portos, produzir uma primeira transcrição independente de um único estado (preferencialmente o estado inicial A), e registrar cada crossing com:
1. quatro semiarcos em ordem cíclica;
2. par over/under;
3. sinal derivado da orientação;
4. quatro arcos adjacentes e seus extremos;
5. região de suporte local.

Cada escolha ambígua deverá permanecer marcada como ambígua, sem ser completada por consulta aos PDs de Barnett. Só depois de validação independente será aplicado o verificador de tangle já existente.

**CI:** execução `50190904911` aprovada; verificador principal e cinco testes `unittest` passaram. A aprovação cobre somente o ledger textual e a contagem de crossings.

**Estado epistemológico:** ledger textual/visual e contagem de crossings verificados; reconstrução combinatória planar ainda não concluída; G2 continua sob objeção séria e não homologado.
