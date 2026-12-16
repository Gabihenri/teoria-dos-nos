# Etapa 583-BG — módulo de Fox por blocos semissimples em \(S_5\times S_5\)

**Data:** 15/12/2026  
**Quociente:** \(G\to S_5\times S_5\), imagem conjunta completa, ordem 14.400 (Etapa 583-BF).  
**Corpo:** \(\mathbb F_7\).  
**CI principal:** [run 49697056758](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49697056758), sucesso.  
**Auditoria algorítmica independente:** [run 49696797735](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49696797735), sucesso.  
**Artefato principal:** \`borromean-stage583bg-split-group-algebra-fox\`, ID \`16953637062\`.  
**SHA-256 do ZIP:** \`5a3ab341f242852c7ce1b01ddf860bf2232441886b902f1fa6c599250442f553\`.

## 1. Objetivo

A Etapa 583-BF certificou que o produto das duas epimorfias das Etapas 583-BD e 583-BE tem imagem exatamente \(S_5\times S_5\). A álgebra de grupo sobre \(\mathbb F_7\) tem dimensão 14.400. Um cálculo direto na representação regular, com três componentes de derivadas de Fox, envolveria vetores de dimensão 43.200.

A presente etapa substitui essa matriz grande por uma decomposição completa em blocos matriciais simples, preservando a equivalência exata do teste de módulo.

## 2. Decomposição semissimples certificada

Como \(7\nmid |S_5\times S_5|=14.400\), o teorema de Maschke garante semissimplicidade.

Foram construídas sobre \(\mathbb F_7\) as sete representações de Specht indexadas pelas partições de 5:

| Partição | Dimensão |
|---|---:|
| \((5)\) | 1 |
| \((4,1)\) | 4 |
| \((3,2)\) | 5 |
| \((3,1,1)\) | 6 |
| \((2,2,1)\) | 5 |
| \((2,1,1,1)\) | 4 |
| \((1,1,1,1,1)\) | 1 |

A implementação verificou as relações de Coxeter, dimensão 1 do comutante de cada representação e distinção das sete linhas de caracteres nos sete tipos de ciclo de \(S_5\). A soma dos quadrados das dimensões é:

\[
1^2+4^2+5^2+6^2+5^2+4^2+1^2=120.
\]

Logo, obtém-se a decomposição completa de \(\mathbb F_7[S_5]\). Para o produto direto, os pares ordenados dessas representações dão 49 blocos simples:

\[
\mathbb F_7[S_5\times S_5]\cong
\bigoplus_{(\lambda,\mu)}
M_{d_\lambda d_\mu}(\mathbb F_7).
\]

A soma dos quadrados das dimensões dos 49 blocos é 14.400. O maior bloco matricial tem dimensão \(36\times36\), não 14.400.

## 3. Redução exata do módulo de Fox em cada bloco

Mantém-se a convenção de derivadas de Fox à esquerda:

\[
\partial(uv)=\partial u+\rho(u)\partial v.
\]

Em um bloco \(M_d(\mathbb F_7)\), escreva os três vetores de derivadas dos relatores como

\[
r_i=(A_{i1},A_{i2},A_{i3}),\qquad i=1,2,3,
\]

com \(A_{ij}\in M_d(\mathbb F_7)\).

O submódulo à esquerda gerado pelos relatores é formado pelas somas \(X_1r_1+X_2r_2+X_3r_3\), com \(X_i\in M_d(\mathbb F_7)\). Para cada índice de linha de saída, os coeficientes das linhas dos \(X_i\) são livres. Portanto, a pertinência é equivalente a exigir que cada linha concatenada de uma derivada candidata pertença ao espaço gerado pelas \(3d\) linhas

\[
\left(
\operatorname{linha}_k A_{i1}\mid
\operatorname{linha}_k A_{i2}\mid
\operatorname{linha}_k A_{i3}
\right),
\quad i=1,2,3,\quad k=1,\ldots,d.
\]

Assim, cada bloco é reduzido a um espaço de linhas de uma matriz \(3d\times3d\). A implementação usa aritmética exata em \(\mathbb F_7\) e testa todas as linhas de cada vetor candidato em todos os 49 blocos.

## 4. Resultados

Foram reconstruídos os mesmos 612 candidatos da Etapa 583-F. A imagem de cada uma das três palavras de cada candidato foi verificada como identidade nas duas coordenadas \(S_5\), logo também no produto.

| Indicador | Resultado |
|---|---:|
| Candidatos | 612 |
| Blocos simples examinados | 49 |
| Maior bloco | \(36\times36\) |
| Soma dos quadrados das dimensões dos blocos | 14.400 |
| Candidatos separados | 0 |
| Candidatos não separados | 612 |

Os postos dos 49 espaços de linhas estão preservados individualmente no certificado JSON. Variam de 0 a 48; o bloco de dimensão 36 tem posto 48.

## 5. Controles

Passaram em todos os blocos:

- os três relatores definidores;
- o conjugado \(m_1R_1m_1^{-1}\).

O controle negativo \(m_1\) foi rejeitado, como esperado. Isso confirma que o teste não está aceitando indiscriminadamente qualquer vetor.

## 6. Auditoria computacional

Duas implementações de eliminação modular, com organização distinta, produziram certificados JSON byte a byte idênticos:

1. redução incremental por pivôs em dicionário e redução sequencial das linhas candidatas — CI 49696797735, artefato 16953602889;
2. forma escalonada reduzida e verificação vetorizada das coordenadas livres — CI 49697056758, artefato 16953637062.

Uma terceira execução com reutilização dos fluxos de termos de Fox também concluiu com sucesso: CI 49696958649, artefato 16951839296.

O ZIP do artefato principal foi baixado. Seu SHA-256 local coincide com o digest publicado pela CI; o JSON interno foi extraído e validado por parser estrito. O conteúdo JSON do primeiro e do segundo algoritmos foi comparado byte a byte e é idêntico.

## 7. Conclusão e limites

A decomposição semissimples tornou computável o módulo de Fox completo do quociente conjunto \(S_5\times S_5\), sem construir a matriz regular de dimensão 43.200. Mesmo com os 49 blocos simples, nenhum dos 612 candidatos foi separado.

A conclusão é estritamente negativa quanto ao poder de separação deste invariante: **não foi encontrada obstrução de Fox em \(\mathbb F_7[S_5\times S_5]\)** para esses candidatos. Isso não prova que qualquer candidato pertença ao fecho normal completo. Também não prova que os candidatos sejam automorfismos, preservem a estrutura periférica ou admitam realização geométrica.

## 8. Arquivos e reprodutibilidade

- Verificador: \`scripts/borromean_stage583bg_split_group_algebra_fox.py\`.
- Preparação dos candidatos: \`scripts/borromean_stage583bg_prepare_candidates.py\`.
- Workflow: \`.github/workflows/borromean-stage583bg-split-group-algebra-fox.yml\`.
- CI principal: run 49697056758.
- Auditoria independente: run 49696797735.
- Artefato principal: ID 16953637062, digest ZIP registrado no cabeçalho.

## 9. Próxima direção

O módulo conjunto em característica 7 não separou os candidatos. Uma próxima etapa deve mudar a informação algébrica, e não apenas repetir o mesmo teste em mais primos. Duas possibilidades são: construir módulos de Fox sobre extensões/representações não semissimples em característica divisora da ordem do grupo, ou explorar quocientes finitos adicionais cuja imagem conjunta não seja fatorada pelas duas representações \(S_5\) já utilizadas. A escolha deve ser precedida por uma auditoria dos quocientes e de sua capacidade real de distinguir os candidatos.
