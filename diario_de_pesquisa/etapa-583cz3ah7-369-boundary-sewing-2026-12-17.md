# Etapa 583-CZ.3-AH.7.369 — costura reversora em nível de permutações de fronteira

**Data:** 17/12/2026  
**Branch:** `research/ah7-369-boundary-sewing`.

## Objetivo

Refinar o certificado abstrato de correspondência de fronteiras da AH.7.368. A costura deve ser compatível com as permutações efetivas `phi = sigma o alpha` dos patches ribbon da AH.7.367, e não apenas com listas arbitrárias de rótulos.

## Condição combinatória

Sejam ciclos orientados de fronteira
[
A=(a_0,ldots,a_{n-1}),qquad B=(b_0,ldots,b_{n-1}),
]
com
[
phi_A(a_i)=a_{i+1},qquad phi_B(b_j)=b_{j+1}
]
(indices módulo (n)). Para um deslocamento (k), define-se
[
	au(a_i)=b_{k-i}.
]
Então a costura reversora satisfaz
[
oxed{	aucircphi_A=phi_B^{-1}circ	au.}
]
A igualdade é verificada dart a dart. Ela expressa que avançar na fronteira A corresponde a recuar na fronteira B.

## Robustez de representação

O início de um ciclo é arbitrário. Por isso, a rotina aceita qualquer rotação cíclica de um ciclo de fronteira efetivo, mas não aceita sua reversão como se fosse a mesma orientação. A seleção também exige que os ciclos pertençam às permutações de fronteira dos patches fornecidos.

## Escopo e limites

- Certifica a bijeção reversora e a anti-equivariância entre as permutações de fronteira.
- Testa todos os deslocamentos cíclicos em fixtures e uma fronteira proveniente do modelo ribbon AH.7.367.
- Não identifica nem quocienta os darts internos dos dois patches.
- Não constrói as permutações quocientes ((alpha,sigma)), nem recalcula os ciclos de fronteira do patch costurado.
- Não é, portanto, ainda um algoritmo de colagem ribbon completo, nem uma prova geométrica sobre os diagramas Carmi–Cohen.

## Arquivos

- `scripts/verify_stage583cz3ah7_369_boundary_sewing.py`
- `scripts/tests/test_stage583cz3ah7_369_boundary_sewing.py`
- `.github/workflows/verify-stage583cz3ah7-369.yml`

## Próxima obrigação

Construir o quociente efetivo dos dados de rotação e emparelhamento (ou uma cellulação equivalente com incidências explícitas), provar que a superfície resultante é a colagem topológica pretendida e recalcular seus ciclos de fronteira. A AH.7.369 é um certificado de compatibilidade da costura, não resolve essa obrigação.

**Estado:** submetida à CI; homologação depende da execução.
