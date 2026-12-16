# Etapa 583-BI — radical de Jacobson e decomposição do módulo de permutação

**Data:** 16/12/2026  
**Grupo:** \(H=S_5\times S_5\), ordem 14.400.  
**Corpo:** \(\mathbb F_2\).  
**Representação:** ação fiel nos 25 pares ordenados.  
**CI final:** [run 49698478376](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49698478376), sucesso.  
**Artefato:** ID \`16953347750\`, nome \`borromean-stage583bi-jacobson-radical-audit\`.  
**SHA-256 do ZIP:** \`b7e7a0f636bde2c5daf34f26d8b766138691037596a6900b109a482cc633ebc8\`.

## 1. Pergunta

Após a Etapa 583-BH, que calculou o módulo de Fox em uma representação fiel de permutação de dimensão 25, a hipótese era que o radical de Jacobson da álgebra de grupo em característica 2 pudesse fornecer informação adicional.

A pergunta desta etapa foi mais precisa: **o radical de Jacobson age de modo não trivial na representação de 25 pontos usada em BH?**

## 2. Decomposição explícita

Seja \(P=\mathbb F_2^5\) a representação natural de permutação de \(S_5\). Como \(5\equiv1\pmod2\), o vetor constante \(\mathbf 1=(1,1,1,1,1)\) não pertence ao subespaço de soma zero

\[
U=\{(x_1,\ldots,x_5):x_1+\cdots+x_5=0\}.
\]

Assim, existe decomposição invariante direta

\[
P=\langle\mathbf1\rangle\oplus U,
\qquad \dim U=4.
\]

A representação de 25 pontos de \(S_5\times S_5\) é \(P\otimes P\), portanto

\[
P\otimes P\cong
\mathbf1\otimes\mathbf1
\oplus \mathbf1\otimes U
\oplus U\otimes\mathbf1
\oplus U\otimes U,
\]

com dimensões \(1,4,4,16\).

## 3. Irredutibilidade certificada por álgebras de matrizes

Na base \(e_1+e_5,\ldots,e_4+e_5\) de \(U\), foram construídas as 120 matrizes de permutação restritas a \(U\). O posto de seu espaço linear gerado em \(M_4(\mathbb F_2)\) é 16. Logo, a álgebra gerada é toda \(M_4(\mathbb F_2)\), e \(U\) é simples como módulo de \(S_5\).

Para \(U\otimes U\), as matrizes tensoriais dos 14.400 pares têm posto linear 256 em \(M_{16}(\mathbb F_2)\). A álgebra gerada é toda \(M_{16}(\mathbb F_2)\), logo \(U\otimes U\) também é simples para \(S_5\times S_5\).

Os dois módulos de dimensão 4 são simples pela mesma certificação de \(U\), e o módulo trivial de dimensão 1 é simples. Portanto, a representação de 25 pontos é soma direta de módulos simples.

## 4. Consequência para o radical

Para qualquer álgebra finito-dimensional \(A\), o radical de Jacobson \(J(A)\) aniquila todo módulo simples. Aplicando isso a \(A=\mathbb F_2[H]\), concluímos:

\[
J(\mathbb F_2[H])\cdot P^{\otimes2}=0.
\]

**Consequência central:** o radical de Jacobson não pode acrescentar informação quando atua através desta representação de 25 pontos. A ausência de efeito não é uma falha do algoritmo; decorre da estrutura semissimples do próprio módulo, apesar de a álgebra de grupo ambiente não ser semissimples.

Essa conclusão impede que se invista em uma filtragem radical da mesma representação esperando obter novas obstruções.

## 5. Reauditoria do módulo de Fox na base decomposta

A mudança de base transforma os triplos de matrizes \(25\times25\) em blocos diagonais de dimensões \(1,4,4,16\). O espaço ambiente dos triplos em coordenadas de bloco tem dimensão

\[
3(1^2+4^2+4^2+16^2)=867.
\]

Foram geradas as mesmas 43.200 translações à esquerda dos três triplos de derivadas dos relatores. O posto calculado foi 296, idêntico ao da Etapa 583-BH. Uma eliminação independente com pivôs na ordem inversa também deu 296.

| Indicador | Resultado |
|---|---:|
| Dimensões dos módulos simples | \(1,4,4,16\) |
| Dimensão ambiente em blocos | 867 |
| Posto da álgebra gerada em \(M_4(\mathbb F_2)\) | 16 |
| Posto da álgebra gerada em \(M_{16}(\mathbb F_2)\) | 256 |
| Translações de relatores | 43.200 |
| Posto do módulo de Fox | 296 |
| Candidatos | 612 |
| Palavras candidatas testadas | 1.836 |
| Candidatos separados | 0 |

Os três relatores e o conjugado \(m_1R_1m_1^{-1}\) foram aceitos. O controle negativo \(m_1\) foi rejeitado. Todas as 1.836 palavras candidatas passaram nos testes de pertinência e as imagens no quociente foram verificadas como identidade.

## 6. Conclusão

A Etapa 583-BI fecha a investigação do radical de Jacobson para a representação de permutação de 25 pontos: o radical atua trivialmente porque o módulo já é soma direta de quatro módulos simples.

O módulo de Fox reescrito em blocos tem posto 296, como antes, e não separa nenhum dos 612 candidatos. Portanto, **não se deve continuar refinando o radical nesta mesma representação**. Para obter informação nova, será necessário mudar o módulo ou a representação, e não apenas mudar a base.

A conclusão permanece limitada: nenhum candidato foi provado pertencente ao fecho normal, nem foi provado automorfismo ou preservação periférica.

## 7. Reprodutibilidade

- Verificador: \`scripts/borromean_stage583bi_radical_annihilation.py\`.
- Workflow: \`.github/workflows/borromean-stage583bi-radical-annihilation.yml\`.
- Entrada exata dos 612 candidatos, compactada e versionada: \`certificados/stage583bg_inputs.txt.gz.b64\`.
- SHA-256 da entrada descompactada: \`819e2bd7e174b803576aa201c905b01dbcd073ad8f4f02fcdd7354744ebfb533\`.
- CI final: run 49698478376.
- Artefato: ID 16953347750; SHA-256 do ZIP registrado no cabeçalho.

A primeira execução falhou porque o runner não conseguiu autenticar a leitura de artefatos históricos de outras execuções. Para eliminar essa dependência externa, os dados exatos dos 612 candidatos foram reconstruídos a partir dos artefatos das Etapas 582 e 583-F, compactados e versionados no repositório. A execução final não depende de baixar artefatos de outras execuções: restaura a entrada versionada, executa os testes e publica o certificado com sucesso.

## 8. Próxima direção

O radical de Jacobson da representação atual está esgotado. A próxima etapa deve procurar um módulo genuinamente não semissimples para o grupo ou para um quociente adequado, ou um quociente finito adicional com informação independente das duas projeções \(S_5\). Antes de construir outro módulo grande, será feita uma auditoria de sua composição e de quais simples podem ser detectados.