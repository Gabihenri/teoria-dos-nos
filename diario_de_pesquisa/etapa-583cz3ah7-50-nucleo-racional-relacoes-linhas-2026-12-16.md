# Etapa 583-CZ.3-AH.7.50 — núcleo racional e relações exatas entre linhas

**Data:** 16/12/2026  
**Estado:** CÁLCULO EXATO REPRODUZIDO SOBRE O MANIFESTO; HOMOLOGAÇÃO PENDENTE DE CI E CONFERÊNCIA DO ARTEFATO.

## Questão

A nulidade observada em AH.7.49 para a matriz de incidência dos blockers da família {2,3}, no limiar 0,1, contém apenas linhas de suporte nulo ou existe uma dependência linear não trivial entre classes com suporte?

## Método

Para cada matriz binária de incidência \(M\), com linhas indexadas pelas 13 classes ativas e colunas pelos blockers, calculamos exatamente o núcleo à esquerda:
\[
\ker(M^{\mathsf T})=\{c\in\mathbb Q^{13}:c^{\mathsf T}M=0\}.
\]
Foi aplicada eliminação de Gauss sobre \(\mathbb Q\), usando fractions.Fraction. Cada vetor da base é convertido em vetor inteiro primitivo: denominadores eliminados, máximo divisor comum dos coeficientes igual a 1 e sinal normalizado. Cada relação é então verificada coluna a coluna contra todos os blockers.

## Resultados

| Limiar | Família | Blockers | Posto | Dimensão do núcleo à esquerda |
|---|---|---:|---:|---:|
| 0,01 | {1,4} | 126 | 13 | 0 |
| 0,01 | {2,3} | 98 | 13 | 0 |
| 0,01 | união | 153 | 13 | 0 |
| 0,1 | {1,4} | 21 | 11 | 2 |
| 0,1 | {2,3} | 18 | 9 | 4 |
| 0,1 | união | 21 | 11 | 2 |

### Núcleos no limiar 0,1

Na família {1,4}, o núcleo é gerado pelos vetores unitários de P09 e P23:
\[
e_{P09},\quad e_{P23}.
\]
A união tem exatamente o mesmo núcleo.

Na família {2,3}, o núcleo tem quatro geradores:
\[
e_{P09},\quad e_{P23},\quad e_{P25},\quad v,
\]
onde, na ordem fixa das classes
\[
(P01,P04,P05,P09,P10,P11,P13,P17,P18,P20,P23,P24,P25),
\]
o vetor não trivial é
\[
v=(1,-1,-1,0,1,-1,1,1,-1,0,0,0,0).
\]

A relação inteira primitiva correspondente é:
\[
\boxed{
r_{P01}-r_{P04}-r_{P05}+r_{P10}-r_{P11}
+r_{P13}+r_{P17}-r_{P18}=0,
}
\]
onde \(r_P\) denota a linha da matriz de incidência associada à classe \(P\).

Equivalentemente, para cada blocker \(B\) da família {2,3} no limiar 0,1:
\[
\mathbf1_{P01\in B}-\mathbf1_{P04\in B}
-\mathbf1_{P05\in B}+\mathbf1_{P10\in B}
-\mathbf1_{P11\in B}+\mathbf1_{P13\in B}
+\mathbf1_{P17\in B}-\mathbf1_{P18\in B}=0.
\]
A igualdade é verificada exatamente em todas as 18 colunas, não por aproximação numérica.

## Leitura estrutural

1. A queda de posto de 13 para 9 na família {2,3}, a 0,1, não é explicada somente por P09, P23 e P25 terem suporte vazio. Existe uma quarta direção nula, com suporte em oito classes não nulas.
2. Essa relação não aparece na família {1,4}, nem na união dos blockers, no mesmo limiar. Ao adicionar os blockers da outra holonomia, a relação deixa de valer como identidade entre as linhas combinadas.
3. Nenhuma relação racional não trivial ocorre no limiar 0,01 nas três famílias.
4. A relação é uma identidade exata de incidência condicionada à família e ao limiar. Não é, por si, uma identidade entre invariantes topológicos, nem permite inferir causalidade ou mecanismo físico.
5. A próxima pergunta é identificar quais padrões de incidência nas 18 colunas forçam a relação, e se ela pode ser caracterizada por uma partição ou por um balanceamento combinatório dos blockers.

## Reprodutibilidade

- Implementação: scripts/analyze_stage583cz3ah7_50_exact_row_dependencies.py.
- Testes sintéticos: scripts/tests/test_stage583cz3ah7_50_exact_row_dependencies.py (cinco controles).
- Workflow: .github/workflows/verify-stage583cz3ah7-50.yml.
- Fonte: manifesto AH.7.35, SHA-256 c7e250ecbd08cb3ae2ee4b57ed90ebec10f652cec256b5e36942105724c1f595.
- Algoritmo: eliminação exata sobre racionais; conversão em vetores inteiros primitivos; verificação de anulação em cada coluna.
- A consulta ao GitHub para o commit de ativação do workflow não retornou execução ou status de CI. A etapa permanece sem homologação e sem artefato de CI conferido.
