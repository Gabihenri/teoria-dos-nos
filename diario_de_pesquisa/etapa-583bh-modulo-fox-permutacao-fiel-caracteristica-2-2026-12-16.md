# Etapa 583-BH — módulo de Fox em característica 2 pela ação fiel de \(S_5\times S_5\)

**Data:** 16/12/2026  
**Quociente de grupo:** \(H=S_5\times S_5\), ordem 14.400, certificado na Etapa 583-BF.  
**Corpo:** \(\mathbb F_2\).  
**Representação:** ação de \(H\) nos 25 pares ordenados \(\{1,\ldots,5\}\times\{1,\ldots,5\}\).  
**CI final:** [run 49697729781](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49697729781), sucesso.  
**Artefato:** ID \`16954057154\`, nome \`borromean-stage583bh-mod2-permutation-fox-module\`.  
**SHA-256 do ZIP:** \`5591d4cc8e57423dfa447c33dab486d54bf347d29b78cb9931a4d89237080578\`.

## 1. Motivação

Na Etapa 583-BG, o módulo de Fox sobre \(\mathbb F_7[S_5\times S_5]\) foi decomposto em 49 blocos semissimples. Nenhum dos 612 candidatos foi separado.

Nesta etapa, mudamos a característica para 2, que divide a ordem de \(H\). A álgebra de grupo deixa de ser semissimples pelo teorema de Maschke. Em vez de tentar reduzir diretamente a álgebra regular de dimensão 14.400, usamos uma representação de permutação de dimensão 25.

## 2. Ação de grupo e dimensão do espaço

As duas representações \(S_5\) das Etapas 583-BD e 583-BE definem a ação coordenada

\[
(\sigma,\tau)\cdot(a,b)=(\sigma(a),\tau(b)).
\]

Essa ação é fiel: se um par \((\sigma,\tau)\) fixa todos os 25 pares, então \(\sigma\) e \(\tau\) fixam cada elemento de \(\{1,\ldots,5\}\), logo são identidades. A imagem tem, portanto, exatamente \(120^2=14.400\) elementos.

A representação matricial correspondente tem dimensão 25. Os três componentes de derivadas de Fox são matrizes \(25\times25\), e o espaço ambiente dos triplos tem dimensão

\[
3\cdot25^2=1.875.
\]

## 3. Módulo e critério de obstrução

Mantemos a convenção à esquerda:

\[
\partial(uv)=\partial u+\rho(u)\partial v.
\]

Para cada relator definidor \(R_i\), calculamos o triplo de matrizes

\[
D(R_i)=\left(\rho_*(\partial_1R_i),
\rho_*(\partial_2R_i),
\rho_*(\partial_3R_i)\right).
\]

Aqui \(\rho_*\) é a extensão linear da representação de grupo às combinações formais de elementos de \(H\). O subespaço testado é

\[
\mathcal M=
\operatorname{span}_{\mathbb F_2}
\{\,\rho(h)D(R_i):h\in H,\ i=1,2,3\,\}
\subseteq M_{25}(\mathbb F_2)^3.
\]

Se uma palavra \(w\) pertence ao fecho normal dos relatores, então seu triplo de derivadas deve pertencer a \(\mathcal M\). Portanto, a não pertinência seria uma obstrução válida. A pertinência, por outro lado, não prova que \(w\) pertence ao fecho normal.

## 4. Cálculo exato

Foram examinadas as 14.400 transformações de grupo para cada um dos três relatores, totalizando 43.200 linhas orbitais. Os triplos matriciais foram codificados como inteiros bit-packed de 1.875 bits, e a eliminação foi realizada por XOR exato em \(\mathbb F_2\).

| Indicador | Resultado |
|---|---:|
| Ordem do grupo | 14.400 |
| Dimensão do espaço ambiente | 1.875 |
| Linhas orbitais geradas | 43.200 |
| Posto do módulo | 296 |
| Candidatos | 612 |
| Palavras candidatas verificadas | 1.836 |
| Candidatos separados | 0 |

O posto 296 foi reproduzido por uma segunda eliminação com pivôs na ordem inversa. As duas bases concordaram na pertinência de todas as 1.836 palavras candidatas.

## 5. Verificações e controles

- Os três relatores definidores foram verificados como identidade no quociente \(S_5\times S_5\).
- As 1.836 palavras candidatas foram verificadas como identidade no quociente conjunto.
- A identidade fundamental de Fox foi verificada para os três relatores e as 1.836 palavras candidatas: 1.839 verificações.
- Os três relatores e o conjugado \(m_1R_1m_1^{-1}\) foram aceitos como controles positivos.
- O controle negativo \(m_1\) foi rejeitado pelo módulo.

A CI final concluiu com sucesso. O artefato foi baixado; o SHA-256 local coincidiu com o digest publicado. O JSON foi extraído e validado. O certificado registra posto 296 nas duas ordens de pivôs e concordância em 1.836 testes de pertinência.

## 6. Conclusão e limites

A ação de permutação fiel de 25 pontos fornece um módulo de Fox em característica 2 que não depende da semissimplicidade da álgebra de grupo. O módulo obtido tem posto 296 no espaço ambiente de dimensão 1.875.

**Nenhum dos 612 candidatos foi separado.** Isso significa apenas que esta representação modular específica não fornece uma obstrução para esses candidatos. Não demonstra pertinência ao fecho normal, não demonstra que os candidatos sejam automorfismos e não estabelece preservação periférica.

O resultado complementa a Etapa 583-BG: duas abordagens distintas — blocos semissimples em característica 7 e ação modular em característica 2 — não separaram os candidatos.

## 7. Reprodutibilidade

- Verificador: \`scripts/borromean_stage583bh_mod2_permutation_module.py\`.
- Preparação dos candidatos: \`scripts/borromean_stage583bg_prepare_candidates.py\`.
- Workflow: \`.github/workflows/borromean-stage583bh-mod2-permutation-module.yml\`.
- CI final: run 49697729781.
- Artefato: ID 16954057154, SHA-256 registrado no cabeçalho.

A primeira execução do workflow não encontrou os arquivos de entrada porque a etapa de preparação depende dos artefatos históricos das Etapas 582 e 583-F. O workflow foi corrigido para baixar explicitamente esses dois artefatos. A execução final acima contém os downloads, a preparação, o cálculo, a auditoria e o upload do certificado, todos concluídos com sucesso.

## 8. Próxima direção

A próxima etapa deve explorar uma estrutura modular mais fina, por exemplo a filtragem pelo radical de Jacobson do módulo em característica 2 ou uma representação de permutação com estabilizadores diferentes. Antes de escalar, será necessário demonstrar que a nova construção acrescenta informação que não está contida no módulo de dimensão 25 aqui calculado. Não se deve interpretar a ausência de separação como evidência de que os candidatos são relações verdadeiras.
