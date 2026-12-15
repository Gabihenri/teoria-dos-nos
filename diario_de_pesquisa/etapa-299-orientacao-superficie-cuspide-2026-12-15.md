# Etapa 299 — Orientação da ação na superfície da cúspide — 15/12/2026

## Objetivo
Distinguir a ação em homologia periférica da orientação geométrica/combinatória da superfície toroidal de 24 triângulos. Em particular, verificar se as matrizes -I encontradas na Etapa 297 correspondem a reversão da orientação da superfície.

## Dados e método
A superfície periférica tem 24 triângulos, 36 arestas e 12 vértices, com característica de Euler 0. O módulo scripts/borromean_strand_cusp_edge_orbits.py propaga sinais de orientação das faces, impondo que dois triângulos adjacentes induzam orientações opostas na aresta comum. A atribuição coerente resultante é usada como orientação global da superfície.

O novo verificador scripts/borromean_semisimplicial_cusp_orientation.py:
1. enumera os oito automorfismos já certificados;
2. transporta os 12 vértices globais da cúspide;
3. induz a permutação dos 24 triângulos;
4. calcula, em cada triângulo, a paridade da permutação dos três vértices, corrigida pelos sinais de orientação dos triângulos de origem e destino;
5. verifica se o sinal local é constante e compara esse grau com o determinante da matriz induzida em H1.

## Resultado
Os oito automorfismos permutam bijetivamente os 24 triângulos. Para todos eles, o grau de orientação superficial é +1:
[
deg(f|_{T^2})=+1.
]
Não há automorfismo combinatório desta triangulação que reverta a orientação da superfície da cúspide.

O determinante das duas matrizes possíveis na base ordenada (mu_s,lambda_s) é +1:
[
det(I_2)=1,qquad det(-I_2)=1.
]
A verificação local confirma que esses determinantes coincidem com o grau superficial para cada automorfismo.

## Interpretação matemática
A ação -I troca simultaneamente:
[
mu_slongmapsto-mu_s,qquad
lambda_slongmapsto-lambda_s.
]
Isso inverte cada um dos dois vetores da base de homologia, mas não inverte a orientação do toro: em dimensão dois, duas reversões de sinal produzem determinante positivo.

Portanto, não se deve chamar esses automorfismos de reversores da orientação da cúspide. Eles preservam a orientação superficial e podem, ainda assim, agir por -I em H1.

## Limites
- O resultado é sobre a ação simplicial induzida na superfície periférica orientada do complexo especificado.
- Não prova que todos os automorfismos sejam realizados por isometrias hiperbólicas.
- Não constrói isotopia marcada para o diagrama de Meilhan nem identifica mu_s com algum m_i.
- A orientação global aqui é a orientação coerente da triangulação periférica, não uma orientação escolhida a partir da figura projetada do enlace.

## Auditoria e CI
Saída do verificador: 24 triângulos; 8 automorfismos; conjunto de graus [1]; zero automorfismos reversores; determinante de H1 igual ao grau local em todos os casos. Workflow 49472963248: success.

## Arquivos
- Verificador: scripts/borromean_semisimplicial_cusp_orientation.py
- Certificado: certificados/borromean_semisimplicial_cusp_orientation_stage299.json
- Workflow: .github/workflows/python-tests.yml

## Próxima etapa
Etapa 300: refinar a análise de orientação em nível de cadeias: comparar a ação de cada gerador diedral r e s sobre os 24 triângulos orientados, os 36 lados orientados e os ciclos representativos mu_s, lambda_s. O objetivo é produzir uma descrição geométrica/celular explícita dos geradores, sem inferir realização hiperbólica ou marcação Wirtinger.
