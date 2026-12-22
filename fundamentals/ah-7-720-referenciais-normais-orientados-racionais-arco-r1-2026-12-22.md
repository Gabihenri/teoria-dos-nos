# AH.7.720 — referenciais normais orientados racionais ao longo do arco R1

**Data:** 22/12/2026  
**Branch:** main

## Objetivo

A AH.719 construiu um vetor normal não nulo por segmento, perpendicular ao vetor tangente e com produto escalar positivo entre normais adjacentes. Esta etapa completa cada vetor em um referencial orientado do plano normal.

## Construção

Para cada segmento, sejam (d_i) o vetor tangente e (n_i) a projeção ortogonal de (e_3=(0,0,1)) sobre (d_i^perp), como na AH.719. Defina
[
m_i=d_i\times n_i.
]

Então:
[
d_i\cdot n_i=0,qquad d_i\cdot m_i=0.
]
Além disso,
[
d_i\cdot(n_i\times m_i)
=d_i\cdot(n_i\times(d_i\times n_i))
=\|d_i\|^2\|n_i\|^2>0.
]
Logo ((d_i,n_i,m_i)) é uma base orientada de (mathbb R^3), e ((n_i,m_i)) é uma base orientada do plano normal (d_i^perp).

## Certificados exatos para os cinco segmentos

As normas quadradas dos tangentes são:
[
\left(\frac32,8,5,9,\frac{41}{4}\right).
]
As normas quadradas dos primeiros vetores normais, AH.719, são:
[
\left(\frac13,1,\frac45,\frac89,\frac{25}{41}\right).
]
Consequentemente, os determinantes orientados são:
[
\det(d_i,n_i,m_i)
=\|d_i\|^2\|n_i\|^2
=\left(\frac12,8,4,8,\frac{25}{4}\right),
]
todos estritamente positivos.

Os produtos escalares entre os primeiros vetores normais adjacentes permanecem:
[
\left(\frac13,\frac45,\frac{28}{45},\frac{52}{369}\right)>0.
]
Assim, a primeira direção normal não muda para uma direção oposta nas junções. Isso não afirma que os segundos vetores (m_i) coincidam ou que os referenciais completos sejam contínuos sem uma rotação de transição.

## Implementação

Criados:
- `scripts/audit_r1_normal_frames.py`
- `scripts/tests/test_r1_normal_frames.py`

O auditor calcula (m_i=d_i\times n_i) e verifica aritmeticamente:
- coordenadas racionais;
- segmentos não degenerados;
- ortogonalidade de (n_i,m_i) a (d_i);
- determinante orientado estritamente positivo;
- compatibilidade positiva dos primeiros vetores normais adjacentes.

Três testes cobrem o caso positivo, referência paralela e segmento degenerado. O workflow foi atualizado para executar o módulo em push e pull request.

## Interpretação e limites

Foi obtido um referencial normal orientado para cada segmento. Isso prova que cada plano normal possui uma base racional explícita e não degenerada. Os referenciais são definidos segmento a segmento; ainda não foi construída uma lei de transição que produza uma trivialização PL contínua ao longo dos vértices, nem discos transversais ou um tubo embutido. Em particular, não há certificação de ausência de interseções entre seções transversais distantes, nem isotopia ambiente.

A AH.707 continua reaberta e G2 não homologada.

## CI

CI Verify oriented tangle transcription, execução 51083516672, job 157734539742: 220 testes, OK, success.
