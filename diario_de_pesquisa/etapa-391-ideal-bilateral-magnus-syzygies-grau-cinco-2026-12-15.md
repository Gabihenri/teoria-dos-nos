# Etapa 391 — Ideal bilateral de Magnus e syzygies com coeficientes variáveis — 15/12/2026

## Pergunta

As discrepâncias entre os relatores de Wirtinger (R_i) e os relatores candidatos (r_i^{-1}) persistem quando permitimos combinações com coeficientes não constantes à esquerda e à direita?

## Método

Trabalhamos na álgebra associativa completa da expansão exponencial de Magnus, truncada em grau 5, sobre \(\mathbb Q\). Para cada relator (g), usamos a série (g-1). O ideal bilateral gerado pelos três relatores é examinado por todos os elementos
[
u(g-1)v,qquad |u|+|v|\leq 2,
]
onde (u,v) são monômios nas três variáveis.

Como os relatores começam no grau 3, multiplicadores de grau total superior a 2 não podem contribuir até o grau 5. Portanto, este procedimento gera todo o componente de graus 3, 4 e 5 do ideal bilateral truncado gerado pelos três elementos escolhidos.

O espaço ambiente tem dimensões 27, 81 e 243 nos graus 3, 4 e 5, totalizando 351 coordenadas. Foram construídas 34 escolhas de multiplicadores por relator, ou 102 colunas para cada apresentação.

## Resultados exatos

O posto dos dois espaços de colunas foi 68.

| Teste de pertinência | Posto base | Posto aumentado | Pertence até grau 5? |
|---|---:|---:|---|
| (r_1^{-1}) no ideal de Wirtinger | 68 | 68 | Não |
| (r_2^{-1}) no ideal de Wirtinger | 68 | 68 | Não |
| (r_3^{-1}) no ideal de Wirtinger | 68 | 68 | Sim |
| (R_1) no ideal candidato | 68 | 68 | Não |
| (R_2) no ideal candidato | 68 | 68 | Não |
| (R_3) no ideal candidato | 68 | 68 | Sim |

A decisão de pertinência é determinada pela consistência do sistema linear racional, não apenas pela igualdade dos postos arredondados. O certificado registra os dois postos e a decisão para cada alvo.

## Interpretação

As duas primeiras discrepâncias continuam fora do ideal bilateral truncado, mesmo permitindo todos os multiplicadores monomiais à esquerda e à direita de grau total até 2. Nenhuma das três classes candidatas \(r_i^{-1}\) pertence ao ideal de Wirtinger truncado até grau 5. Na direção inversa, apenas \(R_3\) pertence ao ideal candidato truncado. A assimetria é real neste teste.

O resultado amplia o teste de conjugação individual das etapas 385–389 e a análise de uma syzygy particular da etapa 387: agora são permitidas combinações bilaterais variáveis completas dentro do corte de grau 5.

## Limites

A álgebra utilizada é a completada exponencial de Magnus sobre \(\mathbb Q\). A obstrução truncada não é, por si só, uma prova de não pertencimento ao fecho normal no grupo livre nem uma prova de não isomorfismo dos grupos apresentados. A conclusão também não substitui uma análise integral do módulo de relações ou de transformações de Andrews–Curtis.

## Reprodutibilidade

Script: `scripts/borromean_stage391_two_sided_magnus_ideal.py`.
Certificado: `certificados/borromean_stage391_two_sided_magnus_ideal_degree5.json`.
Workflow: `.github/workflows/borromean-stage391.yml`.
