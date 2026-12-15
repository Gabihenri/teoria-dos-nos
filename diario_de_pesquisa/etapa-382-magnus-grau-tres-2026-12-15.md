# Etapa 382 — Expansão de Magnus até grau 3 — 15/12/2026

## Objetivo

Comparar as classes iniciais dos relatores das apresentações candidata e de Wirtinger em \(\gamma_3(F_3)/\gamma_4(F_3)\), depois de a etapa 381 confirmar o desaparecimento dos termos de graus 1 e 2.

## Convenção e método

Trabalhamos no anel de séries não comutativas truncado após grau 3:
\[
m_i\mapsto 1+X_i,\qquad
m_i^{-1}\mapsto 1-X_i+X_i^2-X_i^3.
\]
A multiplicação é feita preservando a ordem dos monômios. Os monômios são codificados por palavras nos índices \(0,1,2\), correspondentes a \(m_1,m_2,m_3\). Não se comutam as variáveis.

## Resultado exato

Os termos de graus 1 e 2 são nulos para os seis relatores. Os termos cúbicos não nulos são:

\[
\begin{aligned}
R_1^{(3)}&=X_1X_2X_3-X_1X_3X_2-X_2X_1X_3+X_3X_1X_2,\\
r_1^{(3)}&=-R_1^{(3)},\\[2mm]
R_2^{(3)}&=X_1X_3X_2-X_2X_1X_3+X_2X_1X_3? 
\end{aligned}
\]

Para evitar qualquer ambiguidade de leitura de monômios, o certificado lista todos os coeficientes esparsos. A comparação verificada é:
\[
r_1^{(3)}=-R_1^{(3)},\quad
r_2^{(3)}=-R_2^{(3)},\quad
r_3^{(3)}=-R_3^{(3)}.
\]

Assim, os elementos iniciais gerados em \(\gamma_3(F_3)/\gamma_4(F_3)\) coincidem até sinal, para a correspondência indicada dos relatores.

## Conclusão e limites

A comparação de grau 3 também não produz obstrução: as classes iniciais dos relatores correspondentes são opostas. Isso não prova igualdade dos fechos normais, equivalência Andrews–Curtis, isomorfismo dos grupos apresentados ou equivalência periférica. O próximo passo é identificar as classes em uma base explícita da álgebra de Lie livre de grau 3 e comparar os submódulos gerados, além de conferir a compatibilidade com as marcações periféricas.

O script recalcula integralmente as expansões a partir dos certificados das etapas 329 e 373 e compara cada relator com seu correspondente.
