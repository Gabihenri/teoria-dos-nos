# Etapa 509 — invariância de Massey sob mudança da árvore geradora — 15/12/2026

## Pergunta
O vetor orientado (1,0,-1) da Etapa 508 depende da árvore geradora usada para fixar o gauge das três cocycles meridianas?

## Construção
A nova árvore é obtida por Kruskal na ordem reversa das arestas globais, mantendo a orientação original de cada aresta. Ela tem 127 arestas e é exigido que seja distinta da árvore canônica.

Para cada cociclo u_i da Etapa 506, construímos uma função inteira f_i nos vértices, com f_i(root)=0 em cada componente da árvore, propagada pelas arestas da árvore alternativa. Definimos:

    u_i_alt = u_i_canonical - delta(f_i).

Assim, u_i_alt representa a mesma classe integral de cohomologia, permanece fechado e zera em todas as arestas da nova árvore.

## Recálculo
Com as três novas cocycles:
1. Recalculamos u1 cup u2 e u2 cup u3.
2. Resolvemos novamente delta P12 = u1 cup u2 e delta P23 = u2 cup u3 sobre os inteiros.
3. Construímos M_alt = u1_alt cup P23_alt + P12_alt cup u3_alt.
4. Verificamos dM_alt=0 em todos os 576 tetraedros.
5. Avaliamos M_alt nos ciclos de fronteira orientados ambientalmente, provenientes da Etapa 437.

## Critério de aprovação
A etapa só passa se a árvore for realmente distinta, as transformações forem cobordos integrais explícitos, ambas as primitivas forem integrais e o vetor assinado na ordem (m1,m2,m3) continuar exatamente (1,0,-1).

## Limites
A mudança de gauge é uma segunda escolha de árvore sobre o mesmo modelo semissimplicial; não constitui triangulação independente. Os representantes e primitivas podem mudar, mas a avaliação da classe deve permanecer. Status inicial: aguardando CI.

## Resultado e homologação
A execução `49604652811` terminou com **success**. O artefato `borromean-stage509-alternate-tree-gauge-massey`, ID `16910227428`, foi baixado e inspecionado.

A árvore reversa de Kruskal é distinta da árvore canônica; ambas têm 127 arestas. Para cada classe meridiana foi construída uma função inteira nos 128 vértices, e as três novas cocycles satisfazem exatamente (u_i^{alt}=u_i^{can}-delta f_i). Elas são fechadas e se anulam em todas as arestas da árvore alternativa.

As equações definidoras foram resolvidas novamente:
- (P_{12}): primitiva integral, denominador 1; produto cup com 14 coeficientes triangulares não nulos.
- (P_{23}): primitiva integral, denominador 1; produto cup com 42 coeficientes triangulares não nulos.

O novo representante de Massey tem 14 coeficientes triangulares não nulos e é fechado nos 576 tetraedros. As avaliações ambientais são ((0,1,-1)) na ordem ((m_2,m_1,m_3)), isto é:
[
oxed{(1,0,-1)}
]
na ordem meridiana de Wirtinger ((m_1,m_2,m_3)). O vetor coincide exatamente com a Etapa 508, embora os hashes dos representantes e das primitivas sejam diferentes.

SHA-256 do ZIP: `be8b532c83f4c5dcd9b020b040cdc09028d1b6c3f84c50eaabdb267e386bfbfc`. SHA-256 do JSON: `a03586cce84fda3c7e3ab381818796c511de4ed48e8045f4203d1cae574f178b`.

Certificado-resumo versionado: `certificados/borromean_stage509_alternate_tree_gauge_massey.json`.
