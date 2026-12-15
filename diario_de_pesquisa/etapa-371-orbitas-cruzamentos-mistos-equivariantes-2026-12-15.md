# Etapa 371 — Órbitas de cruzamentos mistos sob a simetria cíclica — 15/12/2026

## Objetivo

Refinar o limite inferior de seis cruzamentos mistos obtido na Etapa 369, descrevendo a estrutura combinatória que seria obrigatória em um diagrama que realizasse a simetria (C_3) também no nível dos cruzamentos.

## 1. Hipótese diagramática

Considere um diagrama regular orientado equipado com uma ação de (C_3) no conjunto de cruzamentos mistos, compatível com
[
A\mapsto A,\qquad L_1\mapsto L_2\mapsto L_3\mapsto L_1,
]
e que preserve os sinais dos cruzamentos.

Esta é uma hipótese adicional de equivariância do diagrama. Não estamos afirmando que a simetria geométrica tridimensional já tenha sido realizada por uma projeção plana regular estritamente equivarianta.

## 2. Órbitas de cruzamentos

Um cruzamento misto entre (A) e (L_i) é enviado a um cruzamento entre (A) e (L_{i+1}). Como os três tipos de pares são distintos, nenhum cruzamento misto pode ser fixado por um elemento não trivial de (C_3).

Como (C_3) tem ordem prima, toda órbita tem exatamente três elementos. Cada órbita contém precisamente:
- um cruzamento entre (A) e (L_1);
- um cruzamento entre (A) e (L_2);
- um cruzamento entre (A) e (L_3).

Se (n) é o número de cruzamentos por par, a equivariância implica que esse número é o mesmo para os três pares. Pela fórmula de ligação e (lk(A,L_i)=1), temos (n\geq2). Portanto,
[
N_{A-L_1}+N_{A-L_2}+N_{A-L_3}=3n\geq6.
]
Em particular, o número total de cruzamentos mistos é divisível por três sob a hipótese de equivariância diagramática.

## 3. Classificação combinatória do caso de igualdade

Se o total for seis, então (n=2): existem exatamente duas órbitas de três cruzamentos.

Para cada par, a soma dos sinais precisa ser
[
\sum_{x\in X(A,L_i)}s(x)=2.
]
Com exatamente dois cruzamentos, ambos têm sinal positivo.

Como a ação preserva os sinais, cada órbita tem sinal constante. Logo, o caso de igualdade tem necessariamente a forma:
- primeira órbita: três cruzamentos positivos, um para cada par;
- segunda órbita: três cruzamentos positivos, um para cada par.

Assim, a condição de igualdade da Etapa 369 ganha uma descrição orbital precisa: **duas órbitas de três cruzamentos, ambas positivas**.

## 4. Limites e cuidado geométrico

O resultado é condicional à existência de uma ação de (C_3) no diagrama que preserve a estrutura de cruzamentos e os sinais. A simetria do enlace em (S^3), por si só, não fornece automaticamente uma projeção plana regular estritamente equivarianta.

Não foram construídos:
- posições dos seis cruzamentos;
- dados por cima/baixo;
- palavras de Gauss para o eixo;
- um diagrama que realize o limite inferior.

Portanto, não afirmamos que seis cruzamentos mistos sejam atingíveis.

## 5. Conclusão

A Etapa 369 provou (N\geq6) para qualquer diagrama regular. A Etapa 371 mostra que, sob equivariância diagramática estrita, (N) deve ser múltiplo de três e o caso mínimo só pode consistir em duas órbitas positivas de tamanho três.

O problema geométrico permanece: construir uma projeção/diagrama que realize esses dados, ou provar que a geometria impede tal realização.

## Reprodutibilidade

- Script: `scripts/borromean_stage371_equivariant_mixed_crossing_orbits.py`
- Certificado: `certificados/borromean_stage371_equivariant_mixed_crossing_orbits.json`
- Workflow: `.github/workflows/borromean-stage371.yml`

**Classificação:** consequência combinatória rigorosa sob hipótese explícita de equivariância diagramática; existência e atingibilidade não demonstradas.

## Verificação CI

A execução [49503350756](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49503350756) terminou com `success`. O script recalculou a ação cíclica nos três tipos de pares, a estrutura das órbitas e a condição combinatória de igualdade; o certificado versionado foi comparado sem diferenças.
