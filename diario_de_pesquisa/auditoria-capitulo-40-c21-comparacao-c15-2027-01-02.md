# Auditoria editorial e de apelos visuais — Capítulo 40

Data: 02/01/2027.

## Escopo e fonte

O plano editorial e o índice mestre reservavam o Capítulo 40 para “Caso C21 e comparação com C15”. O documento técnico real é docs/pesquisa/32-torcao-whitehead-autoequivalencias-lens-c21.md; os registros principais são AH.7.450-C21 e AH.7.432 para o comparador C15. O verificador exato é verificadores/ah7450_c21_torsion_unit.py.

## Artefatos

- docs/pesquisa/40-caso-c21-torcao-whitehead-comparacao-c15.md
- latex/volume-I/chapters/ch40-c21-whitehead-torsion-comparison-c15.tex
- integração no latex/volume-I/main.tex
- atualização da matriz editorial, índice do Volume I, índice de pesquisa, índice mestre e navegação MkDocs.
- verificador editorial atualizado para 40 capítulos.

## Auditoria matemática/editorial

A síntese mantém os dados documentados: multiplicadores 1, 8, 13, 20; órbitas {1,20} e {8,13}; construção F3=F1^2-3N; identidades de cadeia; unidade integral com inverso G; determinante 1; e torção [F3]^{-1} sob as convenções Davis–Kirk declaradas. A infinitude da classe é deduzida do teorema de Higman, não de uma inferência numérica.

A comparação com C15 é deliberadamente limitada. Não afirma base integral nem coordenadas em Wh(C21), nem generaliza o padrão para todo C_n. A verificação computacional é atribuída ao script de aritmética exata; o registro AH.7.450-C21 informa que não houve CI remota naquela etapa.

## Auditoria dos apelos visuais

O capítulo não introduz figura, SVG, fotografia ou diagrama novo: tais elementos não acrescentariam evidência ao argumento algébrico e poderiam sugerir uma identificação geométrica não demonstrada. O único recurso visual estruturado é uma tabela comparativa de seis linhas, destinada a tornar visíveis as diferenças de escopo entre C15 e C21.

Critérios para a inspeção no PDF:
- manter a tabela dentro da largura do bloco de texto, sem ultrapassar margens;
- manter legíveis os cabeçalhos e as entradas matemáticas;
- evitar quebra de linha que separe rótulos de seus valores;
- manter a ressalva “colagem geométrica original: em aberto” inequívoca;
- não usar cor, ícones ou diagrama que sugiram uma conclusão topológica inexistente.

A fonte LaTeX foi inspecionada textualmente: tabela em ambiente tabular centralizado, sem imagens externas nem dependências de arquivos gráficos. **A inspeção visual do PDF renderizado permanece pendente** até existir artefato do build que inclua os capítulos 38–40.

## Classificação epistemológica e ressalvas

- Demonstrado nos registros: congruência dos multiplicadores, unidade residual e identificação da torção sob convenções citadas; infinitude via Higman.
- Verificado computacionalmente: inverso integral, determinante e augmentation pelo script exato.
- Condicional: interpretação da classe como torção do representante depende da construção de cadeia e das convenções.
- Em aberto: base integral global e coordenadas em Wh(C21), classificação completa de homeomorfismos e generalizações.
- C15: a torção da colagem geométrica original permanece em aberto; este capítulo não a resolve nem identifica a colagem original com os modelos algébricos auxiliares.

## Estado

Capítulo 40 integrado como trabalho editorial. Build, inspeção visual efetiva do PDF e revisão bibliográfica final pendentes. Não aprovado para submissão.
