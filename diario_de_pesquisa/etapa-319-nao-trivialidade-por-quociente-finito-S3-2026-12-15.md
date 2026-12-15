# Etapa 319 — Não trivialidade por quociente finito \(S_3\) — 15/12/2026

## Objetivo

Decidir a não trivialidade da palavra do laço da Etapa 314 na apresentação semissimplicial de \(\pi_1\), após a redução de Tietze da Etapa 318 ter deixado três geradores e um residual comutador.

## Candidato de representação

Na apresentação reduzida, foi testada a atribuição

\[
g_{68}\mapsto e,\qquad
g_{665}\mapsto (0\ 1\ 2),\qquad
g_{668}\mapsto (1\ 2)
\]

em \(S_3\), com convenção de composição registrada no certificado.

O residual da Etapa 318 é

\[
g_{665}g_{668}^{-1}g_{665}^{-1}g_{668},
\]

e sua imagem é a permutação \((2,0,1)\), diferente da identidade.

## Levantamento para a apresentação original

Não bastava verificar somente os 14 relatores residuais. O script `scripts/borromean_stage319_finite_quotient_witness.py` percorre as 670 eliminações de Tietze em ordem inversa, reconstrói a imagem de cada um dos 673 geradores originais e avalia diretamente os 1.248 relatores da apresentação semissimplicial inicial.

## Resultado verificado

As execuções GitHub Actions [49480966842](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49480966842) e a repetição com checagem independente da palavra [49481109110](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49481109110) terminaram com sucesso e registraram:

- 673 imagens de geradores reconstruídas;
- 1.248 relatores originais avaliados;
- todos os relatores enviados à identidade de \(S_3\);
- imagem da palavra da Etapa 314 igual a \((2,0,1)\), não identidade;
- igualdade entre as imagens da palavra inicial e do residual de Tietze.

Portanto, a atribuição define um homomorfismo da apresentação original para \(S_3\) que detecta a palavra. Segue que o laço da Etapa 314 é **não trivial no grupo fundamental apresentado pelo modelo semissimplicial**.

Certificado: `certificados/borromean_stage319_S3_nontriviality_witness.json`.

## Auditoria adicional em andamento

Foi acrescentada uma checagem independente que compara a palavra literal usada pelo certificado com a palavra recomputada pelo script da Etapa 314 a partir dos dois caminhos duais. Essa checagem está em nova execução de CI [49481109110](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49481109110). A prova por quociente já passou na execução anterior; a nova execução reforça a ligação automatizada entre a extração do laço e o testemunho finito.

## Limites

- O resultado prova não trivialidade do laço específico da Etapa 314 na apresentação semissimplicial.
- Não identifica os geradores \(g_i\) com meridianos nomeados de Wirtinger.
- Não estabelece, por si só, a correspondência marcada entre a cúspide computacional e uma componente geométrica específica do diagrama de Meilhan.
- A conclusão depende da validade da apresentação semissimplicial, da árvore geradora e do levantamento dos caminhos, que são auditados nos scripts e certificados anteriores.

## Próxima etapa

Etapa 320: auditar a correspondência entre o homomorfismo \(S_3\), os ciclos periféricos da cúspide e uma apresentação geométrica/Wirtinger marcada. Separar a conclusão abstrata de não trivialidade da identificação geométrica dos meridianos.
