# Etapa 403 — Quociente nilpotente de classe 3 — 15/12/2026

## Objetivo

Comparar as duas apresentações do grupo do enlace de Borromeano no quociente de classe 3, isto é, módulo \(\gamma_4(F_3)\), usando a marcação comum provisória já empregada na Etapa 402.

## Método exato

Calculamos a expansão de Magnus em \(\mathbb Z\langle\!\langle X_1,X_2,X_3\rangle\!\rangle\), truncada no grau 3:
\[
x_i\mapsto 1+X_i,\qquad x_i^{-1}\mapsto 1-X_i+X_i^2-X_i^3.
\]
Os termos de graus 1 e 2 dos cinco relatores são nulos. Portanto, os relatores pertencem a \(\gamma_3(F_3)\), e suas partes homogêneas de grau 3 representam suas classes em \(\gamma_3(F_3)/\gamma_4(F_3)\).

Usamos a base integral de Hall-Lyndon
\[
\begin{aligned}
&[X_1,[X_1,X_2]],\ [X_1,[X_1,X_3]],\ [[X_1,X_2],X_2],\ [[X_1,X_2],X_3],\\
&[X_1,[X_2,X_3]],\ [[X_1,X_3],X_3],\ [X_2,[X_2,X_3]],\ [[X_2,X_3],X_3],
\end{aligned}
\]
com convenção \([A,B]=AB-BA\). O menor pivô escolhido tem determinante \(-1\), certificando que a conversão para coordenadas Hall é integral e unimodular.

## Coordenadas obtidas

Denotando por \(A,B\) os dois relatores semissimpliciais, suas linhas Hall são
\[
A=(0,0,0,1,0,0,0,0),
\]
\[
B=(0,-1,0,-1,1,0,0,0).
\]

Os três relatores candidatos do fecho da trança têm linhas
\[
C_1=(0,1,0,0,-1,0,0,0),\quad
C_2=(0,-1,0,-1,1,0,0,0),\quad
C_3=(0,0,0,1,0,0,0,0).
\]

Logo, há identidades integrais exatas:
\[
C_1=-A-B,\qquad C_2=B,\qquad C_3=A.
\]
E reciprocamente \(A=C_3\), \(B=C_2\). Portanto, os dois conjuntos geram exatamente o mesmo subgrupo de relações em \(\gamma_3(F_3)/\gamma_4(F_3)\), sob a marcação comum usada no cálculo.

## Conclusão

As duas apresentações determinam o mesmo quociente nilpotente marcado de classe 3:
\[
F_3/\big(\gamma_4(F_3)\,\langle\!\langle R\rangle\!\rangle\big)
\cong
F_3/\big(\gamma_4(F_3)\,\langle\!\langle C\rangle\!\rangle\big).
\]
A relação central tem posto 2 e é primitiva (fatores de Smith não triviais ausentes). Assim, o terceiro nível inferior central resultante é livre abeliano de posto \(8-2=6\), sem torção.

**Este é um resultado mais forte que a coincidência dos fatores de Smith:** os reticulados de relações coincidem exatamente na mesma base marcada.

## Limitações

- A marcação da apresentação do fecho da trança continua provisória.
- A igualdade dos quocientes nilpotentes de classe 3 não prova isomorfismo dos grupos completos.
- Ainda não foi estabelecida a igualdade dos fechos normais no grupo livre nem a equivalência geométrica dos pares periféricos.

## Reprodutibilidade

- Script: `scripts/borromean_stage403_class3_nilpotent_quotients.py`.
- Certificado: `certificados/borromean_stage403_class3_nilpotent_quotients.json`.
- Workflow: `.github/workflows/borromean-stage403.yml`.

**Classificação:** igualdade exata dos reticulados de relações no terceiro quociente central inferior, sob a marcação comum; nenhuma conclusão sobre os grupos completos.
