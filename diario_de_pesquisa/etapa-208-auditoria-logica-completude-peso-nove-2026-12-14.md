# Etapa 208 — Auditoria lógica dos limites modulares e da completude em peso nove — 14/12/2026

## 1. Objetivo

Auditar o que os postos modulares e a família explícita de levantamentos da Etapa 207 realmente permitem concluir. O objetivo é impedir que uma diferença entre postos modulares seja apresentada como dimensão racional sem um certificado de posto superior.

## 2. Notação

Seja \(V_{<9}\) o espaço associativo de palavras de graus zero a oito, \(V_9\) o espaço associativo homogêneo de grau nove, e \(L_9(3)\subset V_9\) a componente de Lie livre, com dimensão 2184.

A matriz de multiplicadores bilaterais, decomposta por blocos, define:
\[
A:\mathbb Z^{21324}\to V_{<9},\qquad
B:\mathbb Z^{21324}\to V_9.
\]
O espaço inicial associativo homogêneo é a imagem das colunas de \(\binom AB\) intersectada com o bloco \(V_9\), isto é, sua dimensão racional é:
\[
\dim J_9=\operatorname{rank}_{\mathbb Q}\binom AB-
\operatorname{rank}_{\mathbb Q}A.
\]
A interseção com Lie depende também do posto da matriz combinada que acrescenta uma base de \(L_9(3)\).

## 3. O que os postos modulares provam

Para uma matriz inteira \(M\), a redução módulo um primo \(p\) satisfaz:
\[
\operatorname{rank}_{\mathbb F_p}(M\bmod p)
\leq \operatorname{rank}_{\mathbb Q}(M).
\]
Assim, os valores reportados na Etapa 207 para \(p=1.000.003\) dão limites inferiores separados:
\[
\begin{aligned}
\operatorname{rank}_{\mathbb Q}(A)&\geq3754,\\
\operatorname{rank}_{\mathbb Q}\binom AB&\geq12888,\\
\operatorname{rank}_{\mathbb Q}(\text{matriz combinada com Lie})&\geq13828.
\end{aligned}
\]
Não se pode subtrair esses limites inferiores para obter uma igualdade para a diferença dos postos. Os três postos racionais podem exceder os respectivos postos modulares em quantidades diferentes. Portanto, o indicador modular 1244 não é, sozinho, uma prova de que \(\dim_{\mathbb Q}(J_9\cap L_9)=1244\).

## 4. O que o posto exato dos levantamentos prova

A Etapa 207 reporta 1944 elementos concretos do fecho normal dos relatores, com termos iniciais em peso nove de posto racional 1244. Como cada um é uma relação efetiva, seus termos iniciais pertencem ao núcleo relevante. Consequentemente:
\[
\boxed{\dim_{\mathbb Q}(J_9\cap L_9)\geq1244.}
\]
Essa é uma cota inferior rigorosa, condicionada à reprodução da eliminação racional reportada para a matriz dos 1944 vetores. Não fornece uma cota superior.

## 5. Certificado que falta

Para fechar a dimensão racional é necessário obter um limite superior independente. Uma estratégia suficiente seria fornecer uma família de relações de dependência racional que certifique que a matriz completa de multiplicadores, após eliminar as coordenadas inferiores, não tem mais direções de Lie no núcleo do que as 1244 já encontradas. Equivalentemente, é preciso certificar os postos racionais exatos relevantes ou construir um certificado de espaço-coluna/aniquilador com dimensão correspondente.

Apenas repetir o cálculo módulo vários primos não basta: vários primos podem fortalecer a evidência e detectar fatores de índice, mas não substituem um certificado racional superior.

Depois de estabelecida a dimensão racional, ainda será necessário comparar a rede integral de levantamentos com o núcleo integral, por exemplo via forma normal de Smith e primitividade. A etapa racional e a etapa integral são questões distintas.

## 6. Estado corrigido

- Dimensão de \(L_9(3)\): 2184, por Witt e enumeração de Lyndon.
- Posto racional reportado dos 1944 levantamentos explícitos: 1244.
- Consequência: pelo menos 1244 dimensões de relações em peso nove.
- Postos da matriz completa: somente limites inferiores modulares na evidência atualmente registrada.
- Dimensão exata de \(J_9\cap L_9\): não estabelecida.
- Forma de Smith e torção: não calculadas.
- Estrutura de \(G_9/G_{10}\): em aberto.

## 7. Próxima etapa

Etapa 209 — construir e auditar um certificado racional superior para a interseção em peso nove. Se a dimensão racional não puder ser fechada, registrar explicitamente o obstáculo e avançar por uma estratégia algébrica alternativa, sem converter evidência modular em prova.
