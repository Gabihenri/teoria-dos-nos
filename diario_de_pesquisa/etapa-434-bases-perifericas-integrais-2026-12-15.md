# Etapa 434 — bases periféricas integrais em cada toro — 15/12/2026

## Objetivo

Usar os mapas integrais das Etapas 431–433 e os geradores primitivos da Etapa 432 para provar que, em cada toro de fronteira, a direção meridiana e o núcleo longitudinal formam uma base integral de (H_1(T_i;\mathbb Z)).

## Argumento

Para cada toro, a Etapa 431 fornece a aplicação em uma apresentação integral completa. A linha inteira (k_i\colon\mathbb Z^{n_i}\to\mathbb Z) que descreve a imagem meridiana é primitiva: (gcd(k_i)=1). A Etapa 432 fornece um gerador primitivo (x_i) do núcleo no quociente pela rede de relações das faces, e verifica que essa rede é saturada; também (H_1(T_i;\mathbb Z)\cong\mathbb Z^2).

Pelo algoritmo de Bézout, construímos (z_i\in\mathbb Z^{n_i}) com
[
k_i z_i=1.
]
Logo, a classe de (z_i) mapeia ao gerador escolhido da imagem meridiana, enquanto (x_i) gera o núcleo. A sequência exata
[
0\longrightarrow\mathbb Z[x_i]\longrightarrow H_1(T_i;\mathbb Z)
\xrightarrow{k_i}\mathbb Z\longrightarrow0
]
cinde. Portanto, ([z_i],[x_i]) formam uma base integral de (H_1(T_i;\mathbb Z)).

Em um toro orientado, duas classes que formam uma base integral têm interseção algébrica (+1) ou (-1). O sinal depende da orientação de superfície, que ainda não foi transportada ao modelo.

## Resultado

Aguardando execução do verificador Stage 434. Nenhuma afirmação de igualdade de palavras periféricas não abelianas é feita nesta etapa.

## Arquivos

- Verificador: `scripts/borromean_stage434_integral_peripheral_bases.py`.
- Certificado: `certificados/borromean_stage434_integral_peripheral_bases.json`.
- Workflow: `.github/workflows/borromean-stage434.yml`.

**Classificação inicial:** prova algébrica da base meridiano–núcleo longitudinal, com sinal de interseção pendente.
