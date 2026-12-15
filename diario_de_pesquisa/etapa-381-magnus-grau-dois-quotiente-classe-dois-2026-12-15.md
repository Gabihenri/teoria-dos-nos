# Etapa 381 — Auditoria da expansão de Magnus de grau 2 — 15/12/2026

## Correção importante

A primeira versão do cálculo adicionava indevidamente o termo \(X_i^2\) também ao fator positivo \(m_i\mapsto 1+X_i\). Esse termo pertence apenas ao inverso \(m_i^{-1}\mapsto 1-X_i+X_i^2\). A verificação automatizada detectou a inconsistência entre a matriz calculada e o certificado. As matrizes preliminares divulgadas na primeira versão desta etapa estavam incorretas e ficam expressamente substituídas pelo resultado abaixo.

## Convenção correta

Calculamos a expansão truncada até grau 2 em \(\mathbb Z\langle X_1,X_2,X_3\rangle\), com
\[
m_i\mapsto 1+X_i,\qquad
m_i^{-1}\mapsto 1-X_i+X_i^2.
\]
A parte antissimétrica do termo quadrático dá as coordenadas em \(\gamma_2(F_3)/\gamma_3(F_3)\).

## Resultado corrigido

Para os três relatores de Wirtinger e os três relatores da apresentação candidata, o termo linear e todo o termo quadrático são nulos. Portanto, todos os seis relatores pertencem a \(\gamma_3(F_3)\), e suas imagens em \(\gamma_2(F_3)/\gamma_3(F_3)\) são zero.

As duas apresentações coincidem nesse invariante de grau 2 de forma trivial: nenhuma das duas fornece uma relação não nula no primeiro quociente comutador.

## Interpretação

Não há obstrução de classe 2. Isso não implica igualdade dos fechos normais nem isomorfismo dos grupos. A próxima comparação natural é a expansão de Magnus de grau 3, isto é, as imagens dos relatores em \(\gamma_3(F_3)/\gamma_4(F_3)\).

O script e o certificado foram corrigidos para usar a expansão de Magnus adequada, distinguindo os fatores positivos e inversos.
