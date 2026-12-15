# Etapa 317 — Preenchimento integral explícito do laço — 15/12/2026

## Objetivo

Construir uma 2-cadeia integral no complexo semissimplicial finito do modelo de Borromean cujo bordo seja a diferença entre os caminhos duais direto e alternativo da Etapa 314:

\[
\partial_2 C=p_{\mathrm{direto}}-p_{\mathrm{alternativo}}.
\]

## Modelo e dimensões

O verificador reconstrói o complexo com grupos de cadeias de dimensões:

\[
(C_0,C_1,C_2,C_3)=(128,800,1248,576).
\]

Uma árvore geradora de 127 arestas reduz o teste de ciclos a 673 coordenadas independentes fora da árvore. A matriz projetada de bordo tem dimensão \(673\times1248\).

## Método computacional

A busca por coeficientes inteiros foi reformulada como minimização esparsa da norma \(\ell^1\), com variáveis inteiras para os coeficientes da 2-cadeia e variáveis auxiliares para seus módulos. O solucionador HiGHS encontrou solução ótima. A saída do MILP não é tomada como prova por si só: o script arredonda apenas após testar integralidade numérica e então recalcula as equações com aritmética inteira de Python.

## Verificações concluídas

Na execução GitHub Actions [49480238372](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49480238372), com conclusão **success**, o log registrou:

- status do MILP: ótimo;
- suporte da 2-cadeia: 44 2-símplices com coeficientes não nulos;
- equação projetada \(Ax=c\): PASS;
- equação integral completa \(\partial_2 C=p_{\mathrm{direto}}-p_{\mathrm{alternativo}}\), nas 800 coordenadas de arestas: PASS;
- verificação global do modelo e testes anteriores: PASS.

O verificador está em `scripts/borromean_semisimplicial_dual_path_filling.py`.

## Interpretação matemática

O resultado estabelece que a diferença dos caminhos é uma fronteira no complexo de cadeias integral do modelo; em particular, ela representa zero em \(H_1\). Isso é uma certificação mais forte e explícita do que apenas conhecer o posto de \(H_1\), pois fornece uma 2-cadeia testemunha.

**Limite essencial:** uma 2-cadeia com esse bordo não é necessariamente um disco, não é necessariamente embutida e não prova que o laço seja nulo-homotópico em \(\pi_1\). A análise não abeliana permanece aberta.

## Preservação do certificado

A execução de validação acima confirmou as equações, mas o arquivo JSON foi inicialmente produzido apenas no runner. Foi acrescentado ao workflow um passo de upload do certificado como artefato (retenção de 30 dias). A execução desse workflow de preservação ainda precisa concluir para que o arquivo seja recuperado e incorporado permanentemente ao repositório. Assim, o resultado matemático está verificado, mas a preservação do testemunho coeficiente a coeficiente permanece pendente.

## Próximo problema

Etapa 318: retomar a palavra não abeliana do laço da Etapa 314, obter uma apresentação efetiva de \(\pi_1\) compatível com o complexo e testar se a palavra é trivial por transformações de apresentação ou por uma homotopia explícita. Não inferir trivialidade a partir de homologia.
