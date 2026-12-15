# Etapa 300 — Ação em cadeias dos geradores diedrais — 15/12/2026

## Objetivo
Explicitar a ação dos geradores r e s do grupo D8 sobre os triângulos e arestas orientados da cúspide knot-strand, e calcular as imagens em cadeias dos ciclos periféricos mu_s e lambda_s.

## Método
O verificador scripts/borromean_semisimplicial_cusp_chain_action.py reutiliza:
- a enumeração canônica dos oito automorfismos;
- o mapa induzido nos 12 vértices da cúspide;
- a permutação das 36 órbitas de arestas;
- a orientação coerente dos 24 triângulos;
- as cocadeias integrais u_mu e u_lambda, dualizadas à base (mu_s,lambda_s).

Para cada aresta orientada de menor para maior vértice, calcula-se o sinal de orientação após o transporte. Para cada ciclo, aplica-se o mapa integral de cadeias e avaliam-se as cocadeias duais para recuperar a matriz em H1.

Uma primeira execução falhou porque o laço enumerava 72 ocorrências laterais, não as 36 órbitas de arestas. O erro foi corrigido: a versão final percorre os 36 nomes distintos de arestas e verifica a bijeção. A execução subsequente passou.

## Resultados

### Gerador r (índice canônico 6)
Permuta os 24 triângulos e as 36 arestas. As imagens dos ciclos representativos são:
[
r_#(mu_s)=-e_{29}+e_{34},
]
[
r_#(lambda_s)=e_{26}-e_{28}+e_{31}-e_{32}.
]
A matriz induzida em homologia é:
[
ho(r)=egin{pmatrix}1&0\0&1end{pmatrix}.
]

### Gerador s (índice canônico 2)
Também permuta os 24 triângulos e as 36 arestas:
[
s_#(mu_s)=e_{08}-e_{18},
]
[
s_#(lambda_s)=-e_{03}+e_{06}+e_{12}-e_{14}.
]
A matriz induzida é:
[
ho(s)=egin{pmatrix}-1&0\0&-1end{pmatrix}.
]

As imagens em cadeias não são termo a termo iguais a ± os ciclos originais. A afirmação em homologia é estabelecida pelas cocadeias integrais duais: os períodos das imagens dão exatamente as matrizes acima. Assim, não se deve confundir igualdade de cadeias com igualdade de classes de homologia.

## Interpretação
O gerador r, de ordem quatro, pertence ao núcleo da ação periférica em H1, embora mova os representantes celulares dos ciclos. O gerador s inverte simultaneamente as classes de meridiano e longitude, mas preserva a orientação superficial (Etapa 299).

O resultado oferece uma descrição explícita em nível celular para os geradores, sem transformar isso em alegação de simetria hiperbólica ou de isotopia marcada do diagrama de Meilhan.

## Auditoria e CI
A execução final confirmou 24 imagens de triângulos e 36 imagens de arestas para cada gerador; ciclos integrais e matrizes periféricas foram verificados. Workflow 49473234296: success.

## Arquivos
- Verificador: scripts/borromean_semisimplicial_cusp_chain_action.py
- Certificado: certificados/borromean_semisimplicial_cusp_chain_action_stage300.json
- Workflow: .github/workflows/python-tests.yml

## Próxima etapa
Etapa 301: verificar diretamente, em cadeias e permutações celulares, as relações r^4=1, s^2=1 e srs=r^{-1}; comparar a composição dos mapas em triângulos, arestas e cadeias periféricas. Isso fechará a apresentação diedral no nível celular, não apenas na tabela de Cayley dos automorfismos.
