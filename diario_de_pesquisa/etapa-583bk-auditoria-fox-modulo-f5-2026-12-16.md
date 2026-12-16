# Etapa 583-BK — auditoria de Fox no módulo não semissimples sobre F5

**Data:** 16/12/2026  
**Grupo:** H = S5 × S5, ordem 14.400.  
**Representação:** ação fiel nos 25 pares ordenados.  
**Corpo:** F5.  
**Dimensão ambiente de Fox:** 3 × 25² = 1.875.  
**Estado:** cálculo reproduzível submetido à CI; conclusões numéricas dependem da execução homologada.

## 1. Objetivo

A Etapa 583-BJ certificou que o módulo de permutação P ⊗ P sobre F5 é indecomponível e não simples, e que o radical de Jacobson de F5[H] atua nele não trivialmente. Esta etapa pergunta se essa diferença estrutural produz uma obstrução efetiva para os 612 candidatos provenientes da Etapa 583-F.

Não se presume que a presença do radical se traduza automaticamente em maior poder de separação. Isso precisa ser medido pelo cálculo exato do submódulo de Fox.

## 2. Convenção e construção

Mantêm-se os três relatores usados nas etapas anteriores e as imagens geradoras BD e BE que definem a representação fiel H = S5 × S5. Para cada palavra w, calculam-se as três derivadas de Fox à esquerda, com
d(uv) = d(u) + ρ(u)d(v).

Cada derivada é representada por uma matriz 25 × 25 sobre F5. O espaço ambiente dos três blocos tem dimensão 1.875.

Se R1,R2,R3 são os relatores, constrói-se o espaço
M = span_F5 { ρ(g) d(Rj) : g ∈ H, j=1,2,3 }.
Como os relatores são enviados à identidade, a identidade fundamental de Fox implica que a pertinência de d(w) a M é condição necessária para w pertencer ao fecho normal dos relatores.

A não pertinência é, portanto, uma obstrução rigorosa. A pertinência não prova pertencimento ao fecho normal.

## 3. Universo de candidatos e verificações

A entrada exata é restaurada do arquivo versionado certificados/stage583bg_inputs.txt.gz.b64. O verificador exige 612 mapas, distribuídos em três padrões com 204 índices cada, e três palavras por mapa (1.836 verificações potenciais).

Antes da redução, confirma-se que todos os relatores e todas as palavras candidatas têm imagem identidade em H. A identidade fundamental de Fox é conferida entrada a entrada na representação de 25 pontos.

O espaço M é calculado com as 14.400 translações de grupo para cada um dos três relatores: 43.200 linhas. A redução é repetida com pivôs em ordem crescente e decrescente; os postos e as decisões de pertinência devem coincidir.

Controles positivos: os três relatores e um conjugado de R1 devem pertencer ao espaço. O controle m1 é registrado apenas como controle algébrico de sanidade, pois sua imagem em H não é identidade e ele não é candidato elegível a uma obstrução de fecho normal.

## 4. Critério de interpretação

Para cada candidato, basta uma das três palavras falhar na pertinência ao espaço M para excluir aquele mapa do fecho normal dos relatores. Se todas passarem, o mapa permanece não separado por este teste; isso não constitui prova de pertinência ao fecho normal.

A comparação com as etapas 583-BH e 583-BI deve considerar que a representação e o corpo mudaram, mas a ação subjacente de H nos 25 pontos é a mesma. Não se interpretará diferença de posto isoladamente como ganho matemático sem comparar as decisões de pertinência e os controles.

## 5. Resultado

Os números finais — posto, quantidade de candidatos separados, testemunhos e hash da entrada — serão preenchidos a partir do certificado JSON produzido e da CI aprovada. Até essa homologação, nenhum resultado numérico de separação é declarado.

## 6. Limites científicos

O teste usa um quociente finito explícito e um módulo finito-dimensional específico. Não decide, por si só, o problema de pertencimento ao fecho normal para os candidatos que passam. Não estabelece automorfismo, realização periférica, originalidade ou prioridade.

O estudo permanece em andamento. A bibliografia é preliminar e precisa de auditoria específica antes de qualquer afirmação de novidade.
