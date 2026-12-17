# Etapa 583-CZ.3-AH.7.390 — interseção de órbitas em um passo de Whitehead

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Objetivo

Investigar se os relatores geométrico e algébrico da AH.7.387 se conectam por uma única automorfia de Whitehead que preserve o comprimento cíclico, admitindo também qualquer permutação assinada dos geradores.

## Método

O verificador `scripts/verify_stage583cz3ah7_390_one_step_whitehead_orbit.py`:
1. recupera os dois relatores originais da AH.7.387;
2. reduz palavras livre e ciclicamente;
3. identifica palavras que diferem por conjugação cíclica ou inversão global;
4. enumera todas as automorfias de Whitehead de tipo II para posto 6: (12\cdot2^{10}=12.288) por relator;
5. enumera todas as permutações assinadas (tipo I): (6!\cdot2^6=46.080) por relator;
6. retém as imagens cujo comprimento cíclico continua 12 e calcula a interseção das classes alcançadas a partir de cada relator.

## Critério de interpretação

Uma interseção não vazia fornece uma conexão de um passo (a ser explicitada por certificados de movimentos). Uma interseção vazia exclui apenas essa conexão direta. Não exclui caminhos com duas ou mais automorfias, nem demonstra que as apresentações não são equivalentes.

## Arquivos

- `scripts/verify_stage583cz3ah7_390_one_step_whitehead_orbit.py`
- `scripts/tests/test_stage583cz3ah7_390_one_step_whitehead_orbit.py`
- `.github/workflows/verify-stage583cz3ah7-390.yml`

## Estado epistemológico

**Computacional:** enumeração finita exata do conjunto de movimentos de um passo no posto 6, desde que a implementação passe pela CI.

**Aberto:** conectividade das órbitas sob sequências de Whitehead/Nielsen; certificado explícito de equivalência; decisão geral de equivalência de apresentações.

Não se interpreta ausência de interseção local como não equivalência global.
