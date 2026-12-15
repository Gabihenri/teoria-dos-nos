# Etapa 333 — Triangulação equivariante pelo teorema de Illman — 15/12/2026

## Objetivo

Determinar se a simetria geométrica de ordem três da Etapa 332 pode ser representada simplicialmente em alguma triangulação do núcleo compacto, mesmo que não seja simplicial na triangulação atual de oito tetraedros.

## Ação suave de \(C_3\)

A Etapa 332 construiu o automorfismo de ordem três \(\sigma\) e, por Mostow–Prasad, a isometria correspondente. Essa isometria permuta ciclicamente as três cúspides do complemento Borromeano.

Escolha um bairro horosférico em uma das cúspides e tome sua órbita sob \(C_3\). Os três bairros são disjuntos e sua união é invariante. Removendo seus interiores, obtemos um núcleo compacto suave de dimensão três, com três toros de fronteira, preservado pela ação de \(C_3\).

## Teorema de Illman

Illman demonstrou que uma ação suave de um grupo finito sobre uma variedade suave, com ou sem bordo, admite uma triangulação equivariante; o bordo pode ser escolhido como subcomplexo. Referências:
- S. Illman, *Smooth equivariant triangulations of G-manifolds for a finite group*, Mathematische Annalen 233 (1978), 199–220.
- S. Illman, *The Equivariant Triangulation Theorem for Actions of Compact Lie Groups*, Mathematische Annalen 262 (1983), 487–502.

Aplicando o teorema ao núcleo compacto e à ação suave de \(C_3\), concluímos que existe uma triangulação finita na qual a isometria de ordem três age simplicialmente e permuta os três subcomplexos de fronteira.

## Resultado

A CI [49487388773](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49487388773) concluiu com sucesso.

Certificado: `certificados/borromean_stage333_equivariant_triangulation_existence.json`.
Verificador: `scripts/borromean_stage333_equivariant_triangulation_existence.py`.

## Comparação com a triangulação atual

A triangulação atual tem oito tetraedros e links de cúspide com 4, 4 e 24 triângulos. A enumeração exaustiva da Etapa 297 mostra que todos os seus oito automorfismos combinatórios fixam a cúspide de 24 triângulos. Portanto, a simetria de ordem três não é simplicial nesse complexo específico.

O teorema de Illman garante que isso é uma limitação da triangulação escolhida, não uma obstrução à existência de uma triangulação equivariante.

## Conclusão e limite

**Demonstrado:** existe uma triangulação finita do núcleo compacto na qual a ação \(C_3\) é simplicial e permuta os três toros de fronteira.

**Ainda não construído:** o teorema é existencial. Não fornece o número de tetraedros, as colagens de faces ou uma sequência de movimentos de Pachner a partir do complexo atual.

## Próxima etapa

Etapa 334: procurar uma construção efetiva da triangulação equivariante. Uma estratégia é obter uma triangulação do quociente orbifold pelo grupo \(C_3\), incluindo o locus fixo, e levantar essa triangulação ao núcleo compacto; outra é construir uma sequência de movimentos de Pachner entre a triangulação atual e uma triangulação equivariante. A primeira opção pode ser mais econômica, mas exige identificar o eixo fixo da isometria.
