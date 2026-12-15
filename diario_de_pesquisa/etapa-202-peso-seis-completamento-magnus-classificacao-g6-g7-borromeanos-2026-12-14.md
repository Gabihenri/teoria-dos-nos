# Etapa 202 — Peso seis: completamento de Magnus e classificação de \(G_6/G_7\) — 14/12/2026

## 1. Objetivo

Depois de classificar \(G_5/G_6\), iniciamos o peso seis sem extrapolar o resultado anterior. Calculamos todas as consequências bilaterais dos três relatores que podem contribuir até o grau seis, intersectamos o espaço inicial associativo com a álgebra de Lie livre e construímos levantamentos integrais explícitos.

O resultado desta etapa é:
\[
\boxed{G_6/G_7\cong\mathbb Z^{65}.}
\]

A conclusão é específica para o grupo dos anéis borromeanos e para a apresentação fixada na Etapa 186.

## 2. Dimensão livre de Lie

Pelo teorema de Witt:
\[
\dim L_6(3)
=\frac{1}{6}(3^6-3^3-3^2+3)
=\boxed{116}.
\]
A base de Lyndon de comprimento seis contém 116 elementos.

## 3. Completamento bilateral de Magnus

Seja \(f_i=E(R_i)-1\), truncado no grau seis. Como cada relator começa no grau três, todo produto bilateral que pode contribuir até o grau seis tem a forma:
\[
u f_i v,\qquad |u|+|v|\leq3.
\]

Para cada relator, o número de pares de multiplicadores é:
\[
\sum_{d=0}^{3}(d+1)3^d
=1+6+27+108=142.
\]
Para os três relatores, temos exatamente:
\[
\boxed{3\cdot142=426}
\]
colunas.

As palavras de graus zero a cinco totalizam:
\[
1+3+9+27+81+243=364.
\]
A matriz das restrições inferiores, com 364 linhas e 426 colunas, tem posto racional 68. Portanto, seu núcleo tem dimensão:
\[
426-68=358.
\]

Empurrando esse núcleo para a componente associativa de grau seis, obtemos espaço inicial de dimensão:
\[
\boxed{\dim I^{\mathrm{in}}_6=212}.
\]
Equivalentemente, o posto da matriz que reúne simultaneamente os graus zero a seis é 280, e \(280-68=212\).

A enumeração dos 426 multiplicadores é exaustiva: qualquer multiplicador de grau total pelo menos quatro não pode contribuir no truncamento, pois os relatores têm ordem três.

## 4. Interseção com a álgebra de Lie

A matriz da soma do espaço inicial associativo com \(L_6(3)\) tem dimensão de coluna 277. Assim:
\[
\dim(I^{\mathrm{in}}_6+L_6)=277.
\]
Pela fórmula da dimensão da interseção:
\[
\begin{aligned}
\dim(I^{\mathrm{in}}_6\cap L_6)
&=212+116-277\\
&=\boxed{51}.
\end{aligned}
\]

Esse é o número racional de relações de Lie na sexta camada. Não confundimos o posto associativo 212 com o número de relações de Lie 51.

## 5. Levantamentos efetivos das relações

A Etapa 201 construiu 24 palavras \(W\) do fecho normal cujos termos iniciais são os geradores da rede de relações de peso cinco. Para cada uma das três classes de meridianos, formamos:
\[
[m_k,W],\qquad k=1,2,3.
\]
Temos 72 palavras concretas do fecho normal.

A expansão de Magnus até grau seis confirma:
- todos os termos de graus zero a cinco desaparecem;
- o termo de grau seis é \([X_k,w_5]\), onde \(w_5\) é o termo inicial da palavra \(W\).

Os 72 vetores correspondentes têm posto 51 na base de Lyndon de comprimento seis. Como são termos iniciais de palavras do fecho normal, pertencem ao núcleo integral da aplicação para \(G_6/G_7\).

A comparação racional da seção anterior mostra que sua dimensão coincide com a dimensão completa da interseção de Lie. Logo, eles geram todas as relações racionais de peso seis.

## 6. Certificado integral e ausência de torção

Na matriz integral \(116\times72\) dos 72 vetores em coordenadas de Lyndon, identificamos um menor \(51\times51\) de determinante:
\[
\boxed{+1}.
\]

As linhas selecionadas são os índices:
\[
\begin{gathered}
3,4,10,11,14,15,20,21,29,30,31,32,33,34,36,37,\\
39,40,41,42,43,44,54,55,57,58,61,62,74,75,76,77,\\
78,79,80,81,82,83,84,85,86,87,90,91,92,93,94,95,96,97,98,
\end{gathered}
\]
na enumeração lexicográfica da base de Lyndon de comprimento seis.

As colunas selecionadas são:
\[
\begin{gathered}
0,1,2,3,4,5,6,7,8,9,10,11,14,15,16,17,22,23,24,25,26,27,\\
28,29,30,31,32,33,34,35,38,39,40,41,46,47,48,50,51,52,53,54,\\
55,58,59,62,63,64,65,70,71,
\end{gathered}
\]
na ordenação \(k=1,2,3\), seguida pela ordem dos 24 levantamentos da Etapa 201.

O menor unimodular demonstra que a rede de relações é primitiva em \(\mathcal L_6(\mathbb Z)\). Como ela está contida no núcleo integral e tem o mesmo espaço racional que esse núcleo, os dois coincidem. Não há torção no quociente.

## 7. Teorema obtido

Pela comparação racional de Quillen, o núcleo racional da aplicação da álgebra de Lie livre para a sexta camada é exatamente a interseção calculada na seção 4. A inclusão dos 72 levantamentos no núcleo integral, somada à primitividade certificada na seção 6, dá a igualdade integral.

Portanto:
\[
\boxed{
G_6/G_7\cong\mathbb Z^{116-51}
=\mathbb Z^{65}.
}
\]

## 8. Base explícita de 65 classes

As 51 coordenadas Lyndon usadas como pivôs podem ser eliminadas integralmente. As 65 palavras restantes formam uma base do quociente:
\[
\boxed{
\begin{aligned}
&b_{111112},b_{111113},b_{111122},b_{111133},b_{111212},\\
&b_{111213},b_{111222},b_{111223},b_{111312},b_{111313},\\
&b_{111332},b_{111333},b_{112113},b_{112122},b_{112133},\\
&b_{112212},b_{112213},b_{112222},b_{112223},b_{112232},\\
&b_{112233},b_{113122},b_{113133},b_{113312},b_{113313},\\
&b_{113322},b_{113323},b_{113332},b_{113333},b_{121213},\\
&b_{121222},b_{121223},b_{121313},b_{121332},b_{121333},\\
&b_{122133},b_{122213},b_{122222},b_{122223},b_{122232},\\
&b_{122233},b_{122313},b_{122322},b_{122323},b_{122332},\\
&b_{122333},b_{131332},b_{131333},b_{133222},b_{133223},\\
&b_{133232},b_{133233},b_{133322},b_{133323},b_{133332},\\
&b_{133333},b_{222223},b_{222233},b_{222323},b_{222333},\\
&b_{223233},b_{223323},b_{223333},b_{232333},b_{233333}.
\end{aligned}}
\]
Aqui \(b_w\) é o comutador padrão de Lyndon associado à palavra \(w\), considerado módulo \(G_7\).

## 9. Verificação reproduzível

O script scripts/borromean_g6_filtered_completion.py:
1. reconstrói os relatores exatos;
2. enumera os 426 multiplicadores bilaterais;
3. calcula os postos 68, 280 e 345 por eliminação esparsa exata sobre \(\mathbb Q\);
4. obtém as dimensões 212, 277 e 51;
5. constrói as 24 palavras de peso cinco e seus 72 comutadores com meridianos;
6. verifica as 72 expansões de Magnus até grau seis;
7. constrói a matriz integral \(116\times72\);
8. verifica posto 51 e o menor unimodular;
9. imprime a base de 65 palavras sobreviventes.

A implementação usa somente a biblioteca padrão do Python, com dicionários esparsos e aritmética racional exata. Não usa ponto flutuante nem depende de bibliotecas simbólicas externas.

## 10. Limites e próxima etapa

A sexta camada está classificada. Não inferimos que os padrões de postos ou a ausência de torção persistam em graus superiores.

Etapa 203 — iniciar peso sete. O primeiro passo será calcular a dimensão livre \(L_7(3)\), enumerar todos os multiplicadores bilaterais possíveis até grau sete e determinar a interseção racional com a álgebra de Lie. A estrutura integral será tratada separadamente, por levantamentos e certificados próprios.
