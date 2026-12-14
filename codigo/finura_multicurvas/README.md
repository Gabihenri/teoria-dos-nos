# Teste combinatório de finura de multicurvas

Implementação exata das definições combinatórias de linhas, função de graduação e finura de Kotelskiy–Watson–Zibrowius, *Thin Links and Conway Spheres*, §§2.1–2.2.

## Requisitos

Python 3.10 ou superior. Apenas biblioteca padrão.

## Executar testes

```bash
python -m unittest discover -s codigo/finura_multicurvas -v
```

## Convenções

- Inclinação: string racional, por exemplo 3/5; use inf para 1/0.
- grading: graduação inteira; no caso Z/2, é reduzida módulo 2.
- epsilon=0: linha racional; epsilon=1: linha especial.
- Normalização: inclinação-base 0, levantamento angular-base 0.
- A ordem cíclica é calculada exatamente, sem ponto flutuante.

## Escopo e limites

O código implementa a função g, a condição de G-finura e testes de pertinência a Theta_G(C) para inclinações candidatas fornecidas. Não reconstrói os dados geométricos de uma multicurva a partir de um diagrama, não calcula sistemas locais e não determina graduações absolutas ausentes.

A função theta_on_candidates testa uma lista finita fornecida pelo usuário; ela não enumera todos os racionais de Theta_G(C). A classificação global do espaço de preenchimento deve ser feita com os Lemas 2.6–2.8 e o Teorema 2.9, incluindo os casos especiais de suporte unitário e de dois slopes.

A implementação trata line sets (conjuntos após normalização), não multiconjuntos geométricos com multiplicidades. A extensão a multiconjuntos exige preservar as multiplicidades quando se passa da geometria das curvas para os dados algébricos.

## Complete Theta profile

The theta_profile function determines Theta_G(C) as a finite cyclic profile: membership at every support slope and at one exact rational sample in every open gap. For singleton support it applies Lemma 2.6. Equivalent rational slopes are canonicalized, and no floating-point arithmetic is used.
