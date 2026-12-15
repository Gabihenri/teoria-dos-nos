# Etapa 507 — representante explícito do produto triplo de Massey — 15/12/2026

## Objetivo
Usar as primitivas integrais da Etapa 506 para construir um sistema definidor cochain-level para \(\langle u_1,u_2,u_3\rangle\), e avaliar o representante em ciclos fundamentais das três componentes de fronteira.

## Convenção
Escolhemos cochains integrais \(P_{12},P_{23}\) com
\[
\delta P_{12}=u_1\smile u_2,\qquad
\delta P_{23}=u_2\smile u_3.
\]
Para classes de grau um, o representante usado é
\[
\mathcal M=u_1\smile P_{23}+P_{12}\smile u_3.
\]
Pela regra de Leibniz, os dois termos de \(\delta\mathcal M\) se cancelam.

## Ciclos de fronteira
Para cada toro periférico, a etapa calcula o núcleo integral de sua matriz de fronteira \(\partial_2\) e seleciona o gerador primitivo do ciclo fundamental. A avaliação de \(\mathcal M\) nesses três ciclos fornece a restrição da classe de Massey à fronteira. A ordem das componentes combinatórias é (1,2,3), que a Etapa 433 associa homologicamente às direções meridianas (m2,m1,m3).

## Critério de verificação
- As duas equações definidoras são verificadas em todas as 1.248 faces.
- \(\mathcal M\) é verificado como cociclo em todos os 576 tetraedros.
- Os três ciclos fundamentais são integrais, primitivos e fechados.
- A avaliação absoluta esperada, na ordem de fronteira (m2,m1,m3), é (0,1,1), correspondente ao vetor clássico \(\pm(1,0,-1)\) na ordem (m1,m2,m3), com sinais de orientação das superfícies tratados separadamente.

## Limites
A orientação de cada ciclo fundamental é normalizada combinatoriamente, não alinhada ainda às orientações periféricas do diagrama. Portanto, a etapa compara valores absolutos e a posição do zero, sem fixar o sinal global do produto de Massey. A correspondência de meridianos da Etapa 433 é homológica; não é uma conjugação periférica baseada completa.

## Arquivos
- Script: \`scripts/borromean_stage507_triple_massey_boundary_evaluation.py\`
- Certificado: \`certificados/borromean_stage507_triple_massey_boundary_evaluation.json\`
- Workflow: \`.github/workflows/borromean-stage507.yml\`

Status inicial: aguardando CI.

## Resultado e homologação
A execução final GitHub Actions `49602915353` terminou com **success**. A primeira execução (`49602585613`) identificou um erro de construção de matriz densa com dados esparsos no verificador; a matriz de fronteira foi corrigida para `SparseMatrix`, e a reexecução passou.

A cochain
[
mathcal M=u_1smile P_{23}+P_{12}smile u_3
]
tem 27 coeficientes triangulares não nulos e foi verificada como cociclo em todos os 576 tetraedros.

As avaliações nos ciclos fundamentais primitivos, na ordem de fronteira (m2,m1,m3), foram:
[
(0,1,1).
]
Logo, a restrição é não nula e primitiva: o coeficiente absoluto é um nas componentes correspondentes a m1 e m3 e zero na componente correspondente a m2. A etapa não fixa o sinal relativo desses dois coeficientes porque os ciclos fundamentais foram orientados por uma normalização combinatória independente em cada toro.

Esse padrão absoluto coincide com a classe clássica de Massey dos Borromeanos, escrita como (pm(mu_1-mu_3)) na ordem (m1,m2,m3), depois de alinhar as orientações de fronteira. O alinhamento orientado completo ainda não foi certificado; portanto, não afirmamos igualdade de sinais nesta etapa.

Artefato: `borromean-stage507-triple-massey-boundary-evaluation`, ID `16910751168`. SHA-256 do ZIP: `797283d95c321232e01f0cafb789c17d6010de489ad37608eecc782df9a6fb6c`. SHA-256 do JSON: `1e778b0f7c71b39960827ecbde8741af554eb750a1a8b626933a1febf98ebacc`.

Certificado-resumo versionado: `certificados/borromean_stage507_triple_massey_boundary_evaluation.json`.

## Atualização pela Etapa 508
A ressalva sobre os sinais foi resolvida no modelo semissimplicial orientado: usando a orientação ambiente induzida e a base meridiana de Wirtinger, a avaliação assinada é `(1,0,-1)` na ordem `(m1,m2,m3)`. Ver Etapa 508 e seu certificado. A limitação remanescente é a ausência de uma isotopia ambiente explícita entre a triangulação e um diagrama desenhado separadamente.
