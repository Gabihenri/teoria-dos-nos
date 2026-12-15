# Etapa 405 — testemunho explícito da diferença em grau 4 — 15/12/2026

## Objetivo

Explicitar a diferença entre os dois reticulados bilaterais integrais encontrados na Etapa 404, sem inferir mais do que o certificado permite.

## Resultado exato

Sejam \(S,C\subset\mathbb Z^{108}\) os reticulados-coluna das formas normais de Hermite das apresentações semissimplicial e candidata, respectivamente. Ambos têm posto 14.

O script procura uma coluna de uma forma normal que não pertença ao espaço racional gerado pela outra. Encontrou a coluna de índice 8 (indexação iniciada em 1) da forma normal candidata. Um funcional linear integral que anula todas as colunas de \(S\) e vale 1 nessa coluna é, em coordenadas da base monomial ordenada lexicograficamente por grau 3 e depois grau 4:

\[
\lambda(v)=-v_{1133}+v_{1323},
\]
onde, por exemplo, \(v_{1133}\) é o coeficiente do monômio \(X_1X_1X_3X_3\), e \(v_{1323}\) o coeficiente de \(X_1X_3X_2X_3\).

Verificações do certificado:
- \(\lambda(s)=0\) para toda coluna \(s\) da forma normal semissimplicial;
- \(\lambda(c)=1\) para a coluna candidata escolhida;
- a coluna candidata é, portanto, não nula no quociente vetorial racional \(\mathbb Q^{108}/\operatorname{span}_{\mathbb Q}(S)\).

Isso é mais forte do que apenas constatar formas normais de Hermite diferentes: os espaços racionais gerados pelos reticulados também diferem. O testemunho é uma obstrução linear explícita sob a marcação fixa.

## Interpretação e limites

O resultado prova que os ideais bilaterais truncados de Magnus não coincidem sob a identificação provisória dos geradores usada nas Etapas 404–405. Não é uma obstrução invariante sob toda mudança de base livre: não foi feita busca sobre transformações de Nielsen nem sobre \(GL(3,\mathbb Z)\). A marcação do fecho da trança continua provisória.

Também não se conclui que os quocientes nilpotentes de classe 4 sejam diferentes, nem que os grupos originais sejam não isomorfos. Para isso, seria necessário estabelecer a relação precisa entre o invariante de álgebra de grupo truncada e os quocientes de grupos, e tratar as possíveis mudanças de marcação.

## Arquivos e reprodutibilidade

- Script: `scripts/borromean_stage405_degree4_lattice_witness.py`.
- Certificado: `certificados/borromean_stage405_degree4_lattice_witness.json`.
- Workflow: `.github/workflows/borromean-stage405.yml`.
- CI: [49517757122](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49517757122), conclusão `success`.

**Classificação:** testemunho linear integral explícito de que o espaço racional gerado pelo reticulado candidato não está contido no espaço racional semissimplicial, sob a marcação fixa. Não é uma obstrução já demonstrada para os grupos abstratos.
