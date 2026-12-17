# Etapa 583-CZ.3-AH.7.399 — compressão global da apresentação dos quatro pares de calças

**Data:** 17/12/2026  
**Branch:** `main`  
**Base:** AH.386, AH.394, AH.398

## Objetivo

Compor os quatro grupos locais de pares de calças, cada um isomorfo a (F_2), pelas cinco identificações de fronteira do grafo de colagem. Preservar as duas letras estáveis associadas aos dois ciclos independentes do grafo.

## Construção

Foi usada a mesma escolha canônica de árvore do grafo e as mesmas árvores locais padrão empregadas na certificação AH.394. Isso permite comparar a apresentação comprimida diretamente com o isomorfismo completo de 118 geradores já certificado nessa etapa.

Cada uma das quatro apresentações locais, inicialmente com 29 geradores e 27 relatores, foi reduzida por eliminações unitárias de Tietze a (F_2). A projeção local foi aplicada às cinco relações de identificação de fronteira da apresentação do grafo de espaços.

Resultado da compressão:
- 4 grupos de vértice (F_2);
- 8 geradores locais mínimos;
- 2 letras estáveis (t_1,t_2);
- 5 relatores de identificação, um para cada colagem.

A apresentação global comprimida tem, portanto, 10 geradores e 5 relatores.

## Apresentação comprimida explícita

Na ordem
[
(p_{0,1},p_{0,2},p_{1,1},p_{1,2},
p_{2,1},p_{2,2},p_{3,1},p_{3,2},t_1,t_2),
]
os cinco relatores, como palavras de inteiros com sinal, são:

[
egin{aligned}
r_0&=p_{0,1}^{-1}p_{1,1},\
r_1&=t_1p_{1,2}^{-1}t_1^{-1}p_{2,1},\
r_2&=p_{2,2}^{-1}p_{0,2},\
r_3&=p_{0,1}p_{0,2}^{-1}p_{3,1},\
r_4&=t_2p_{1,1}p_{1,2}^{-1}t_2^{-1}p_{3,2}.
end{aligned}
]

A forma escrita acima é a tradução da lista assinada verificada pelo script; a convenção é a mesma de AH.385 para as relações de colagem, incluindo a conjugação pelas letras estáveis nas duas arestas fora da árvore maximal.

## Mapa geométrico para a base celular global

O verificador transportou os dez geradores para a base celular (x_1,ldots,x_5) do quociente:

[
egin{array}{c|l}
p_{0,1}&x_1\
p_{0,2}&x_2\
p_{1,1}&x_1\
p_{1,2}&x_3\
p_{2,1}&x_4^{-1}x_3x_4\
p_{2,2}&x_2\
p_{3,1}&x_2x_1^{-1}\
p_{3,2}&x_5x_3x_1^{-1}x_5^{-1}\
t_1&x_4^{-1}\
t_2&x_5
end{array}
]

As cinco relações comprimidas foram verificadas como palavras triviais em (F_5). Além disso, o grafo de Stallings dobrado das imagens dos dez geradores é a rosa completa de posto 5. Em particular, as imagens geram todo o grupo celular (F_5).

## Conclusão algébrica

As quatro reduções locais por Tietze transformam a apresentação completa de AH.394 na apresentação comprimida de 10 geradores e 5 relatores, sem alterar o grupo apresentado. AH.394 fornece o certificado explícito de isomorfismo bilateral entre a apresentação completa e o grupo celular (F_5). A compressão preserva essa equivalência de Tietze.

Assim, para o grafo fixo de quatro pares de calças e cinco colagens de AH.386, a apresentação comprimida também apresenta (F_5). O resultado é sustentado por:
1. reduções locais explícitas a (F_2);
2. cinco relações de colagem transportadas;
3. duas letras estáveis, correspondentes ao ciclo-rank 2 do grafo;
4. anulação das cinco relações no grupo celular;
5. geração de (F_5) certificada pelo núcleo de Stallings completo;
6. equivalência de Tietze com a apresentação de 118 geradores cujo isomorfismo bilateral foi verificado em AH.394.

## Alcance

A conclusão vale para a fixture geométrica específica AH.386, com suas cinco colagens e escolhas canônicas de árvores. Não é uma afirmação sobre qualquer grafo de pares de calças ou sobre todas as escolhas possíveis de árvores e parametrizações de fronteira.

## Arquivos

- `scripts/verify_stage583cz3ah7_399_global_pants_compression.py`
- `scripts/tests/test_stage583cz3ah7_399_global_pants_compression.py`
- `.github/workflows/verify-stage583cz3ah7-399.yml`

## CI

[AH.399 — execução 50063713479](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50063713479): sucesso; verificador principal e quatro testes aprovados.

**AH.399 homologada** para o grafo fixo de quatro pares de calças e cinco colagens de AH.386.
