# Exemplo auxiliar de certificado planar RII — 2026-12-17

**Classificação:** fixture sintético de teste do verificador.  
**Não é:** transcrição de G1, realização do bloco residual (Z), nem evidência da Proposição 5.12.

## 1. Objetivo

Separar duas perguntas que não devem ser confundidas:

1. O verificador aceita um certificado combinatório coerente de uma face bigon planar?
2. Os diagramas G1 publicados fornecem dados suficientes para construir tal certificado?

Esta fixture responde apenas à primeira.

## 2. Mapa combinatório

Há dois vértices de cruzamento (A,B), com rotações cíclicas:

[
A=(a_1,a_2,a_3,a_4),qquad
B=(b_1,b_3,b_4,b_2).
]

Os pares de darts são:

[
(a_1,b_1),quad(a_2,b_2),quad(a_3,a_4),quad(b_3,b_4).
]

As duas primeiras arestas formam a fronteira candidata do bigon. As duas últimas são laços locais artificiais que fecham o mapa finito; não devem ser interpretadas como parte de um nó físico ou do bloco (Z).

A atribuição de fios opostos em ambos os cruzamentos é (X,Y,X,Y), com (X) por cima em ambos. Os sinais orientados são (+1) em (A) e (-1) em (B).

## 3. Checagem estrutural

A permutação de faces induzida pela rotação e pelo emparelhamento contém a face de comprimento dois ((a_1,b_2)), cujas arestas são precisamente (a_1-b_1) e (a_2-b_2). A decomposição de faces possui quatro faces. Portanto:

[
V-E+F=2-4+4=2,
]

compatível com uma imersão planar na esfera.

O fixture pode ser executado por:

```bash
python scripts/demo_auxiliary_rii_bigon.py
```

Saída esperada: `synthetic RII bigon certificate: VALID`.

## 4. Limites

Este teste demonstra que o verificador aceita ao menos uma fixture sintética com:
- dois cruzamentos distintos;
- quatro darts por cruzamento;
- duas strands opostas em cada cruzamento;
- dois lados de bigon em strands distintas;
- sinais opostos e mesma strand superior;
- face de comprimento dois e condição de Euler.

Não demonstra que o verificador cobre todos os casos topológicos possíveis, nem que o movimento RII pode ser aplicado a G1. Também não verifica orientação das quatro portas externas nem preservação de fronteira relativa.

## 5. Próximo passo

Construir fixtures negativas (sinal igual, strand superior trocada, bigon não facial e rotação não planar) para testar rejeição adversarial. Em paralelo, continuar a busca por dados geométricos suficientes para uma transcrição fiel de G1. A fixture auxiliar permanece isolada e não preenche os campos ausentes do registro L=3.


## 6. Revisão adversarial da fixture

O script `scripts/demo_auxiliary_rii_bigon.py` agora também testa três alterações inválidas e exige que o verificador as rejeite:

1. **Sinais iguais:** muda o sinal de (B) para (+1), mantendo (A=+1).
2. **Fio superior trocado:** muda o fio superior de (B) de (X) para (Y).
3. **Bigon não facial:** mantém o mapa planar e a característica de Euler (2), mas altera a rotação de (B) para que as duas arestas candidatas não delimitem uma face de comprimento dois.

As três verificações usam `validate_bigon` e procuram a rejeição específica correspondente. Isso testa diretamente que o critério não aceita apenas duas arestas entre os mesmos vértices nem se satisfaz com a planaridade global: a face candidata precisa ser o bigon correto.

A execução do script é uma verificação local reproduzível; não há CI remota configurada/confirmada para este commit. A fixture continua sintética e independente de G1.
