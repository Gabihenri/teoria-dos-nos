# Etapa 583-BK — auditoria de Fox no módulo não semissimples sobre F5

**Data:** 16/12/2026  
**Grupo:** H = S5 × S5, ordem 14.400.  
**Representação:** ação fiel nos 25 pares ordenados.  
**Corpo:** F5.  
**Dimensão ambiente de Fox:** 3 × 25² = 1.875.  
**CI final:** [run 49699469412](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49699469412), sucesso.  \n**Artefato:** ID `16955281589`, `borromean-stage583bk-f5-fox-module-audit`.  \n**SHA-256 do ZIP:** `d27ee7c7898f1779e8e56527318252cc318d31d842b4ab119116015d91c50ccd`.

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

O espaço M é calculado como o menor subespaço invariante sob as oito transposições adjacentes (quatro em cada fator), começando pelos três vetores de relatores. Esse fechamento é exatamente o span de todas as translações por H, mas evita materializar as 43.200 linhas orbitais. Foram processadas 2.371 linhas no fechamento. A redução é repetida com pivôs em ordem crescente e decrescente; os postos e as decisões de pertinência devem coincidir.

Controles positivos: os três relatores e um conjugado de R1 devem pertencer ao espaço. O controle m1 é registrado apenas como controle algébrico de sanidade, pois sua imagem em H não é identidade e ele não é candidato elegível a uma obstrução de fecho normal.

## 4. Critério de interpretação

Para cada candidato, basta uma das três palavras falhar na pertinência ao espaço M para excluir aquele mapa do fecho normal dos relatores. Se todas passarem, o mapa permanece não separado por este teste; isso não constitui prova de pertinência ao fecho normal.

A comparação com as etapas 583-BH e 583-BI deve considerar que a representação e o corpo mudaram, mas a ação subjacente de H nos 25 pontos é a mesma. Não se interpretará diferença de posto isoladamente como ganho matemático sem comparar as decisões de pertinência e os controles.

## 5. Resultado

Resultado homologado pelo certificado JSON e pela CI:

| Indicador | Resultado |
|---|---:|
| Ordem de H | 14.400 |
| Dimensão ambiente de Fox | 1.875 |
| Linhas processadas no fechamento invariante | 2.371 |
| Posto do submódulo de Fox sobre F5 | 296 |
| Posto por pivôs opostos | 296 |
| Mapas candidatos | 612 |
| Palavras candidatas verificadas | 1.836 |
| Mapas separados | **0** |
| Controles positivos | 4/4 aprovados |

Todas as 1.836 palavras candidatas pertencem ao subespaço de Fox calculado. Portanto, nenhuma delas é excluída por esta obstrução sobre F5. O posto 296 coincide com o posto obtido nas Etapas 583-BH e 583-BI, apesar da mudança de característica e da ação não semissimples certificada em 583-BJ. Isso é um resultado negativo informativo: a ação não trivial do radical de Jacobson não produziu separação adicional para este conjunto de candidatos.

O hash SHA-256 da entrada restaurada foi `819e2bd7e174b803576aa201c905b01dbcd073ad8f4f02fcdd7354744ebfb533`. A eliminação em ordem crescente e decrescente concordou tanto no posto quanto em todas as decisões de pertinência. Os três relatores e o conjugado de R1 passaram nos controles positivos. O controle m1 tem imagem não identidade e foi usado somente como controle algébrico, não como candidato de fecho normal.

## 6. Limites científicos

O teste usa um quociente finito explícito e um módulo finito-dimensional específico. Não decide, por si só, o problema de pertencimento ao fecho normal para os candidatos que passam. Não estabelece automorfismo, realização periférica, originalidade ou prioridade.

O estudo permanece em andamento. A bibliografia é preliminar e precisa de auditoria específica antes de qualquer afirmação de novidade.
