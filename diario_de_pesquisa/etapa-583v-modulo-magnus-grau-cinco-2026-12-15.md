# Etapa 583-V — módulo completo de Magnus até grau cinco

**Data:** 15/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`, branch `main`  
**CI:** [execução 49655885629](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49655885629), concluída com sucesso.  
**Artefato:** `borromean-stage583v-magnus-degree5-normal-closure` (ID 16932479248).

## Objetivo

Estender o filtro da Etapa 583-U ao grau cinco sem usar uma lista incompleta de comutadores. Em vez de acrescentar apenas alguns termos formais, foi calculado o fecho linear completo dos vetores de Magnus dos três relatores sob conjugação pelos três geradores livres e seus inversos.

## Fundamento algébrico

Seja (I) o ideal de aumento na álgebra de séries não comutativas em (X_1,X_2,X_3), truncada módulo (I^6). Os três relatores começam no grau três:
[
R_j=1+r_{j,3}+r_{j,4}+r_{j,5}pmod{I^6}.
]
Cada desvio (R_j-1) tem grau mínimo três. Portanto, o produto de dois desvios tem grau mínimo seis e desaparece módulo (I^6). Nesse truncamento, o desvio da imagem de um produto de conjugados é a soma dos desvios individuais.

Consequentemente, a imagem do fecho normal dos relatores é o espaço vetorial gerado por todos os seus conjugados truncados. Esse espaço foi construído por saturação iterativa sob as seis operações
[
vlongmapsto (1+X_i)v(1+X_i)^{-1},qquad
vlongmapsto (1+X_i)^{-1}v(1+X_i),
]
para (i=1,2,3), até atingir um subespaço invariante. O verificador também testa explicitamente a invariância final.

Essa construção inclui automaticamente os efeitos de conjugadores com termos de grau um, dois e superiores relevantes até grau cinco. O vetor ambiente tem dimensão
[
3^3+3^4+3^5=351.
]

## Resultados

Em cada corpo (mathbb F_5,mathbb F_7,mathbb F_{11},mathbb F_{101}), o módulo completo teve posto 26. Sua projeção nos graus três e quatro teve posto 8, reproduzindo o posto certificado na Etapa 583-U.

| Corpo | Posto graus 3–5 | Posto projetado graus 3–4 | Candidatos aprovados |
|---|---:|---:|---:|
| (mathbb F_5) | 26 | 8 | 612/612 |
| (mathbb F_7) | 26 | 8 | 612/612 |
| (mathbb F_{11}) | 26 | 8 | 612/612 |
| (mathbb F_{101}) | 26 | 8 | 612/612 |

Foram testados os 612 candidatos sobreviventes da Etapa 583-F, incluindo os 594 automorfismos de (F_3) e os 18 endomorfismos não sobrejetivos. Para cada corpo, foram verificadas as três imagens de relatores de cada candidato: 1.836 verificações por corpo, 7.344 no total.

Nenhum dos 612 candidatos foi separado pelo critério de Magnus até grau cinco. O resultado foi idêntico nos quatro corpos e nos três padrões de sinais, com 204 candidatos aprovados em cada padrão.

## Interpretação

A Etapa 583-V não produziu uma nova obstrução. O avanço metodológico é que agora o módulo até grau cinco é o fecho completo sob conjugação no truncamento, e não uma seleção manual de comutadores. Isso torna o teste necessário mais robusto e auditável.

A sobrevivência dos 612 candidatos significa somente que suas imagens de relatores pertencem ao espaço linear necessário no quociente de Magnus truncado. Não prova que as imagens pertençam ao fecho normal completo em (F_3), nem que os mapas induzam automorfismos do grupo de Borromeu.

## Reprodutibilidade

- Verificador: `scripts/borromean_stage583v_magnus_degree5.py`.
- Workflow: `.github/workflows/borromean-stage583v-magnus-degree5.yml`.
- Entradas: apresentação de Wirtinger da Etapa 329, arquivo de candidatos da Etapa 582 e sobreviventes (S_5) da Etapa 583-F.
- CI: run `49655885629`, job `verify`, success.
- Certificado: `certificados/borromean_stage583v_magnus_degree5_normal_closure.json`.

## Próximo passo

Não é produtivo aumentar o grau sem uma pergunta matemática adicional. O próximo eixo deve voltar à estrutura periférica: recuperar no repositório as palavras de meridianos e longitudes para os três componentes, verificar a marcação algébrica e testar os candidatos contra condições periféricas explícitas. Preservação apenas da abelianização não será tratada como preservação do toro periférico.
