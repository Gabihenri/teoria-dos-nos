# Etapa 431 — aplicações integrais da fronteira em H1 do núcleo — 15/12/2026

## Objetivo

Construir as aplicações induzidas (H_1(T_i;\mathbb Z)\to H_1(M;\mathbb Z)) em nível de apresentações integrais, usando o resultado (H_1(M;\mathbb Z)\cong\mathbb Z^3) certificado na Etapa 430.

## Método

A matriz integral de relações do núcleo tem 673 coordenadas de ciclos fundamentais e 1248 relações. O núcleo racional à esquerda da matriz de relações tem dimensão três. O verificador limpa denominadores, calcula a rede imagem em (mathbb Z^3) por forma normal de Hermite e obtém coordenadas integrais para o quociente. A primitividade da rede de relações, necessária para identificar esse quociente com (mathbb Z^3), foi estabelecida pela forma de Smith da Etapa 430.

Para cada componente da fronteira, o programa constrói uma árvore geradora, os ciclos fundamentais associados às cordas e todas as relações provenientes das faces triangulares. Inclui cada ciclo no complexo do núcleo e aplica as coordenadas integrais globais. Verifica que todas as relações da fonte são anuladas exatamente.

## Resultado a ser certificado

O certificado será escrito pelo verificador somente se:
- a homologia da fonte de cada toro tiver posto dois;
- todas as relações triangulares forem enviadas a zero;
- a imagem integral de cada aplicação tiver posto um;
- a forma de Hermite produzir um gerador exato da rede imagem.

O resultado será uma apresentação integral completa da aplicação, com geradores e relações da fonte, e não ainda uma matriz (3\times2) em uma base periférica escolhida.

## Limites

Ainda não são fornecidos geradores primitivos dos núcleos em coordenadas de ciclos geométricos, nem bases meridiano-longitude. A base de (H_1(M;\mathbb Z)) será algorítmica, não identificada com a base de meridianos de Wirtinger. Também não há correspondência geométrica estabelecida entre os três componentes combinatórios da fronteira e os rótulos cuspais.

## Arquivos

- Verificador: `scripts/borromean_stage431_integral_boundary_h1_maps.py`.
- Certificado: `certificados/borromean_stage431_integral_boundary_h1_maps.json`.
- Workflow: `.github/workflows/borromean-stage431.yml`.

**Classificação:** cálculo integral exato das aplicações em nível de apresentações, condicionado à execução do verificador.
