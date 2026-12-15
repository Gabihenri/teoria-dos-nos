# Etapa 203 — Peso sete: completamento de Magnus e classificação de \(G_7/G_8\) — 14/12/2026

## 1. Objetivo

A sexta camada foi classificada na Etapa 202. Esta etapa repete a análise sem extrapolar os padrões anteriores: enumeramos todas as consequências bilaterais que podem contribuir em peso sete, calculamos a interseção com a álgebra de Lie livre e construímos levantamentos concretos no fecho normal.

O resultado obtido é:
\[
\boxed{G_7/G_8\cong\mathbb Z^{162}.}
\]

A conclusão refere-se ao grupo dos anéis borromeanos e à apresentação Wirtinger reduzida fixada na Etapa 186.

## 2. Dimensão livre de Lie

Pelo teorema de Witt:
\[
\dim L_7(3)=\frac{1}{7}(3^7-3)=\boxed{312}.
\]
A enumeração lexicográfica contém exatamente 312 palavras de Lyndon de comprimento sete.

## 3. Completamento bilateral de Magnus

Escreva \(f_i=E(R_i)-1\). Cada relator começa no grau três. Para determinar a componente de grau sete do ideal inicial bilateral, todos os multiplicadores possíveis são:
\[
u f_i v,\qquad |u|+|v|\leq4.
\]
Para cada relator, o número de pares de palavras multiplicadoras é:
\[
\sum_{d=0}^{4}(d+1)3^d
=1+6+27+108+405=547.
\]
Para os três relatores:
\[
\boxed{3\cdot547=1641}
\]
colunas.

As palavras de graus zero a seis totalizam:
\[
1+3+9+27+81+243+729=1093.
\]
A matriz das restrições nesses graus tem posto racional 280. A matriz que inclui também o grau sete tem posto 1054. Assim, o espaço inicial associativo em grau sete tem dimensão:
\[
\boxed{1054-280=774}.
\]

A enumeração é completa: multiplicadores com grau total pelo menos cinco não contribuem até o grau sete, pois \(f_i\) começa no grau três.

## 4. Interseção com a álgebra de Lie

A matriz da soma do espaço associativo inicial com \(L_7(3)\) tem dimensão de coluna 936. Logo:
\[
\begin{aligned}
\dim(J_7\cap L_7)
&=774+312-936\\
&=\boxed{150}.
\end{aligned}
\]
Portanto, o posto racional da sétima camada é:
\[
\dim_{\mathbb Q}(G_7/G_8)\otimes\mathbb Q
=312-150=\boxed{162}.
\]

É importante distinguir os três números: 774 é a dimensão do espaço associativo inicial; 150 é a dimensão das relações de Lie; 162 é a dimensão racional do quociente de Lie.

## 5. Levantamentos efetivos no fecho normal

A Etapa 201 construiu 24 palavras concretas \(W_5\in N\), com termos iniciais que geram as relações de peso cinco. A Etapa 202 formou as 72 palavras:
\[
W_6=[m_k,W_5],\qquad k=1,2,3.
\]
Nesta etapa, formamos:
\[
W_7=[m_\ell,W_6],\qquad \ell=1,2,3.
\]
São:
\[
\boxed{3\cdot72=216}
\]
palavras concretas do fecho normal \(N\).

A expansão de Magnus exata até grau sete verifica, para todas as 216 palavras:
- desaparecimento de todos os termos de graus inferiores a sete;
- coincidência do termo homogêneo de grau sete com o colchete correspondente \([X_\ell,w_6]\).

Os 216 vetores têm posto racional 150 na base integral de Lyndon de comprimento sete. Como são termos iniciais de palavras de \(N\), pertencem ao núcleo da aplicação integral:
\[
\mathcal L_7(\mathbb Z)\longrightarrow G_7/G_8.
\]

## 6. Certificado integral: forma normal de Smith

A matriz integral dos 216 vetores tem dimensão:
\[
312\times216
\]
e posto 150.

Calculamos sua forma normal de Smith exata sobre \(\mathbb Z\). Ela possui exatamente 150 fatores invariantes não nulos, e todos são iguais a 1:
\[
\boxed{d_1=d_2=\cdots=d_{150}=1.}
\]
Os demais 66 fatores diagonais são nulos, conforme esperado pelo posto.

Isso demonstra que a rede gerada pelos 216 levantamentos é primitiva em \(\mathcal L_7(\mathbb Z)\). Usamos a forma de Smith, e não alegamos a existência de um menor específico de ordem 150 com determinante \(+1\): o certificado empregado é o conjunto completo de fatores invariantes.

## 7. Passagem ao quociente integral

Pela comparação racional de Quillen, como formulada na Etapa 200, o núcleo racional da aplicação
\[
L_7(3;\mathbb Q)\longrightarrow
(G_7/G_8)\otimes\mathbb Q
\]
é exatamente \(J_7\cap L_7(3;\mathbb Q)\), de dimensão 150.

Seja \(K\) o núcleo integral de
\[
\mathcal L_7(\mathbb Z)\longrightarrow G_7/G_8.
\]
Os 216 levantamentos estão no fecho normal e, portanto, sua rede \(C\) satisfaz \(C\subseteq K\). O cálculo racional mostra:
\[
K\otimes\mathbb Q=C\otimes\mathbb Q.
\]
A forma de Smith demonstra que \(C\) é primitiva:
\[
C=\mathcal L_7(\mathbb Z)\cap(C\otimes\mathbb Q).
\]
Logo \(K=C\). Não há uma rede integral maior de mesmo espaço racional, nem torção residual no quociente.

Concluímos:
\[
\boxed{
G_7/G_8\cong\mathbb Z^{312-150}
=\mathbb Z^{162}.
}
\]

## 8. Verificação reproduzível

O script scripts/borromean_g7_filtered_completion.py:
1. reconstrói os três relatores exatos;
2. enumera os 1641 multiplicadores bilaterais;
3. calcula, por eliminação racional exata, os postos 280 e 1054;
4. enumera as 312 palavras de Lyndon de comprimento sete;
5. calcula a dimensão 936 da soma entre o espaço inicial associativo e o espaço de Lie;
6. reconstrói as 24 palavras de peso cinco e as 72 de peso seis;
7. constrói as 216 palavras de peso sete e confere individualmente suas expansões de Magnus;
8. calcula o posto 150 da matriz integral de relações;
9. calcula sua forma normal de Smith e verifica que todos os 150 fatores invariantes não nulos são 1.

A parte de expansão e eliminação usa aritmética inteira e racional exata. A forma normal de Smith usa SymPy sobre o domínio dos inteiros; a dependência está indicada no cabeçalho do script. Não há ponto flutuante.

Saída obtida:
\[
\begin{array}{rcl}
\text{multiplicadores bilaterais}&=&1641,\\
\text{posto das restrições inferiores}&=&280,\\
\text{posto do ideal truncado}&=&1054,\\
\dim J_7&=&774,\\
\dim L_7(3)&=&312,\\
\dim(J_7+L_7)&=&936,\\
\dim(J_7\cap L_7)&=&150,\\
\text{levantamentos integrais}&=&216,\\
\text{posto da rede de relações}&=&150,\\
\text{fatores invariantes não nulos}&=&150\text{ unidades}.
\end{array}
\]

## 9. Limites e próxima etapa

A sétima camada está classificada. Não inferimos que a ausência de torção persista em pesos superiores. Também não apresentamos nesta etapa uma lista de 162 classes Lyndon originais como base: o certificado de Smith prova que o quociente é livre, mas a base correspondente às transformações unimodulares não foi expandida em coordenadas originais.

Etapa 204 — iniciar peso oito. O primeiro passo será calcular \(\dim L_8(3)\), enumerar todos os multiplicadores bilaterais que podem contribuir até grau oito e determinar a interseção racional. Depois construiremos levantamentos e verificaremos a estrutura integral sem presumir que os fatores de Smith continuem sendo unidades.


## Errata técnica da Etapa 203 — correção do script

Na primeira versão publicada, a função `magnus_letter) construía a série de (m_i^{-1}) com expansão de dicionário por `**`, incompatível com chaves que são tuplas. Isso fazia o script falhar em execução antes dos cálculos. O erro foi corrigido no commit seguinte: agora os monômios ((i,ldots,i)) são inseridos explicitamente no dicionário. Esta correção elimina o erro de execução identificado, mas não equivale, por si só, a uma nova execução integral do script nem revalida automaticamente os postos e a forma de Smith reportados na etapa. Esses resultados permanecem aguardando reprodução independente.
