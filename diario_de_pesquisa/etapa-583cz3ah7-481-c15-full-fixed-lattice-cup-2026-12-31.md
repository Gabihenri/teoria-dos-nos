# Etapa 583-CZ.3-AH.7.481-C15 — funcional de restrição na rede fixa integral

**Data:** 31/12/2026  
**Verificador:** \`verificadores/ah7481_c15_full_fixed_lattice_cup.py\`

## 1. Rede fixa completa

Para cada involução \(H_i\), a rede de translações fixas é
\[
\Lambda_i^+=\ker(H_i-I)\cap\mathbb Z^4.
\]
As bases integrais são:
- M1: \(e_3,e_4\);
- M2: \(e_2,e_3\);
- M3: \(e_2,e_3\).

Em todos os casos, \(a_i\) é o primeiro vetor da base. O subgrupo \(\langle g,T(b)\rangle\), para \(b\in\Lambda_i^+\) independente de \(a_i\), é \(\mathbb Z^2\).

## 2. Funcional de restrição

Defina \(p=x(a_i)/2\), \(q=y(a_i)/2\). Para \(b\in\Lambda_i^+\), a avaliação do produto cup na base \((g,T(b))\) é
\[
\ell_i(b)=p\,y(b)-q\,x(b).
\]
A avaliação é linear em \(b\), logo determina um funcional integral sobre a rede fixa completa.

Nas bases acima, os vetores de coordenadas de \(\ell_i\) são:
\[
\ell_1=(0,1),\qquad
\ell_2=(0,-2),\qquad
\ell_3=(0,2).
\]
Consequentemente, as imagens são \(\mathbb Z,2\mathbb Z,2\mathbb Z\), respectivamente.

## 3. Consequência

A restrição é primitiva em M1 e divisível por dois em M2 e M3. Isso é uma distinção integral que não aparecia ao considerar apenas a existência de uma direção fixa independente.

**Demonstrado:** bases integrais de \(\Lambda_i^+\), funcional de restrição e ideais-imagem.

**Não concluído:** a coordenada torsional global de \(x_1\smile x_2\). A restrição a subgrupos não substitui a identificação da classe no grupo total \(H^2(M_i;\mathbb Z)\).
