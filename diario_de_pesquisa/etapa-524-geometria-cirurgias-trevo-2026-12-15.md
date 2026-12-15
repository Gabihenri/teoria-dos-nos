# Etapa 524 — geometrias de Thurston das cirurgias no trevo — 15/12/2026

## Objetivo

Combinar a característica de Euler orbifold da base e o número racional de Euler da fibragem para determinar a geometria de Thurston da variedade fechada obtida por cirurgia de Dehn no nó trevo.

## Dados estabelecidos

Na base meridiano-longitude ((\mu,\lambda)), a fibra regular tem classe
[
[f]=6[\mu]+[\lambda].
]
Para uma inclinação primitiva (alpha=p\mu+q\lambda),
[
\Delta=|p-6q|.
]
Se (Delta>0), a base da fibragem preenchida é (S^2(2,3,\Delta)), omitindo o ponto cônico de ordem 1 quando (Delta=1), e
[
\chi_{\mathrm{orb}}=\frac1\Delta-\frac16.
]
A etapa 523 obteve, na convenção adotada,
[
|e|=\frac{|p|}{6\Delta}
]
para (p\ne0), e (e=0) para a cirurgia longitudinal (p=0).

## Critério geométrico

Para uma variedade fechada, orientável e Seifert-fibrada, a geometria total é determinada pelo sinal de (\chi_{\mathrm{orb}}) e pelo anulamento do número racional de Euler:
- base esférica e (e\ne0): geometria (S^3);
- base euclidiana e (e\ne0): geometria Nil;
- base euclidiana e (e=0): geometria (E^3);
- base hiperbólica e (e\ne0): geometria (\widetilde{SL_2\mathbb R}).

Em geral também existem os casos (S^2\times\mathbb R) (base esférica e (e=0)) e (H^2\times\mathbb R) (base hiperbólica e (e=0)). Eles não ocorrem nesta família de preenchimentos: (e=0) força (p=0), e a primitividade de ((p,q)) força (q=\pm1), dando (Delta=6) e base euclidiana.

## Classificação das inclinações

| Condição | Base orbifold | Número de Euler | Geometria total |
|---|---|---|---|
| (1\le\Delta\le5) | Esférica | (e\ne0) | (S^3) |
| (Delta=6, p\ne0) | Euclidiana | (e\ne0) | Nil |
| (Delta=6, p=0) | Euclidiana | (e=0) | (E^3) |
| (Delta\ge7) | Hiperbólica | (e\ne0) | (\widetilde{SL_2\mathbb R}) |
| (Delta=0) | Preenchimento paralelo à fibra | Não se aplica | Caso separado |

A cirurgia longitudinal ((p,q)=(0,1)) é, portanto, a única inclinação primitiva desta família que produz a geometria euclidiana. As inclinações com (Delta=6) e (p\ne0) produzem Nil.

## Exemplos verificados

| Inclinação ((p,q)) | (Delta) | Geometria |
|---|---:|---|
| ((1,0)) | 1 | (S^3) |
| ((1,1)) | 5 | (S^3) |
| ((12,1)) | 6 | Nil |
| ((0,1)) | 6 | (E^3) |
| ((5,2)) | 7 | (\widetilde{SL_2\mathbb R}) |
| ((7,1)) | 1 | (S^3) |

A classificação (S^3) significa que a variedade admite geometria esférica; não significa que seja necessariamente homeomorfa à esfera (S^3). Em geral, são espaços esféricos com grupo fundamental finito.

## Caso excluído: cirurgia pela fibra

Se (Delta=0), a inclinação primitiva é ((6,1)) ou seu oposto. O preenchimento mata a fibra regular e não está coberto pela extensão usual com uma fibra excepcional de multiplicidade positiva. A etapa não classifica esse caso.

## Verificador

`scripts/trefoil_thurston_geometry_stage524.py` verifica a classificação nos regimes de (Delta), exemplos explícitos e uma varredura finita de inclinações primitivas. Os testes são auxiliares; o resultado geral segue do critério geométrico para variedades fechadas orientáveis de Seifert e dos invariantes estabelecidos nas etapas anteriores.

## Referências

- Y. Ni e X. Zhang, *Dehn Surgery on Knots in S³ Producing Nil Seifert Fibered Spaces*, Annals of Mathematics Studies 205 (2020). O artigo resume a tabela geométrica de variedades de Seifert e discute a cirurgia zero no trevo como caso euclidiano.
- P. Orlik, *Seifert Manifolds*, para invariantes de Seifert e número racional de Euler.
- D. Rolfsen, *Knots and Links*, para cirurgias de Dehn e exteriores de nós.

A tabela geométrica também é apresentada explicitamente na introdução de Ni–Zhang. A referência e as convenções devem ser verificadas na edição consultada antes de citação paginada. Não há alegação de originalidade.

## Homologação

Aguardar CI.
