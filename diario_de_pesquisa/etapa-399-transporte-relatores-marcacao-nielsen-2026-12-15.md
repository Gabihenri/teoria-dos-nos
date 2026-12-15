# Etapa 399 — Transporte dos relatores pela marcação de Nielsen — 15/12/2026

## Objetivo

Repetir a comparação dos relatores do fecho da trança não no mapa identidade de geradores, mas na base livre da apresentação semissimplicial reduzida da Etapa 318, usando a inversa explícita de Nielsen certificada na Etapa 329.

## Dados certificados usados

A Etapa 329 fornece a transformação inversa
\[
m_1\mapsto g_{665},\qquad
m_2\mapsto g_{68}^{-1}g_{665},\qquad
m_3\mapsto g_{668}^{-1}.
\]
O certificado registra que os mapas \(\phi\) e \(\psi\) são automorfismos livres inversos. Os dois relatores distintos da apresentação semissimplicial reduzida foram recuperados do certificado Stage 329 (que os extrai do conjunto de 14 relatores remanescentes da Etapa 318).

Aplicamos primeiro a marcação candidata \(x_i\mapsto m_i\) aos relatores de fecho \(r_i=x_i^{-1}\beta(x_i)\), e depois transportamos cada palavra pela aplicação \(\psi\) para a base \((g_{665},g_{68},g_{668})\).

## Resultado exato

| Relator transportado | Comprimento reduzido | Comprimento cíclico | Conjugado a A, B ou inversos? |
|---|---:|---:|---|
| \(\psi(r_1)\) | 12 | 12 | Não |
| \(\psi(r_2)\) | 10 | 10 | Não |
| \(\psi(r_3)\) | 22 | 20 | Não |

Nenhuma das seis comparações com \(A^{\pm1},B^{\pm1}\) é conjugação livre. As igualdades literais também falham.

## Interpretação

A comparação anterior da Etapa 398 foi repetida em uma base mais apropriada, alinhada com a apresentação semissimplicial. A obstrução à correspondência relator-a-relator simples persiste mesmo após o transporte pela marcação de Nielsen da Etapa 329.

Isso **não** prova desigualdade dos fechos normais. Os relatores candidatos ainda podem ser produtos de conjugados de A e B, e A,B podem ser produtos de conjugados dos relatores candidatos. Nenhuma inclusão de fechos normais foi provada.

## Conclusão e limite

A identificação de geradores \(x_i\mapsto m_i\), mesmo composta com a marcação Nielsen já conhecida, não produz correspondência individual entre relatores. O próximo passo matemático adequado é buscar testemunhas de pertença aos fechos normais (produtos explícitos de conjugados) ou ampliar a busca a uma marcação de geradores diferente, com critérios de verificação exata.

**Classificação:** comparação livre exata de palavras após transporte Nielsen; ausência de conjugação individual certificada; igualdade dos fechos normais e isomorfismo marcado entre as duas apresentações permanecem em aberto.

## Reprodutibilidade

- Script: `scripts/borromean_stage399_nielsen_transported_relators.py`.
- Certificado: `certificados/borromean_stage399_nielsen_transported_relators.json`.
- Workflow: `.github/workflows/borromean-stage399.yml`.
