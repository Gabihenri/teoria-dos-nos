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


## Resultado computacional e certificado explícito

A execução encontrou **7 classes cíclicas comuns** entre os conjuntos de imagens de um passo. Para cada relator foram enumerados 12.288 movimentos de tipo II e 46.080 permutações assinadas de tipo I. O número de classes distintas alcançadas foi 46.129 a partir do relator geométrico e 7.728 a partir do relator algébrico.

Um certificado testemunha (letras inteiras representam os seis geradores (x_1,\ldots,x_6)):

- Relator geométrico, movimento de tipo II: multiplicador (a=x_2), subconjunto (A=\{x_{-5},x_{-4},x_1,x_2\}), imagem cíclica `[-1,-2,5,-6,-5,4,-3,2,3,6,1,-4]`.
- Relator algébrico, movimento de tipo I: permutação `[2,4,6,1,5,3]), sinais `[+1,-1,-1,-1,-1,+1]), imagem `[-2,5,-6,-5,4,-3,2,3,6,1,-4,-1]`.
- Ambas as imagens pertencem à mesma classe cíclica canônica `[-6,-5,4,-3,2,3,6,1,-4,-1,-2,5]`.

Assim, cada relator alcança a mesma classe por um único movimento que preserva comprimento. Invertendo o movimento aplicado ao relator algébrico, obtemos um caminho de dois movimentos entre as classes dos relatores. A saída do verificador guarda os sete certificados completos em `two_move_witnesses`.

## Correção da primeira execução

A primeira CI falhou porque o teste esperava zero interseções, uma hipótese exploratória que foi refutada pelo próprio verificador: havia sete. O teste foi corrigido para exigir as sete testemunhas e conferir, em cada uma, que as duas imagens têm exatamente a mesma classe cíclica. A CI subsequente passou.

## Conclusão e limites

**Demonstrado computacionalmente para estas duas palavras:** existe uma conexão de dois movimentos (tipo II de um lado e tipo I do outro, usando a inversa do segundo) entre as classes de conjugação cíclica/inversão dos relatores. Portanto, a discrepância lexical AH.7.387 não representa obstáculo à equivalência das apresentações.

**Não alegado:** uma sequência textual única já simplificada em geradores originais; equivalência para quaisquer apresentações; um algoritmo geral de decisão. O certificado de duas imagens e a relação de classe cíclica são explícitos e reprodutíveis.

CI final com cinco testes: [50057004112](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50057004112).
