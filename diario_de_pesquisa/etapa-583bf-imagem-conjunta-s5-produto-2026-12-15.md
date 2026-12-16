# Etapa 583-BF — imagem conjunta das duas representações em S5

**Data:** 15/12/2026  
**CI:** [run 49696112800](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49696112800), sucesso.  
**Artefato:** `borromean-stage583bf-joint-s5x-s5-image`, ID `16953710559`.  
**Digest publicado:** `sha256:26e06cd493897165ef383b119f34ef3969de5203a8e4d16d012ee40517b8c024`.

## Objetivo

As Etapas 583-BD e 583-BE construíram duas epimorfias distintas do grupo apresentado (G) para (S_5). A proposta desta etapa é determinar a imagem da representação produto

[
\rho=(\rho_{BD},\rho_{BE}):G\longrightarrow S_5\times S_5.
]

Não se presume que a imagem seja o produto inteiro: por ser uma aplicação com projeções sobrejetivas, ela poderia ser diagonal, um produto fibrado sobre um quociente comum, ou o produto direto completo.

## Representações de entrada

Na convenção de arrays que descrevem as imagens de (0,1,2,3,4):

[
\rho_{BD}(m_1,m_2,m_3)=
((0,1,2,3,4),(0,1,2,4,3),(1,2,3,0,4)),
]

[
\rho_{BE}(m_1,m_2,m_3)=
((0,1,2,4,3),(0,2,1,3,4),(1,2,3,0,4)).
]

Os três relatores da apresentação foram avaliados separadamente nas duas representações. Em ambos os casos, todos são enviados à identidade.

## Certificação da imagem conjunta

O verificador enumerou por busca em largura o subgrupo gerado pelos três pares de imagens e seus inversos. O resultado foi:

| Quantidade | Ordem |
|---|---:|
| Primeira projeção | 120 |
| Segunda projeção | 120 |
| Subgrupo conjunto gerado | 14.400 |
| Produto (S_5\times S_5) | 14.400 |

Além da igualdade das ordens, o certificado comparou o conjunto enumerado com o produto cartesiano explícito de todas as 120 permutações em cada coordenada. A igualdade dos conjuntos foi confirmada.

Portanto,

[
\operatorname{Im}(\rho)=S_5\times S_5.
]

A imagem não é diagonal nem um subgrupo próprio subdireto. Como verificação adicional, as aplicações de sinal das duas coordenadas diferem já em (m_1): a primeira imagem é par (identidade) e a segunda é ímpar (transposição). Isso também exclui o produto fibrado que exigiria sinais iguais.

## Núcleo conjunto

Pela definição da representação produto,

[
\ker(\rho)=\ker(\rho_{BD})\cap\ker(\rho_{BE}).
]

O índice do núcleo conjunto em (G) é exatamente a ordem da imagem:

[
[G:\ker(\rho)]=14.400.
]

Este certificado determina o núcleo como interseção dos dois núcleos anteriores e determina seu índice. Não fornece uma apresentação finita nem um conjunto de geradores para esse núcleo.

## Auditoria e reprodutibilidade

- Três relatores verificados nas duas representações.
- Busca em largura com os três pares de geradores e seus inversos.
- 14.400 pares distintos visitados.
- Projeções coordenadas com 120 elementos cada.
- Comparação exata com o conjunto cartesiano (S_5\times S_5).
- Execução de CI concluída com sucesso: run 49696112800.
- Artefato JSON publicado: ID 16953710559, digest registrado acima.

Arquivos:
- Verificador: `scripts/borromean_stage583bf_joint_s5x_s5_image.py`.
- Workflow: `.github/workflows/borromean-stage583bf-joint-s5x-s5-image.yml`.

## Conclusão e limites

As duas representações não apenas diferem em seus geradores: juntas detectam um quociente produto completo de ordem 14.400. Este é um novo quociente finito conjunto, com núcleo igual à interseção dos núcleos individuais.

Ainda não foi calculado um módulo de Fox sobre o anel de grupo (ℓ_p[S_5\times S_5]). Seu espaço de coeficientes, com três geradores livres, teria dimensão

[
3|S_5\times S_5|=43.200.
]

A etapa atual não afirma que o módulo conjunto separa algum dos 612 candidatos. A próxima tarefa é estudar a viabilidade algébrica e computacional desse módulo, aproveitando a estrutura de produto (S_5\times S_5), antes de iniciar uma eliminação linear de grande porte. A sobrevivência dos candidatos nos dois módulos anteriores continua sendo apenas ausência de obstrução nesses testes, não prova de pertinência ao fecho normal.
