# Etapa 381 — Expansão de Magnus de grau 2 e quociente nilpotente de classe 2 — 15/12/2026

## Pergunta

As apresentações candidatas e de Wirtinger podem ser distinguidas já no quociente nilpotente de classe 2? Para responder, calculamos a imagem de cada relator em \(\gamma_2(F_3)/\gamma_3(F_3)\), usando a parte antissimétrica da expansão de Magnus truncada no grau 2.

## Convenção

Usamos \(m_i\mapsto 1+X_i\) e \(m_i^{-1}\mapsto 1-X_i+X_i^2\), descartando termos de grau maior que 2. Como os relatores têm soma de expoentes zero, a parte de grau 1 desaparece. As coordenadas comutadoras são os coeficientes antissimétricos nas posições \((1,2),(1,3),(2,3)\), na base \([m_1,m_2],[m_1,m_3],[m_2,m_3]\).

## Cálculo

Wirtinger:
\[
\begin{pmatrix}
1&1&0\\
-1&0&1\\
0&-1&-1
\end{pmatrix}.
\]

Apresentação candidata:
\[
\begin{pmatrix}
-2&-2&0\\
-1&0&1\\
-4&-1&3
\end{pmatrix}.
\]

Em ambas as matrizes, o posto racional é 2, o máximo divisor comum dos menores 2×2 é 1 e todas as linhas pertencem ao plano inteiro
\[
a-b+c=0.
\]
Como esse plano é um subgrupo saturado de posto 2 e cada rede gerada pelas linhas também é primitiva (gcd dos menores máximos igual a 1), as duas redes coincidem com esse mesmo núcleo.

## Conclusão

O quociente nilpotente de classe 2 não distingue as apresentações: os relatores geram a mesma rede primitiva em \(\gamma_2(F_3)/\gamma_3(F_3)\). Isso é um resultado positivo de compatibilidade de baixo grau, mas não implica igualdade dos fechos normais, isomorfismo dos grupos originais ou equivalência periférica.

O script reproduz as expansões, matrizes, menores e verificações a partir dos certificados de entrada. O certificado versionado é conferido pela CI.
