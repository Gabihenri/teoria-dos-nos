# AH.7.721 — matrizes de transição entre referenciais normais adjacentes

**Data:** 22/12/2026  
**Branch:** main

## Objetivo

A AH.720 construiu, em cada segmento, uma base orientada ((d_i,n_i,m_i)) de (mathbb Q^3), em que (d_i) é tangente e (n_i,m_i) geram o plano normal. Esta etapa calcula as matrizes exatas de mudança de coordenadas entre bases de segmentos adjacentes.

## Construção

Seja (B_i) a matriz cujas colunas são (d_i,n_i,m_i). Como
[
det B_i=d_i\cdot(n_i\times m_i)>0,
]
cada (B_i) é invertível e preserva orientação.

A matriz de transição das coordenadas do referencial (i) para o referencial (i+1) é
[
T_{i+1\leftarrow i}=B_{i+1}^{-1}B_i.
]
Todos os elementos são racionais. Seu determinante é
[
det T_{i+1\leftarrow i}
=\frac{\det B_i}{\det B_{i+1}}>0.
]
Portanto, cada transição pertence a (GL^+(3,\mathbb Q)), o grupo das matrizes racionais invertíveis de determinante positivo.

## Implementação

Criados:
- `scripts/audit_normal_frame_transitions.py`
- `scripts/tests/test_normal_frame_transitions.py`

O auditor:
1. reutiliza o certificado dos referenciais AH.720;
2. calcula exatamente (B_{i+1}^{-1}B_i) por produtos vetoriais e escalares;
3. calcula o determinante de cada transição como razão dos determinantes dos referenciais;
4. rejeita referenciais degenerados ou transições que não preservem orientação.

Dois testes cobrem as quatro transições do arco e a rejeição de um arco degenerado. O workflow foi atualizado para incluir os novos arquivos e executar os testes em push e pull request.

## Interpretação

As quatro mudanças de coordenadas são racionais, invertíveis e preservam orientação. Isso fornece dados algébricos explícitos para comparar as bases locais em segmentos adjacentes.

## Limite essencial

A matriz (T_{i+1\leftarrow i}) é uma mudança de coordenadas entre bases de (mathbb R^3); ela não é, por si só, uma rotação do plano normal nem uma identificação geométrica que fixe a tangente. Como os vetores tangentes mudam nos vértices, não se deve interpretar (T) como uma trivialização contínua do fibrado normal ao longo do arco. Ainda faltam uma regra geométrica de colagem das seções transversais, controle de interseções globais, construção de um tubo PL embutido e extensão com fronteira fixa. Não prova isotopia ambiente nem homologa G2.

## CI

CI Verify oriented tangle transcription, execução 51083886491, job 157735837201: 222 testes, OK, success.
