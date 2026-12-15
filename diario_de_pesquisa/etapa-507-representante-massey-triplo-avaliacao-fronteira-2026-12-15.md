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
