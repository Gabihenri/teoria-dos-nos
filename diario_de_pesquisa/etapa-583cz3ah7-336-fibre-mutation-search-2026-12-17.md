# Etapa 583-CZ.3-AH.7.336 — busca exaustiva local pela fibra superior de cardinalidade dez

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos` — branch `main`  
**Base:** AH.7.335; testemunha de sete rótulos com fibra superior de cardinalidade nove.

## 1. Pergunta

É possível alterar ligeiramente a família AH.7.335 e preservar simultaneamente:
- a fibra inferior exata ({7,15});
- a fatia externa única (J=48);
- os sete vértices essenciais e os sete rótulos residuais não vazios;
- a conectividade da componente essencial;
- a conectividade do grafo de sobreposição dos geradores e uma interseção de tamanho pelo menos dois;

mas fazer a fibra superior de (Z=511) passar de nove para dez representantes?

## 2. Modelo de perturbação

A família base, em máscaras de dez bits, é:
[
(9,18,36,7,216,360,512,513,514,516).
]
As seis primeiras coordenadas correspondem aos seis geradores que participam da estrutura interna e da fatia externa. Mantêm-se fixos (B_7,B_8,B_9,B_{10}).

Uma mutação elementar alterna a incidência de um elemento em um dos seis primeiros geradores. Há (6	imes10=60) posições de incidência. Enumeramos todas as combinações de zero, uma, duas ou três mutações distintas:
[
sum_{r=0}^{3}inom{60}{r}
=1+60+1770+34220
=36051.
]

Para cada família candidata, o verificador recalcula as 1024 uniões de subconjuntos e testa as condições da pergunta, incluindo a fibra superior integral.

## 3. Resultado exato

Foram examinadas 36.051 famílias candidatas. Apenas 26 preservaram todas as condições estruturais especificadas:
- raio 0: 1 família;
- raio 1: 2 famílias;
- raio 2: 13 famílias;
- raio 3: 10 famílias.

**Todas as 26 famílias sobreviventes têm fibra superior de cardinalidade nove. Nenhuma tem cardinalidade dez.**

A distribuição exata entre as famílias sobreviventes é:
[
#{G:	ext{condições preservadas e }|Phi^{-1}(Z)|=9}=26,
]
[
#{G:	ext{condições preservadas e }|Phi^{-1}(Z)|=10}=0.
]

## 4. Interpretação e limite lógico

Este é um resultado negativo exato para uma vizinhança combinatória precisamente definida: até três alterações individuais de incidência nos seis primeiros geradores, mantendo os quatro últimos fixos.

Não é uma prova de que a fibra superior de cardinalidade dez seja impossível. A busca não cobre:
- quatro ou mais alterações de incidência;
- alterações nos geradores externos (B_7,ldots,B_{10});
- outras escolhas de (I), (J), universo ou conjunto redundante;
- famílias não obtidas por perturbações locais da AH.7.335.

O próximo passo matemático é identificar uma condição estrutural que force ou impeça a décima representação de (Z), em vez de apenas aumentar o raio da busca.

## 5. Verificação

Arquivos:
- `scripts/verify_stage583cz3ah7_336_fibre_mutation_search.py`
- `scripts/tests/test_stage583cz3ah7_336_fibre_mutation_search.py`
- `.github/workflows/verify-stage583cz3ah7-336.yml`

O verificador é determinístico e não usa aleatoriedade. A homologação CI confirma a enumeração e os invariantes codificados, não uma impossibilidade global.

## 6. CI e homologação

A execução GitHub Actions [50037162700](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50037162700) concluiu com sucesso: a enumeração exaustiva e os testes automatizados passaram.

**AH.7.336 homologada pela CI**, no escopo estrito da vizinhança de incidência até raio três definida nesta etapa. A CI não transforma a ausência local em impossibilidade geral.
