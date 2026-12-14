# Etapa 93 — Significado dos parâmetros de coeficientes do kht++ — 14/12/2026

## 1. Descoberta documental

A página do atlas de \(T_b\) apresenta várias seções de resultados identificadas por opções como \(-c0\), \(-c2\), \(-c3\), \(-c5\), \(-c7\) e \(-c11\). A leitura isolada dos títulos poderia sugerir diferentes versões diagramáticas. Essa interpretação está errada.

A documentação oficial do kht++, arquivo \texttt{docs/Options.md}, seção “Coefficients”, define:
- \(-c0\): cálculo sobre \(\mathbb Q\), corpo dos racionais;
- \(-c2\): cálculo sobre \(\mathbb Z/2\mathbb Z=\mathbb F_2\);
- \(-c3\): cálculo sobre \(\mathbb F_3\);
- \(-c5\): cálculo sobre \(\mathbb F_5\);
- \(-c7\): cálculo sobre \(\mathbb F_7\);
- \(-c11\): cálculo sobre \(\mathbb F_{11}\).

Fonte de código/documentação:
https://github.com/cbz20/khtpp/blob/main/docs/Options.md

O parser em \texttt{sources/main.cpp}, no tratamento da opção \texttt{-c}, valida os valores contra a lista de coeficientes suportados e os adiciona à lista de corpos de cálculo.

Fonte:
https://github.com/cbz20/khtpp/blob/main/sources/main.cpp

## 2. Advertência sobre os racionais

A própria documentação alerta que a implementação de números racionais é experimental e que os resultados não devem ser considerados confiáveis em geral, especialmente para cálculos grandes, devido à ausência de verificação de overflow inteiro.

Isso não invalida automaticamente todos os dados \(-c0\), mas exige cautela: um resultado sobre \(\mathbb Q\) não deve ser tratado como certificado confiável sem uma verificação independente ou sem conferir qual corpo foi efetivamente usado na tabela publicada.

## 3. Consequência para o atlas de T_b

As seções \(-c0\), \(-c2\), \(-c3\), \(-c5\), \(-c7\) e \(-c11\) são cálculos do invariante com coeficientes em corpos distintos. Não são seis diagramas de \(T_b\), seis rotações, seis escolhas de puncture ou seis parametrizações da fronteira.

As diferenças de símbolos e resultados entre as seções devem ser interpretadas à luz da mudança do corpo de coeficientes e, quando indicado na própria página, também da versão do programa que gerou o arquivo. Por exemplo, os registros \(-c0\) e \(-c3\) indicam kht++ v0.1-18-g2cfd40e, enquanto \(-c2\) foi gerado por v0.1-23-ga307146. Não se deve atribuir diferenças entre resultados somente ao corpo sem controlar também a versão do software.

## 4. Correção interpretativa

Fica explicitamente registrado:
- os sufixos \(-c_i\) não codificam ações sobre os quatro endpoints;
- não podem ser usados para determinar a permutação dos punctures;
- não fornecem a matriz de \(\operatorname{Mod}(S^2_{4,*})\);
- a busca pela rotação geométrica deve continuar usando a palavra Morse, o diagrama do tangle e a identificação da fronteira, não os rótulos de coeficientes.

## 5. Estado da investigação

**Confirmado:** semântica de cada opção de coeficientes pela documentação oficial e pelo parser do kht++.

**Confirmado:** a implementação racional é marcada pelos autores do software como experimental.

**Não determinado:** qual cálculo/corpo foi usado em cada entrada específica da Tabela 2 de KWZ24, além do que a nota e o banco de dados original explicitamente informarem.

**Não determinado:** a rotação espacial e o mapa entre os punctures.

Sem alegação de novidade.
