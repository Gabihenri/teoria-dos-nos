# Partição exaustiva dos estados controlados G1 — auditoria textual

**Estado:** combinatória dos sinais verificada; geometria dos movimentos ainda não certificada.

## 1. Universo de estados

A convenção da Proposition 5.12(G1) usa quatro coordenadas de clasp:
\[
(y_0,y'_0,y_{L+1},y'_{L+1})\in\{+,-\}^4.
\]
Há 16 estados possíveis. Os quatro estados bloqueados são aqueles em que cada clasp tem sinais iguais:
\[
[++ ; ++],\quad [++;--],\quad [--; ++],\quad [--;--].
\]
Os outros doze são exatamente os estados listados em G1.

## 2. Partição dos doze estados

Classificando pela relação de sinais dentro de cada clasp:

| Classe | Clasp esquerdo | Clasp direito | Quantidade |
|---|---|---|---:|
| I | sinais opostos | sinais iguais | 4 |
| II | sinais iguais | sinais opostos | 4 |
| III | sinais opostos | sinais opostos | 4 |
| Bloqueados | sinais iguais | sinais iguais | 4 |

As classes I, II e III são disjuntas e cobrem os doze estados controlados. O programa enumera o cubo completo e verifica a partição, sem depender de uma lista digitada de doze estados.

## 3. Verificação computacional

Arquivos:
- scripts/verify_g1_controlled_state_partition.py
- scripts/tests/test_g1_controlled_state_partition.py

**Execução local:** 3/3 testes aprovados. O verificador confirma somente a exaustividade e a classificação textual dos sinais.

## 4. Limite da conclusão

A partição não mostra que qualquer um dos estados se reduz por RII/R1, não identifica bigons, não determina crossing rotation systems e não prova preservação da fronteira. Essas afirmações geométricas são precisamente o conteúdo que ainda precisa de certificados independentes.

A contribuição desta etapa é reduzir a tarefa: qualquer reconstrução geométrica de G1 deve cobrir exatamente as doze entradas controladas, em três classes de quatro, deixando os quatro estados bloqueados fora da alegação G1.
