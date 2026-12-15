# Etapa 384 — Magnus exponencial e grau 4 — 15/12/2026

## Objetivo

Comparar os relatores de Wirtinger com os relatores candidatos da etapa 373 além do primeiro termo não nulo de grau 3, usando a correspondência \(R_i\leftrightarrow r_i\).

## Método e cuidado

A substituição clássica \(m_i\mapsto1+X_i\) não garante que os termos homogêneos superiores sejam primitivos na álgebra tensorial. Para obter componentes de Lie, usamos a expansão exponencial (Malcev)
\[
m_i\mapsto\exp(X_i),\qquad m_i^{-1}\mapsto\exp(-X_i).
\]
O produto é truncado no grau 4. Como os termos de graus 1 e 2 dos seis relatores são nulos, os componentes de graus 3 e 4 do logaritmo coincidem com os componentes homogêneos correspondentes do produto até o grau considerado.

## Base de Lyndon de grau 4

Com \(X_1<X_2<X_3\), a base padrão de comprimento 4 é
\[
\begin{aligned}
&0001,0002,0011,0012,0021,0022,0102,0111,0112,\\
&0121,0122,0211,0212,0221,0222,1112,1122,1222.
\end{aligned}
\]
Sua dimensão é 18.

## Comparação após inversão

Os termos de grau 3 reproduzem as coordenadas da etapa 383. Alinhando esses termos, substituímos cada candidato \(r_i\) por \(r_i^{-1}\). As diferenças nas coordenadas logarítmicas de grau 4 são:
\[
\begin{aligned}
R_1-\log(r_1^{-1}) &: -e_{0021}+e_{0122},\\
R_2-\log(r_2^{-1}) &: -e_{0211}-e_{0221},\\
R_3-\log(r_3^{-1}) &: e_{0122}+3e_{0212}+2e_{0221}.
\end{aligned}
\]
A notação representa diferenças entre coordenadas de logaritmos, não subtração literal de elementos do grupo.

As três diferenças são não nulas e independentes. Suas coordenadas são inteiras; o máximo divisor comum dos menores maximais é 1. Logo, geram uma rede primitiva de posto 3 no reticulado de grau 4.

## Conclusão e limites

As palavras específicas não coincidem até inversão no grau 4 sob a identificação fixa dos geradores. Há discrepância explícita nos três pares correspondentes.

Isso não é uma obstrução à equivalência das apresentações sob conjugação, transformações de Nielsen ou Andrews–Curtis. Não prova desigualdade dos fechos normais, nem decide isomorfismo dos grupos ou equivalência periférica. A etapa seguinte deve testar se as diferenças podem ser explicadas por conjugação e mudanças de relatores compatíveis com o fecho normal.

O script e o certificado usam aritmética racional exata, reconstrução da base de Lyndon e cálculo dos menores maximais.

## Errata de transcrição

A primeira execução do workflow identificou uma transcrição incorreta dos índices de duas coordenadas no vetor esperado do teste. A base e o cálculo exato não foram alterados; corrigimos os índices para \(0122\) e \(0211\), conforme a ordem publicada da base de Lyndon. A execução final deve validar o certificado corrigido.
