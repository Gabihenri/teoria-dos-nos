# Etapa 464 — programação dinâmica por conectividade de fronteira — 15/12/2026

## 1. Objetivo

Reduzir a repetição de trabalho na soma de estados do colchete, agrupando estados parciais que têm a mesma conectividade entre a fronteira superior fixa e a fronteira corrente da trança.

A chave do estado é uma partição canônica dos \(2n\) terminais:
\[
(T_1,\ldots,T_n,F_1,\ldots,F_n),
\]
onde \(T_i\) são os terminais superiores e \(F_i\) os terminais da fronteira corrente. Na inicialização, identificamos \(T_i\sim F_i\), pois a fronteira corrente coincide fisicamente com a fronteira superior antes de processar o primeiro cruzamento. O coeficiente simbólico agrega todos os prefixos de suavizações que induzem a mesma partição.

## 2. Transição

Ao processar um cruzamento, introduzimos a nova fronteira \(F'_1,\ldots,F'_n\), adicionamos as conexões correspondentes à suavização \(I\) ou \(E\), e projetamos a partição sobre os terminais superiores e a nova fronteira.

Uma componente que deixa de tocar tanto os terminais superiores quanto a nova fronteira tornou-se um círculo fechado. Cada círculo fechado contribui com:
\[
\delta=-A^2-A^{-2}.
\]
A partição projetada é canonizada renumerando os blocos na ordem dos terminais. Assim, estados que diferem apenas pelos nomes internos dos blocos são identificados.

No fim, o fecho da trança identifica \(T_i\) com \(F_i\). Se o quociente tiver \(k\) componentes, o fator final é \(\delta^{k-1}\).

## 3. Por que a agregação é exata

O futuro do processamento depende apenas de quais terminais atuais estão conectados, não do histórico específico de suavizações que produziu essas conexões. Portanto, dois prefixos com a mesma partição têm exatamente as mesmas transições futuras. Seus coeficientes podem ser somados sem perda de informação.

Para largura fixa \(n\), a chave é uma partição de \(2n\) elementos. Logo, o número de chaves possíveis é limitado pelo número de Bell \(B_{2n}\), independentemente do comprimento da palavra. Isso fornece uma cota de estados para largura fixa, não uma cota polinomial quando \(n\) também cresce.

## 4. Resultados computacionais

O verificador compara a programação dinâmica com a soma de estados da Etapa 460:
- todas as palavras de duas tranças com até 5 cruzamentos;
- todas as palavras de três tranças com até 3 cruzamentos;
- três exemplos mais longos, incluindo uma palavra de duas tranças com 14 cruzamentos.

Cada comparação é feita em aritmética simbólica exata. Os benchmarks registram número máximo de estados vivos, transições e folhas que a enumeração bruta exigiria.

## 5. Complexidade e ressalvas

Para \(n\) fixo, a quantidade de partições possíveis é no máximo \(B_{2n}\); cada cruzamento atualiza cada estado por duas suavizações. O custo por transição inclui manipulação de coeficientes Laurent e canonização de partições. A memória também é limitada pelo número de partições alcançáveis.

O algoritmo não elimina a explosão combinatória em largura: \(B_{2n}\) cresce muito rapidamente. Também não prova que a programação dinâmica será mais rápida em todos os casos; isso depende da quantidade efetiva de partições alcançadas e do custo algébrico.

## 6. Limitações

- Entrada restrita a fechos de tranças.
- Não implementa diagramas planares arbitrários nem uma árvore universal de relações \(L_+,L_-,L_0\).
- A cota \(B_{2n}\) é uma cota superior, não o número efetivamente atingido.
- Os benchmarks pequenos validam exatidão e mostram compressão potencial; não constituem análise de desempenho ampla.
- Nenhuma alegação de novidade é feita; programação dinâmica por estados de conectividade é técnica combinatória conhecida.

## 7. Próxima etapa — 465

Medir sistematicamente a fronteira entre largura e comprimento:
1. calcular \(B_{2n}\) para larguras pequenas;
2. gerar famílias de tranças com comprimento crescente;
3. comparar estados alcançados, tempo e memória com enumeração bruta;
4. investigar ordens de cruzamentos e decomposição por blocos;
5. procurar famílias em que o estado de fronteira satura e famílias em que cresce rapidamente.

## Arquivos

- Verificador: \`scripts/borromean_stage464_frontier_dp.py\`
- Certificado: \`certificados/borromean_stage464_frontier_dp.json\`
- Workflow: \`.github/workflows/borromean-stage464.yml\`

**Status:** homologada após correção da identificação inicial das fronteiras. CI run 49542451418 confirmou 148 comparações exatas; run 49542553062 confirmou novamente os testes e preservou os três benchmarks individualmente. O primeiro run falhou por inicialização incorreta, documentada e corrigida.
