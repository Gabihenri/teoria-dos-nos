# Etapa 583-CZ.3-AH.7.352 — patch canônico de Reidemeister III

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos` — branch `main`  
**Base:** AH.7.348–351.

## Objetivo

Representar o movimento R3 em um disco com três fios rotulados, três cruzamentos pairwise e seis terminais de fronteira. A operação troca a ordem dos cruzamentos ao longo de cada fio, mantendo as relações de cruzamento e a decoração sobre/baixo.

## Dados do patch

Os pares de fios que se cruzam são:
- X: A com B;
- Y: A com C;
- Z: B com C.

A decoração sobre/baixo é:
- em X, A passa sobre B;
- em Y, A passa sobre C;
- em Z, B passa sobre C.

Antes do movimento, as ordens internas são A: X,Y; B: X,Z; C: Y,Z. Depois, A: Y,X; B: Z,X; C: Z,Y. Os terminais rotulados e o emparelhamento de fronteira permanecem fixos.

## Resultado computacional

O verificador aceita somente os dois patches canônicos, valida a incidência de cada cruzamento, a ordem dos terminais, os três fios e as escolhas sobre/baixo. A aplicação duas vezes restaura exatamente o patch inicial.

Os testes verificam:
- preservação de três fios e três cruzamentos;
- preservação do emparelhamento de fronteira;
- preservação das incidências e das relações sobre/baixo;
- troca das ordens ao longo dos três fios;
- rejeição de atribuições sobre/baixo ou ordens não canônicas.

## Escopo lógico

**Certificado computacional:** consistência da reescrita finita no patch canônico codificado.

**Interpretação topológica:** os dados modelam o movimento local padrão R3; a equivalência topológica é a isotopia local de Reidemeister III. O programa não demonstra equivalência de diagramas arbitrários.

**Não implementado:** reconhecimento geral de vizinhanças R3, colagem automática do patch em mapas combinatórios globais, nem cálculo de invariantes de nós. Também não há aplicação dos conjuntos da trilha AH para os dados diagramáticos.

## Arquivos

- `scripts/verify_stage583cz3ah7_352_reidemeister_iii_patch.py`
- `scripts/tests/test_stage583cz3ah7_352_reidemeister_iii_patch.py`
- `.github/workflows/verify-stage583cz3ah7-352.yml`

**Estado:** aguardando CI.
