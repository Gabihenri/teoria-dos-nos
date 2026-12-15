# Etapa 370 — Expansão de Magnus da palavra do eixo após preenchimento — 15/12/2026

## Objetivo

Explorar a palavra marcada na Etapa 338,
[
h=m_1m_2m_1^{-1}m_3m_1,
]
e verificar se sua expansão de Magnus oferece informação adicional sobre a posição do eixo.

## 1. Contexto algébrico indispensável

A palavra (h) representa a translação primitiva ao longo do eixo fixo no grupo orbifold. Sua imagem no grupo do exterior Borromeano é dada pela palavra de Wirtinger acima. Porém, esse grupo já foi obtido preenchendo o eixo levantado:
[
G=\pi_1(\widetilde X)/\langle\!\langle\mu_A\rangle\!\rangle.
]
Logo, (h) está no grupo quociente após matar o meridiano (mu_A). Não é uma palavra identificada em (\pi_1(\widetilde X)), o grupo do exterior do enlace de quatro componentes.

## 2. Convenção de Magnus

Usamos variáveis não comutativas (X_1,X_2,X_3), com
[
m_i\longmapsto 1+X_i,qquad
m_i^{-1}\longmapsto 1-X_i+X_i^2-X_i^3+X_i^4+O(5).
]
A multiplicação é feita na álgebra de séries formais não comutativas, truncada acima do grau quatro.

Para
[
h=m_1m_2m_1^{-1}m_3m_1,
]
a expansão exata até grau quatro é:

**Grau 1**
[
X_1+X_2+X_3.
]

**Grau 2**
[
X_1X_2+X_2X_3+X_3X_1.
]

**Grau 3**
[
X_1X_2X_3-X_2X_1X_3+X_2X_3X_1.
]

**Grau 4**
[
-X_1X_2X_1X_3+X_1X_2X_3X_1
+X_2X_1^2X_3-X_2X_1X_3X_1.
]

O termo linear recupera exatamente a classe de homologia primitiva
[
[h]=(1,1,1)
]
da Etapa 338. Os termos de graus superiores registram a não comutatividade da palavra no grupo preenchido, para a marcação de meridianos escolhida.

## 3. O que o cálculo não prova

Este resultado **não** é um invariante de Milnor do enlace de quatro componentes. Em particular:

- o meridiano do eixo (mu_A) foi morto no quociente;
- a palavra não foi levantada a (\pi_1(\widetilde X));
- não recuperamos o subgrupo periférico do eixo;
- não calculamos a longitude baseada de (A) no exterior não preenchido;
- não podemos usar os coeficientes acima como (mu)-invariantes do enlace de quatro componentes.

A expansão depende da palavra e da marcação escolhida. O dado geométrico decisivo que falta é o levantamento da palavra (h) ao grupo do exterior antes do preenchimento, junto com o meridiano baseado (mu_A).

## 4. Consequência para a próxima etapa

A expansão confirma que a palavra (h) contém informação não comutativa além de sua classe abeliana. Mas essa informação pertence ao grupo preenchido e, portanto, não restaura o dado periférico que o preenchimento apagou.

O próximo passo correto é construir uma apresentação de (\pi_1(\widetilde X)), ou obter uma triangulação truncada concreta e uma apresentação celular equivarianta, para identificar o levantamento de (h) e (mu_A). Não se deve tentar deduzir esse levantamento apenas pela expansão calculada aqui.

## Reprodutibilidade

- Script: `scripts/borromean_stage370_axis_word_magnus_expansion.py`
- Certificado: `certificados/borromean_stage370_axis_word_magnus_expansion.json`
- Workflow: `.github/workflows/borromean-stage370.yml`

**Classificação:** expansão formal exata até grau quatro da imagem da palavra no grupo após preenchimento; nenhum invariante do enlace de quatro componentes é reivindicado.

## Verificação CI

A execução [49502931291](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49502931291) terminou com `success`. O workflow recalculou a expansão até grau quatro e comparou o JSON gerado com o certificado versionado, sem diferenças.
