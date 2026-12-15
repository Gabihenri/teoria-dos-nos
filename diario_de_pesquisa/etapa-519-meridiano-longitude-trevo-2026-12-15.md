# Etapa 519 — meridiano e longitude do nó trevo — 15/12/2026

## Objetivo

Relacionar a fibragem de Seifert do complemento do trevo ao sistema periférico da fronteira do exterior: meridiano e longitude preferida.

## Grupo e abelianização

Partimos de
[
G=\langle a,b\mid a^2=b^3\rangle,
\qquad h=a^2=b^3.
]
Na abelianização, a relação dá (2[a]=3[b]). Escolhendo o gerador (t) de (H_1(E;\mathbb Z)\cong\mathbb Z), temos
[
[a]=3t,\qquad [b]=2t,\qquad [h]=6t.
]

Uma palavra com classe homológica (t) é
[
\mu=ab^{-1},\qquad [\mu]=3t-2t=t.
]
Ela é tomada como representante meridiano, sob a convenção de geradores e orientação adotada nesta apresentação. A identificação geométrica do representante deve ser comparada com a escolha explícita de meridiano no diagrama periférico antes de fixar sinais.

## Longitude preferida

A fibra regular (h) é central. Definimos a palavra
[
\lambda=h\mu^{-6}.
]
Sua classe na homologia é
[
[\lambda]=[h]-6[\mu]=6t-6t=0.
]
Além disso, como (h) é central, (lambda) comuta com (mu). Assim, as palavras (mu,lambda) satisfazem as condições algébricas esperadas para o par periférico meridiano-longitude: comutam e a longitude é nula na homologia.

A relação pode ser reescrita como
[
h=\mu^6\lambda.
]
Portanto, a fibra regular tem inclinação periférica correspondente a seis meridianos e uma longitude, com sinais dependentes das convenções de orientação.

## Cautela sobre a identificação periférica

O teste algébrico de homologia e centralidade não substitui uma demonstração topológica de que a curva escolhida é exatamente o meridiano geométrico nem uma identificação via diagrama de Wirtinger ou mapa de inclusão da fronteira. A normalização de sinal da longitude depende da orientação do nó e da orientação da fronteira. O resultado desta etapa é uma descrição algébrica consistente, com essa identificação geométrica registrada como verificação necessária.

## Verificador

`scripts/trefoil_peripheral_stage519.py` confere a abelianização, a classe nula da longitude e a consequência da centralidade da fibra para a comutação periférica.

## Bibliografia preliminar

- D. Rolfsen, *Knots and Links*, grupos e sistemas periféricos de nós toroidais.
- W. B. R. Lickorish, *An Introduction to Knot Theory*, grupo, meridiano e longitude.

Referências preliminares; páginas e convenções devem ser verificadas antes de citação formal. Não há alegação de originalidade.

## Homologação

Aguardar CI.
