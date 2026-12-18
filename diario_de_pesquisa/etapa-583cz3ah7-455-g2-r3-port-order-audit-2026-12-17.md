# Etapa 583-CZ.3-AH.7.455 — auditoria da ordem cíclica dos portos no patch local R3 de G2

**Data:** 17/12/2026  
**Branch:** `research/ah7-455-g2-r3-port-order-audit`  
**Base de trabalho:** AH.7.454  
**Fonte primária:** Carmi–Cohen, *On trivial Jones–Vassiliev polynomials*, arXiv:2606.22410v1, p. impressa 45 (PDF zero-based 44), figura local do movimento (R3).

## 1. Delimitação necessária

A página 45 contém uma figura local do movimento (R3), com quatro portos numerados (1,2,3,4) na fronteira do disco verde. Essa figura é um patch local. Ela não é o diagrama inicial completo da máquina G2 com (L=3), que aparece na página 46.

Esta etapa transcreve somente a disposição visual dos quatro rótulos na fronteira do patch local. Não extrapola essa ordem para os quatro portos da região global de plantio.

## 2. Observação visual

Adotando coordenadas da imagem (x para a direita, y para baixo), os rótulos aparecem:
- 1: inferior esquerdo;
- 2: superior esquerdo;
- 3: superior direito;
- 4: inferior direito.

A ordem ao percorrer a fronteira no sentido horário da imagem é, portanto,
[
2,3,4,1,
]
e no sentido anti-horário da imagem,
[
2,1,4,3.
]

Esta é uma observação de posição de rótulos no raster. Não é ainda a orientação matemática do plano do diagrama, nem identifica por si só o emparelhamento dos portos por strands.

## 3. O que o patch permite afirmar

A fonte rotula a transformação como (R3). O patch tem três cruzamentos antes e três depois; a variação da contagem é zero. A ordem de fronteira dos quatro portos permanece a mesma ao comparar os dois lados do movimento.

O patch não permite, na resolução e no estilo de desenho fornecidos, estabelecer com segurança uma tabela independente de:
- quais portos são unidos pela mesma strand, sem uma transcrição completa das curvas;
- qual ramo passa por cima em cada um dos três cruzamentos;
- sinais dos cruzamentos sob uma orientação planar fixada;
- rotação cíclica dos quatro semiarcos em cada crossing.

Por isso, esses campos permanecem explicitamente não transcritos.

## 4. Relação com o estado global A, L=3

O estado inicial global tem sete cruzamentos segundo a definição textual e a legenda da página 46. O ledger desta etapa mantém sete slots anônimos (C_1,ldots,C_7), mas não lhes atribui coordenadas, incidências ou portos globais. O patch local R3 não fornece informação suficiente para preencher tais campos.

A reconstrução global exige um recorte de alta resolução do desenho inicial completo e rastreamento separado dos sete encontros. Não se deve confundir os quatro portos do disco local R3 com os quatro portos da fronteira do disco global de plantio.

## 5. Artefatos e testes

- `data/g2_l3_r3_local_port_ledger.json`: ordem visual dos quatro portos e limites da observação.
- `scripts/verify_g2_l3_r3_local_port_ledger.py`: verificador restrito ao patch local.
- `scripts/tests/test_g2_l3_r3_local_port_ledger.py`: seis testes, incluindo salvaguardas contra inferência global indevida.
- `.github/workflows/verify-g2-l3-r3-local-port-ledger.yml`: CI dedicada.

A verificação automatizada protege a consistência do ledger; não é uma prova de isotopia nem certifica a leitura geométrica da figura.

## 6. Próxima etapa — AH.7.456

Obter e arquivar um recorte de alta resolução da figura inicial completa da página 46. Em seguida, criar uma grade de candidatos a cruzamento com coordenadas relativas à imagem e rastrear os quatro ramos de cada candidato. Nenhum cruzamento receberá rótulo topológico definitivo até que a continuidade dos quatro ramos e o dado over/under possam ser vistos sem ambiguidade. Se a fonte não mostrar o over/under, a reconstrução será declarada insuficiente e deverá ser buscada uma versão vetorial ou uma figura complementar dos autores.

**Estado epistemológico:** ordem visual dos quatro rótulos no patch local R3 registrada; diagrama global de sete cruzamentos continua sem reconstrução combinatória independente.


## CI e correção de verificador

A primeira execução (`50191418802`) detectou um erro no próprio verificador: a reversão da ordem cíclica estava comparando listas com pontos iniciais diferentes. Corrigimos a comparação mantendo o porto inicial fixo e invertendo apenas o sentido de percurso. A execução subsequente `50191468943` concluiu com sucesso; verificador e seis testes passaram. A execução concorrente `50191476045` também foi iniciada para o mesmo SHA, sem ser usada como base para esta declaração.
