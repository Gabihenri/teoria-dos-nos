# Etapa 320 — Imagens periféricas na representação \(S_3\) — 15/12/2026

## Objetivo

Aplicar a representação finita construída na Etapa 319 aos ciclos meridiano e longitudinal da cúspide geométrica selecionada (*knot-strand cusp*), transportados à apresentação semissimplicial de \(\pi_1\).

## Compatibilidade das bases

O script `scripts/borromean_stage320_peripheral_s3_images.py` lê a apresentação semissimplicial e o certificado de ciclos periféricos. Antes de avaliar qualquer palavra, compara exatamente o dicionário dos 673 geradores não arbóreos e suas arestas orientadas nos dois certificados.

A igualdade foi verificada. Portanto, os nomes dos geradores usados nos ciclos periféricos são os mesmos da representação da Etapa 319, não apenas uma lista de nomes coincidente.

## Resultado

A CI [49481363082](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49481363082) concluiu com sucesso. As imagens são:

[
\rho(\mu_s)=(1,2,0),\qquad
\rho(\lambda_s)=(2,0,1).
]

Ambas são 3-ciclos e têm ordem 3. Além disso,

[
\rho(\lambda_s)=\rho(\mu_s)^{-1},
\qquad
[\rho(\mu_s),\rho(\lambda_s)]=e.
]

O verificador também confirmou que o comutador periférico tem imagem identidade, como deve ocorrer para os geradores do grupo fundamental do toro.

Dados exatos do certificado:

- palavra de \(\mu_s\): (g_{628}^{-1}g_{583}), comprimento 2;
- palavra de \(\lambda_s\): (g_{502}^{-1}g_{501}g_{499}^{-1}g_{494}g_{496}^{-1}g_{568}), comprimento 6;
- dicionários de geradores e arestas: igualdade exata, 673 de 673;
- imagens periféricas: ambas de ordem 3;
- comutador das imagens: identidade.

Certificado: `certificados/borromean_stage320_peripheral_S3_images.json`.
Verificador: `scripts/borromean_stage320_peripheral_s3_images.py`.

## Consequência algébrica

A restrição da representação \(\rho:\pi_1(M)\to S_3\) ao subgrupo periférico tem imagem cíclica de ordem 3: as imagens do meridiano e da longitude são inversas. Em particular, essa representação não distingue os dois geradores periféricos como elementos independentes.

Isso é uma informação concreta sobre a representação e a cúspide computacional. Não autoriza concluir que a longitude é a longitude preferida de uma componente nomeada do enlace, nem identifica \(\mu_s\) com um meridiano de Wirtinger específico.

## Limites preservados

- A cúspide foi identificada no trabalho geométrico como a *knot-strand cusp*, mas o índice da componente \(m_1,m_2,m_3\) não foi certificado.
- O transporte periférico ao grupo fundamental semissimplicial é explícito e usa a mesma árvore geradora.
- A correspondência marcada com o diagrama de Wirtinger ainda requer um caminho ambiente certificado e controle de orientação/periferia.
- A conclusão da Etapa 319 sobre a não trivialidade do laço da Etapa 314 permanece independente dessa identificação marcada.

## Próxima etapa

Etapa 321: comparar a restrição periférica com a apresentação de Wirtinger do enlace de Borromean. Construir um mapa marcado entre geradores e relatores, ou provar que a informação disponível é insuficiente para fixar a marcação; não inferir componente ou longitude preferida por simetria informal.
