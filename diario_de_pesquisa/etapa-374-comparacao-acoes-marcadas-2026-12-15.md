# Etapa 374 — Comparação das ações marcadas: obstrução no grupo livre — 15/12/2026

## Objetivo

Comparar a simetria original \(\sigma\), já transportada à apresentação de Wirtinger na Etapa 329, com a ação de Artin \(\gamma\) do modelo candidato da Etapa 373.

## 1. Ação original na marcação de Wirtinger

A marcação da Etapa 329 é
\[
g_{68}=m_1m_2^{-1},\qquad
g_{665}=m_1,\qquad
g_{668}=m_3^{-1}.
\]
A ação original é
\[
\sigma(g_{68})=g_{68}^{-1}g_{665}g_{668},\quad
\sigma(g_{665})=g_{68}^{-1}g_{665},\quad
\sigma(g_{668})=g_{665}^{-1}.
\]
Substituindo e reduzindo palavras no grupo livre, obtemos:
\[
\boxed{\sigma(m_1)=m_2,\quad
\sigma(m_2)=m_3,\quad
\sigma(m_3)=m_1.}
\]
Esse cálculo é uma consequência algébrica exata da marcação de Nielsen da Etapa 329.

## 2. Ação candidata

A ação da Etapa 373, sob a identificação ingênua \(x_i=m_i\), é
\[
\gamma(m_1)=m_1m_2m_1^{-1},\quad
\gamma(m_2)=m_3,\quad
\gamma(m_3)=m_3^{-1}m_1m_3.
\]
As duas ações induzem a mesma permutação na abelianização:
\[
[m_1]\mapsto[m_2]\mapsto[m_3]\mapsto[m_1].
\]
Mas não são iguais como automorfismos do grupo livre.

## 3. Obstrução a conjugação interna no grupo livre

Suponha que as duas ações diferissem apenas por uma conjugação interna comum no grupo livre. Como ambas enviam \(m_2\) a \(m_3\), o conjugador teria de centralizar \(m_3\). O centralizador de um gerador em \(F_3\) é o subgrupo cíclico \(\langle m_3\rangle\).

Uma conjugação por potência de \(m_3\) não transforma \(m_2\) em \(m_1m_2m_1^{-1}\). Logo não há conjugação interna comum no grupo livre que identifique essas ações, com a marcação ingênua \(x_i=m_i\).

## 4. O que esta obstrução não prova

O grupo relevante não é o grupo livre, mas o quociente pelas relações do enlace Borromeano. Duas palavras distintas em \(F_3\) podem tornar-se iguais no quociente. Além disso, uma identificação correta entre os geradores do candidato e os meridianos de Wirtinger pode exigir uma mudança de Nielsen não trivial.

Portanto, **não** concluímos que os pares geométricos são diferentes. Concluímos apenas que a identificação direta \(x_i=m_i\), e uma simples conjugação interna no grupo livre, não resolvem a comparação.

## 5. Próxima tarefa

Construir uma isomorfia explícita entre a apresentação de fecho de trança do candidato e a apresentação de Wirtinger da Etapa 329. Transportar \(\gamma\) por essa isomorfia e comparar as classes externas das ações no grupo Borromeano, junto com os sistemas periféricos.

## Reprodutibilidade

- Script: `scripts/borromean_stage374_marked_action_comparison.py`
- Certificado: `certificados/borromean_stage374_marked_action_comparison.json`
- Workflow: `.github/workflows/borromean-stage374.yml`

**Classificação:** obstrução exata à identificação ingênua no grupo livre; comparação no quociente e identificação periférica permanecem em aberto.

## Verificação CI

A execução [49505394712](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49505394712) terminou com `success`. O verificador recompõe a ação original a partir das fórmulas de `sigma(a), sigma(b), sigma(c)` e da marcação inversa de Nielsen da Etapa 329; confirma a igualdade das ações em abelianização e certifica que a identificação direta não produz igualdade nem conjugação interna comum no grupo livre. O teste não decide a comparação no quociente Borromeano.
