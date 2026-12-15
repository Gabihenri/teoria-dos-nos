# Etapa 583-P — especializações finitas do módulo de Alexander via Fox

**Data:** 15/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`, branch `main`  
**CI:** [execução 49651531848](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49651531848), concluída com sucesso.  
**Artefato:** `borromean-stage583p-fox-alexander-obstructions` (ID 16930634388).

## Objetivo

Complementar os testes por quocientes finitos com uma obstrução algébrica necessária à pertinência no fecho normal dos relatores. Para cada imagem candidata de relator, calcula-se seu vetor de derivadas de Fox e compara-se com o espaço gerado pelas linhas da matriz de Fox da apresentação, depois de especializar o anel de Laurent da abelianização em caracteres finitos.

## Critério matemático

Se (w) pertence ao fecho normal (N) dos relatores (r_1,r_2,r_3), então sua derivada de Fox abelianizada é uma combinação linear, com coeficientes no anel de grupo da abelianização, das três linhas da matriz de Fox:
[
overline{\partial w}=f_1\overline{\partial r_1}
+f_2\overline{\partial r_2}
+f_3\overline{\partial r_3}.
]
Ao especializar (t_1,t_2,t_3) em elementos não nulos de um corpo finito, essa relação continua válida. Portanto, se o vetor especializado de (w) não pertence ao espaço gerado pelas linhas da matriz de Fox especializada, (w\notin N).

A falha é uma obstrução rigorosa. A aprovação em um conjunto finito de caracteres é apenas uma condição necessária satisfeita, não uma prova de pertinência.

## Busca executada

Foram examinados todos os caracteres não nulos de ((mathbb F_p^*)^3) para
[
p\in\{3,5,7,11,13,17\}.
]
Isso corresponde a 7.112 caracteres. Cada um dos 612 candidatos foi testado em cada caráter, com as três imagens de relatores verificadas.

- Mapas candidatos: 612.
- Caracteres: 7.112.
- Pares candidato–caráter: 4.352.544.
- Imagens de relatores examinadas: 13.057.632.
- Obstruções encontradas: **zero**.

Todos os 612 candidatos passaram em todas as especializações testadas.

## Interpretação e limites

A primeira obstrução de Alexander, observada por caracteres de corpos finitos, não distingue os 612 candidatos. Isso sugere que eles preservam a relação de módulo de Alexander em uma família ampla de especializações.

Não se conclui que as palavras pertençam ao fecho normal completo. O teste não é um algoritmo completo de pertinência e não estabelece que os mapas induzam endomorfismos ou automorfismos do grupo.

## Reprodutibilidade

- Preparação: `scripts/borromean_stage583p_prepare_candidates.py`.
- Verificador C++: `scripts/borromean_stage583p_fox_alexander_test.cpp`.
- Workflow: `.github/workflows/borromean-stage583p-fox-alexander-test.yml`.
- CI: run `49651531848`, job `verify`, success.
- Certificado: `certificados/borromean_stage583p_fox_alexander_obstructions.json`.

## Próximo passo

Fortalecer a condição passando do teste em caracteres individuais para o módulo de Fox sobre os anéis de grupo finitos (mathbb F_p[(C_p)^3]), que preservam direções nilpotentes não detectadas por caracteres escalares.
