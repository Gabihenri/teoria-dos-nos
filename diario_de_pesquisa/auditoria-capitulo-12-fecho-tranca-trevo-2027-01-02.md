# Auditoria do Capítulo 12 — fecho da trança positiva do trevo

**Data:** 02/01/2027  
**Fonte:** `docs/pesquisa/12-fecho-tranca-superficie-seifert-trevo.md`  
**Classificação:** CORRIGIR ANTES DA LIBERAÇÃO EDITORIAL. O argumento diagramático é coerente; verificação bibliográfica e compilação pendentes.

## 1. Trança e fecho

A palavra `sigma_1^3` em (B_2) tem permutação de extremidades ((1 2)^3=(1 2)), com um ciclo. Logo, seu fecho tem uma componente. Pelo resultado clássico para fechos de tranças toroidais, o fecho de (sigma_1^3) é (T(2,3)), o trevo, com a convenção positiva adotada.

## 2. Algoritmo de Seifert

A suavização orientada do diagrama de (sigma_1^3) produz dois círculos de Seifert; os três cruzamentos positivos são restaurados por três bandas orientadas. A superfície é conexa e orientável, com retração celular em dois discos e três bandas:
[
\chi=2-3=-1.
]
A fronteira tem uma componente, portanto:
[
-1=2-2g-1\quad\Longrightarrow\quad g=1.
]
A identificação da fronteira com o trevo vem da construção diagramática clássica, não da contagem de gênero isolada.

## 3. Verificador

O script `simulacoes/certificado_trevo_tranca.py` compõe três vezes a transposição, calcula os ciclos, confirma três cruzamentos positivos e verifica os dados de Euler. O próprio código declara que não constrói uma malha espacial nem certifica isotopia por coordenadas. O verificador confirma a aritmética discreta codificada; não substitui a referência matemática que identifica o fecho como (T(2,3)).

## 4. Limites preservados

A triangulação abstrata do Capítulo 11 não foi convertida em uma malha PL coordenada em (mathbb R^3). Também não há certificado computacional de não-interseção de simplices, projeção genérica ou dados over/under para uma curva coordenada. A fonte distingue corretamente esses problemas e mantém a realização espacial coordenada em investigação.

## 5. Decisão

Conversão LaTeX de trabalho autorizada com os limites acima. A revisão bibliográfica das afirmações sobre tranças toroidais e algoritmo de Seifert, a compilação e a inspeção visual permanecem pendentes. Não há alegação de originalidade ou prioridade.
