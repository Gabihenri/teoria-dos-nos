# Etapa 400 — Busca limitada de pertença aos fechos normais — 15/12/2026

## Objetivo

Testar, em ambas as direções, se os relatores candidatos transportados pela marcação de Nielsen da Etapa 329 pertencem aos fechos normais dos dois relatores semissimpliciais A,B, e vice-versa.

## Procedimento

Na base livre \((g_{665},g_{68},g_{668})\), geramos todos os conjugados de cada relator e de seu inverso por palavras conjugadoras de comprimento no máximo 1 (incluindo a palavra vazia). Procuramos identidades exatas:
- um único conjugado;
- produto de dois conjugados.

Cada produto foi reduzido livremente e comparado à palavra-alvo. A busca é exaustiva dentro desses limites finitos.

## Resultado

| Direção | Alvos testados | Testemunhas encontradas |
|---|---|---:|
| \(r_i\in\langle\!\langle A,B\rangle\!\rangle\) | \(r_1,r_2,r_3\) | 0 de 3 |
| \(A,B\in\langle\!\langle r_1,r_2,r_3\rangle\!\rangle\) | \(A,B\) | 0 de 2 |

Nenhuma identidade de um ou dois conjugados foi encontrada com conjugadores de comprimento até 1.

## Interpretação

Este é um resultado **inconclusivo**, não uma prova de não pertença. Os produtos testemunhais podem exigir:
- conjugadores mais longos;
- três ou mais fatores conjugados;
- uma marcação diferente dos geradores.

Não há evidência nesta etapa para afirmar igualdade ou desigualdade dos fechos normais, nem isomorfismo ou não isomorfismo entre as apresentações.

## Próximo passo

Ampliar a busca de modo controlado, usando algoritmos de redução/rewriting ou enumeradores de produtos de conjugados com limites crescentes e certificados verificáveis. Antes disso, vale testar invariantes computáveis dos quocientes apresentados, mantendo claro que invariantes coincidentes não demonstram isomorfismo.

## Reprodutibilidade

- Script: `scripts/borromean_stage400_bounded_normal_closure_search.py`.
- Certificado: `certificados/borromean_stage400_bounded_normal_closure_search.json`.
- Workflow: `.github/workflows/borromean-stage400.yml`.

**Classificação:** busca exaustiva limitada sem testemunhas; pertença aos fechos normais permanece em aberto.
