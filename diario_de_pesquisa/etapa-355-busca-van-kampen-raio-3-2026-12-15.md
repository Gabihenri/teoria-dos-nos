# Etapa 355 — Busca de Van Kampen com raio de conjugação 3 — 15/12/2026

## Objetivo

Continuar a decisão da norma do levantamento por comutador da Etapa 353. A Etapa 354 esgotou produtos de até três conjugados, mas limitou o comprimento dos conjugadores a 2. Nesta etapa aumentamos o raio dos conjugadores para 3 e verificamos exaustivamente produtos de um ou dois conjugados assinados dos oito relatores de Schreier.

## Universo finito

Com nove geradores e inversos, o número de palavras reduzidas de comprimento no máximo 3 é

`1 + 18 + 18*17 + 18*17*17 = 5203`.

Para cada um dos oito relatores, consideramos os dois sinais, produzindo 83.248 conjugados assinados antes de deduplicação. O script testa a norma-alvo diretamente e procura todas as decomposições em dois fatores por associação inversa e consulta ao conjunto de fatores.

## Interpretação

A busca é exaustiva para conjugadores de comprimento até 3 e produtos de até dois fatores. Não testa produtos de três ou mais fatores nesse raio. A ausência de certificado não demonstra não trivialidade da norma em K. A pergunta sobre o levantamento do cociclo não trivial de A5 permanece aberta.

## Reprodução

- Script: `scripts/borromean_stage355_radius3_van_kampen_search.py`
- Certificado: `certificados/borromean_stage355_radius3_van_kampen_search.json`
- Entradas: certificados das Etapas 342 e 353.
- Execução integrada ao workflow Python.

**Classificação:** busca negativa finita com raio de conjugação ampliado; sem decisão do problema de palavras global.
