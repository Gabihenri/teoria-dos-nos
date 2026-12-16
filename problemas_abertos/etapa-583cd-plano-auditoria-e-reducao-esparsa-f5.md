# Etapa 583-CD — plano de auditoria e redução esparsa sobre F5

**Data:** 16/12/2026  
**Estado:** especificação preparatória; bloqueada pela ausência de artefato validado da Etapa 583-CC.

## 1. Pré-condições obrigatórias

A redução não pode começar até que a Etapa 583-CC produza, em execução CI identificável e aprovada:

1. `borromean_stage583cc_sparse_equations_f5.jsonl.gz`;
2. manifesto correspondente;
3. SHA-256 e contagens reproduzíveis;
4. validação de que cada coluna referenciada pertence ao catálogo 583-CB;
5. validação das contagens esperadas por operador e do campo F5.

A ausência de execução associada ao commit de disparo não é evidência de aprovação nem de falha algébrica. O artefato não deve ser reconstruído por suposição.

## 2. Validação independente do fluxo

Antes de qualquer pivoteamento, um leitor independente deverá:

- descomprimir o JSONL e validar JSON por linha;
- verificar unicidade e ordenação de `row_id`;
- verificar operador em {X,Y}, campo igual a 5, RHS em {0,1,2,3,4};
- verificar coeficientes não nulos em F5, sem colunas duplicadas em uma mesma linha;
- verificar IDs de coluna no intervalo do catálogo 583-CB;
- recomputar contagem de linhas, não nulos, RHS não nulos e hashes;
- preservar explicitamente linhas nulas e linhas com RHS não nulo.

Qualquer discrepância interrompe a etapa; não se deve normalizar silenciosamente um arquivo inválido.

## 3. Redução proposta

Representar cada linha como mapa esparso coluna→coeficiente em F5, com RHS separado. A ordem global das colunas permanece a do catálogo 583-CB. O pivô é sempre o menor índice disponível segundo essa ordem, salvo se um ensaio documentado demonstrar que outra ordenação reduz significativamente o fill-in sem alterar o certificado de equivalência.

A eliminação deve registrar:
- coluna pivô e linha pivô;
- linhas alteradas e número de coeficientes antes/depois;
- operações elementares com multiplicadores em F5;
- contagem de pivôs, linhas dependentes e linhas contraditórias;
- pico de não nulos e fator de fill-in;
- checkpoints determinísticos e hashes por bloco.

A aritmética é exata em F5; não usar tolerâncias numéricas de ponto flutuante.

## 4. Critério de consistência

Uma linha reduzida com todos os coeficientes iguais a zero e RHS diferente de zero certifica inconsistência. Se nenhuma linha contraditória surgir, isso apenas certifica consistência do sistema efetivamente lido, desde que a auditoria de entrada tenha sido aprovada.

O número de pivôs, por si só, não autoriza inferir dimensão de espaço de soluções sem confirmar que todas as variáveis do catálogo estão representadas e que nenhuma restrição foi omitida.

## 5. Estratégia de escala

Executar primeiro ensaios em subconjuntos reproduzíveis, selecionados por blocos celulares completos, e medir:
- memória máxima;
- tempo por bloco;
- fill-in;
- estabilidade dos hashes/checkpoints;
- equivalência entre redução em memória e redução por blocos.

Uma decomposição em blocos só será aceita se as colunas compartilhadas entre X e Y forem mantidas globalmente e as dependências entre blocos forem explicitamente preservadas. Não particionar X e Y como sistemas independentes.

Se a eliminação global exceder recursos, avaliar algoritmos de base esparsa, particionamento com interface explícita ou eliminação por ordem de fronteira; qualquer mudança de ordenação deve ser documentada e comparada por equivalência exata.

## 6. Saídas previstas

- manifesto de auditoria de entrada;
- certificado de redução (pivôs, linhas nulas, contradições e hashes);
- relatório de recursos e fill-in;
- script independente de verificação do certificado.

## 7. Limites científicos

Este documento é um plano, não um resultado computacional. Não afirma posto, consistência, dimensão do núcleo, existência de solução ou conjugação. Nenhuma conclusão sobre o problema matemático pode ser extraída antes da execução integral e da verificação independente.

A Etapa 583-CD permanece bloqueada até a Etapa 583-CC ser efetivamente executada e homologada.
