# Etapa 583-AE — viabilidade da busca de Van Kampen em cinco células

**Data:** 15/12/2026  
**CI:** [execução 49664399653](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49664399653), benchmark e validação concluídos com sucesso.  
**Artefato:** \`borromean-stage583ae-five-cell-feasibility\`, ID \`16937533372\`.

## Redução dos alvos

O certificado-fonte da Etapa 583-AC contém 45 registros, mas a comparação exata dos vetores de palavras mostra apenas três palavras-alvo distintas: uma para cada padrão de sinais. Cada palavra aparece 15 vezes. Assim, uma decisão exaustiva por igualdade de palavra requer apenas três buscas, não 45.

Os três representantes e seus índices de candidato foram preservados em \`stage583ae_targets.txt\`; o manifesto \`stage583ae_target_manifest.json\` registra o ID do artefato de origem, hashes das cinco fontes originais e SHA-256 do arquivo de alvos.

## Domínio e decomposição

Seja \(C\) o conjunto da Etapa 583-AC, com identidade e 1.122 células orientadas, conjugadores reduzidos de comprimento no máximo 3. Seja
\[
D_2=\{\operatorname{red}(ab):a,b\in C\}.
\]
A busca em até cinco células usa
\[
w=p\,c\,q,\qquad p,q\in D_2,\ c\in C,
\]
com complemento exato \(q=\operatorname{red}((pc)^{-1}w)\) e consulta de igualdade exata em \(D_2\).

Tamanhos reproduzidos:
- \(|C|=1.123\);
- \(1.261.129\) produtos ordenados brutos \(C^2\);
- \(|D_2|=1.258.837\) palavras distintas;
- comprimento máximo de célula 16 e de palavra em \(D_2\), 32.

## Benchmark determinístico

A CI ordenou lexicograficamente \(D_2\) e examinou cada centésima palavra, combinada com todos os 1.123 centros \(c\), em cada um dos três alvos.

| Padrão | Pares amostrados | Complementos de comprimento ≤32 | Acertos exatos em D₂ | Tempo |
|---|---:|---:|---:|---:|
| 0 | 14.137.447 | 61 | 0 | 1,30369 s |
| 1 | 14.137.447 | 54 | 0 | 1,30498 s |
| 2 | 14.137.447 | 59 | 0 | 1,30426 s |

Estimativa linear para varredura integral:
- aproximadamente 130,36 s por alvo;
- aproximadamente 391,27 s para as três palavras distintas;
- 1.413.673.951 pares \((p,c)\) por alvo;
- 4.241.021.853 pares para os três alvos distintos, ou 63.615.327.795 se os 45 registros fossem pesquisados redundantemente.

A estimativa é de custo, não uma garantia de tempo. A amostragem não decide pertinência e não sustenta qualquer resultado negativo.

## Controles

- Fatoração sintética positiva em cinco células: aprovada.
- Controle negativo de comprimento 129: aprovado, pois cinco células de comprimento no máximo 16 não podem produzir palavra reduzida com comprimento maior que 80.

## Decisão metodológica

A busca exaustiva em \(C^5\) para as três palavras distintas é viável dentro de uma execução CI com timeout adequado. A etapa seguinte executa a varredura completa, registrando número de pares examinados, tempos, testemunhos positivos quando existirem e validação independente.

## Limites

Esta etapa é exclusivamente um benchmark. Zero acertos na amostra não implica ausência de preenchimento em \(C^5\). Mesmo uma busca integral negativa decidirá apenas a pertinência no domínio limitado a cinco células e conjugadores de raio 3; não decide o fecho normal completo, preservação periférica ou realização geométrica.
