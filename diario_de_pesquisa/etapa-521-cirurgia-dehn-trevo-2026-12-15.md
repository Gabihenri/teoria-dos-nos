# Etapa 521 — cirurgia de Dehn e inclinação da fibra do trevo — 15/12/2026

## Objetivo

Relacionar o sistema periférico meridiano-longitude à inclinação da fibra regular de Seifert e calcular como uma cirurgia de Dehn altera a multiplicidade da fibra criada pelo preenchimento.

## Convenções

Fixamos a base orientada ((\mu,\lambda)) de (H_1(\partial E;\mathbb Z)), em que (mu) é o meridiano e (lambda) a longitude preferida. Da etapa anterior:
[
h=\mu^6\lambda.
]
Assim, a classe da fibra regular na fronteira é
[
[f]=6[\mu]+[\lambda],
]
representada pelo vetor primitivo ((6,1)). O sinal depende da orientação escolhida para o trevo e para a fronteira; todos os números de interseção abaixo são valores absolutos.

## Inclinação de preenchimento

Uma cirurgia de Dehn ao longo da inclinação primitiva
[
\alpha=p\mu+q\lambda,qquad \gcd(p,q)=1,
]
identifica o bordo de um disco meridiano do toro sólido anexado com a curva (alpha). A interseção geométrica mínima entre (alpha) e uma fibra regular é
[
\Delta(\alpha,f)=
\left|\det\begin{pmatrix}p&q\\6&1\end{pmatrix}\right|
=|p-6q|.
]

Quando essa interseção é positiva, a fibragem de Seifert estende-se ao toro sólido anexado; o núcleo do toro sólido torna-se uma fibra excepcional de multiplicidade (Delta(\alpha,f)) se esse número for maior que 1. Se a interseção é 1, o núcleo é uma fibra regular e não surge novo ponto excepcional.

O preenchimento meridional original de (S^3), com (alpha=\mu=(1,0)), tem
[
\Delta(\mu,f)=1.
]
Isso é compatível com a ausência de uma nova fibra excepcional no preenchimento que recompõe (S^3).

## Exemplos aritméticos

| Inclinação ((p,q)) | (Delta=|p-6q|) | Interpretação |
|---|---:|---|
| ((1,0)) | 1 | preenchimento meridional |
| ((0,1)) | 6 | nova fibra excepcional de ordem 6 |
| ((1,1)) | 5 | nova fibra excepcional de ordem 5 |
| ((5,1)) | 1 | núcleo regular |
| ((5,2)) | 7 | nova fibra excepcional de ordem 7 |
| ((6,1)) | 0 | inclinação da fibra |

## Caso da inclinação da fibra

A inclinação ((6,1)) é paralela à fibra regular, pois
[
\Delta((6,1),(6,1))=0.
]
Este é um caso excepcional: a descrição padrão da extensão por uma fibra excepcional de multiplicidade positiva não se aplica. O preenchimento mata a classe da fibra na fronteira e exige análise separada da estrutura resultante; não inferimos aqui sua decomposição em variedades nem seu grupo fundamental.

## Conclusões

A inclinação da fibra regular do trevo é ((6,1)) na base meridiano-longitude escolhida. Para uma inclinação de Dehn primitiva ((p,q)) transversal à fibra, a multiplicidade da fibra adicionada é
[
\boxed{\Delta=|p-6q|}.
]
A fórmula conecta diretamente a geometria da fibragem de Seifert à aritmética das cirurgias de Dehn.

## Verificador

`scripts/trefoil_dehn_filling_stage521.py` verifica:
- primitividade da inclinação da fibra;
- fórmula determinantal de interseção;
- exemplos de inclinações;
- condição de paralelismo à fibra.

Os testes finitos apoiam os cálculos; a fórmula geral decorre do determinante que calcula a interseção algébrica no toro.

## Bibliografia preliminar

- D. Rolfsen, *Knots and Links*, cirurgias de Dehn e nós toroidais.
- W. B. R. Lickorish, *An Introduction to Knot Theory*, preenchimentos e cirurgias.
- P. Orlik, *Seifert Manifolds*, preenchimento de fibrados de Seifert.

Referências preliminares; edição, páginas e convenções devem ser conferidas antes de citação formal. Não há alegação de originalidade.

## Homologação

Aguardar CI.


## Nota de convenção acrescentada pela Etapa 557

A fórmula \(\Delta=|p-6q|\) usa a convenção do projeto \(p\mu+q\lambda\). Na notação de Moser, o meridiano é \(M\), a longitude é \(L\), e a inclinação de preenchimento é \(p_M L-q_M M\). Portanto, \(p_M=q\), \(q_M=-p\), e o parâmetro de Moser \(|6p_M+q_M|\) coincide com \(|p-6q|\). O trevo é denotado \(K(3,2)\) no artigo de Moser, que exige \(r>s>0\); a notação \(T(2,3)\) usada no restante do estudo tem o mesmo produto \(rs=6\).

A inclinação meridional \((p,q)=(1,0)\) corresponde a \(p_M=0\), fora da hipótese de cirurgia elementar \(p_M\ne0\) usada por Moser. Esse preenchimento deve ser tratado diretamente como o preenchimento que recompõe \(S^3\), não como aplicação literal do teorema de cirurgia não meridional. Além disso, o meridiano cruza a fibra \((6,1)\) uma vez, pois \(|\det((1,0),(6,1))|=1\); foi corrigido um comentário contraditório no script da Etapa 521.

Para \(\Delta>0\), a relação entre a ordem finita da homologia e o número racional de Euler é \(|H_1|=6\Delta|e|\), quando \(H_1\) é finito. No caso longitudinal \((0,1)\), \(H_1\cong\mathbb Z\) e \(e=0\); a fórmula de ordem finita não deve ser usada como se \(|H_1|\) fosse um inteiro positivo. A tabela de geometrias da Etapa 524 é compatível com Ni–Zhang: o tipo geométrico exige conjuntamente \(\chi_{orb}\) e \(e\), não apenas a geometria da base.
