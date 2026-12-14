# Normalização absoluta da graduação na inclinação zero

**Autor:** Leandro Sabino dos Santos  
**Data:** 14/12/2026  
**Estado:** normalização extraída do Teorema 6.16; fórmula de comparação transversal identificada; ação do estabilizador ainda não calculada.

## 1. Dado absoluto que faltava explicitar

A Seção 6.3 de *Thin links and Conway spheres* constrói uma graduação absoluta \(\delta\) para as curvas especiais e racionais. Para cada curva linear \(\gamma\), os autores obtêm:
\[
\delta_-(\gamma)\in\mathbb Z,\qquad
\delta_{|}(\gamma)\in\mathbb Z+\frac12.
\]
Na definição da decoração associada à linha \(c(\gamma)\), a convenção é:
\[
g(c(\gamma))=
\begin{cases}
\delta_-(\gamma),&s(\gamma)\ne0,\\[2mm]
\delta_{|}(\gamma)-\frac12,&s(\gamma)=0.
\end{cases}
\]
Portanto, para a componente especial \(\mathbf s_{2n}(0)\), a decoração inteira relevante é
\[
\boxed{g(\mathbf s_{2n}(0))=\delta_{|}(\mathbf s_{2n}(0))-\frac12.}
\]
Esse deslocamento de meia unidade é parte da normalização adotada pelos autores e não pode ser omitido ao comparar graduações absolutas.

## 2. Comparação com inclinação transversal

O Lema 6.7 calcula a graduação de Floer entre duas curvas lineares de inclinações distintas em termos de \(\delta_-\) e \(\delta_{|}\). Por exemplo, na ordem cíclica em que a curva de inclinação zero precede uma curva de inclinação positiva, a expressão é:
\[
\delta(\gamma_0,\gamma_t)
=\delta_-(\gamma_t)-\delta_{|}(\gamma_0)-\frac12,
\qquad t>0.
\]
Assim, uma curva de teste transversal pode medir \(\delta_{|}(\gamma_0)\), desde que sua própria graduação absoluta e a ordem das inclinações estejam fixadas.

## 3. Por que isso ainda não calcula o efeito de \(D\)

O twist
\[
D=\begin{pmatrix}1&2\\0&1\end{pmatrix}
\]
fixa a inclinação zero. Logo, \(\gamma_0\) e \(D(\gamma_0)\) têm a mesma inclinação, e o Lema 6.7 — que exige inclinações diferentes — não pode ser aplicado diretamente ao par.

A comparação correta é equivariar também uma curva de teste transversal:
\[
(\gamma_0,\eta_t)\longmapsto(D\gamma_0,D\eta_t).
\]
É necessário, então, conhecer a transformação da decoração absoluta da curva de teste e identificar os geradores de Floer correspondentes. A naturalidade não graduada, isoladamente, não fornece essa transformação.

## 4. Redução concreta

Para decidir se \(D\) estabiliza graduadamente \(\mathbf s_{2n}(0)\), basta determinar o inteiro
\[
\Delta_D(n):=
g(D\mathbf s_{2n}(0))-g(\mathbf s_{2n}(0)).
\]
Pela normalização acima,
\[
\Delta_D(n)=
\delta_{|}(D\mathbf s_{2n}(0))
-\delta_{|}(\mathbf s_{2n}(0)).
\]
Se a classificação graduada também exigir a graduação quântica além de \(\delta\), deve-se calcular o deslocamento correspondente e não inferi-lo apenas de \(\Delta_D(n)\).

**Critério:** \(\Delta_D(n)=0\) é necessário para igualdade da decoração \(\delta\) da componente; não é, sem verificar os demais dados graduados e possíveis permutações, uma prova suficiente de igualdade como curva bigraduada.

## 5. Auditoria

- O Teorema 6.16 fornece uma construção de dados de linhas graduadas; não afirma que a aplicação de classificação seja injetiva.
- O Lema 6.7 compara inclinações distintas; não compara diretamente uma curva com sua imagem por um elemento que fixa a inclinação.
- A normalização em inclinação zero usa \(\delta_{|}-1/2\), e não \(\delta_-\).
- Não foi deduzido qualquer valor para \(\Delta_D(n)\).

## 6. Fonte primária

Kotelskiy, A.; Watson, L.; Zibrowius, C. “Thin links and Conway spheres”. *Compositio Mathematica* 160 (2024), Seção 6.2, Lema 6.7; Seção 6.3, especialmente a construção anterior ao Teorema 6.16. DOI: https://doi.org/10.1112/S0010437X24007152.
