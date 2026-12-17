# Etapa 583-CZ.3-AH.7.366 — reconstrução de mapa ribbon a partir de cellulação fechada

**Data:** 17/12/2026  
**Branch:** `main`.

## Objetivo
Dar um primeiro passo construtivo da cellulação quociente de AH.7.365 para um mapa combinatório ribbon. O escopo é deliberadamente restrito a cellulações fechadas, orientadas, nas quais cada dart orientado aparece exatamente uma vez no contorno de uma face.

## Reconstrução
Para cada aresta (e=(u,v)), criam-se dois darts (d=(e,+1)) e (ar d=(e,-1)), e define-se a involução
[
alpha(e,+1)=(e,-1),quad alpha(e,-1)=(e,+1).
]
As caminhadas orientadas das faces definem uma permutação (arphi_F), que envia cada dart ao seguinte na mesma face. Exige-se que todos os darts orientados apareçam exatamente uma vez e que cada caminhada seja fechada.

A rotação nos vértices é então reconstruída por
[
oxed{sigma=arphi_Fcircalpha}.
]
A condição de incidência é verificada: (d) e (sigma(d)) devem partir do mesmo vértice. Os ciclos de (sigma) são as rotações cíclicas locais. A permutação ribbon de fronteira (sigmaalpha) coincide, pela construção, com (arphi_F).

## Resultado de referência
Aplicando a reconstrução à esfera obtida pela colagem de dois discos quadrangulares em AH.7.365:
[
V=4,quad E=4,quad F=2,quad chi=2,quad g=0.
]
O algoritmo recupera quatro ciclos de rotação de vértices e dois ciclos de faces/fronteira ribbon.

## Limitações
- Esta reconstrução requer uma cellulação fechada e orientada com incidência regular: cada dart orientado ocorre exatamente uma vez nas faces.
- Não trata ainda patches com fronteira não colada.
- Não demonstra que toda cellulação CW arbitrária satisfaz as hipóteses.
- Não resolve a reconstrução de mapas de diagramas de nós nem calcula invariantes.
- A demonstração algébrica da fórmula (sigma=arphi_Falpha) é direta pelas convenções; a implementação é verificada em uma fixture esférica, não em uma classe ampla de superfícies.

## Arquivos
- `scripts/verify_stage583cz3ah7_366_ribbon_reconstruction.py`
- `scripts/tests/test_stage583cz3ah7_366_ribbon_reconstruction.py`
- `.github/workflows/verify-stage583cz3ah7-366.yml`

## CI e correções
A primeira rodada expôs erros nos próprios testes (referência a helper inexistente e fixture de dart duplicado que não formava uma caminhada fechada). Os testes foram corrigidos. A execução `50046029342` concluiu com sucesso, mas naquele commit havia apenas três testes ativos; por isso, foram restaurados três testes negativos adicionais (lado de face ausente, caminhada não fechada e dart orientado duplicado). A homologação final depende da execução que inclui os seis testes.

**Homologação final:** CI `50046182579` concluída com sucesso; 6 testes passaram em 0,17 s. A reconstrução executável e as validações de entrada estão homologadas para o escopo declarado.
