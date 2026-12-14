# Leitura combinatória da Figura 5(d): curva especial versus racional

**Autor:** Leandro Sabino dos Santos  
**Data:** 14/12/2026  
**Estado:** observações diretamente verificadas na figura publicada; reconstrução coordenada e conclusão de isotopia ainda abertas.

## 1. Leitura direta da fonte

A inspeção da página 2912 do artigo de Kotelskiy–Lidman–Moore–Watson–Zibrowius mostra, na Figura 5(d), duas configurações de levantamentos distintas:

- \(\widetilde{\mathbf r}_n(0)\): fileira inferior, com blocos marcados por \(n\) punctures;
- \(\widetilde{\mathbf s}_{2n}(0)\): fileira superior, com blocos marcados por \(2n\) punctures e uma conexão central entre os trechos.

A Figura 5(a), para \(n=1\), também mostra que \(\mathbf s_2(0)\) já possui uma configuração de conexão/auto-interação distinta da curva racional \(\mathbf r_1(0)\). Portanto, a curva especial não é obtida apenas duplicando a curva racional sem alterar a configuração de arcos.

## 2. Ação linear nos vetores

Para qualquer vetor de deslocamento \(v=(\Delta x,\Delta y)\),
\[
D(v)=(\Delta x+2\Delta y,\Delta y).
\]
Em particular, para dois pontos \(P=(x_1,y_1)\) e \(Q=(x_2,y_2)\),
\[
x(DQ)-x(DP)=(x_2-x_1)+2(y_2-y_1).
\]
Assim, a transformação preserva a coordenada vertical e altera a separação horizontal entre pontos em alturas diferentes. Uma representação exata do levantamento de \(\widetilde{\mathbf s}_{2n}(0)\) permitiria testar como essa alteração afeta a ordem dos encontros com os punctures e os arcos parametrizadores.

A inclinação de um vetor não vertical transforma-se por
\[
t\mapsto \frac{t}{1+2t},
\]
e a inclinação zero é fixa. Isso, isoladamente, não garante isotopia da curva imersa.

## 3. O que a figura permite afirmar

A figura permite identificar a organização em blocos de punctures e a conexão central do levantamento especial. Ela não fornece uma lista de coordenadas, uma parametrização por segmentos, nem a ordem completa dos pontos de interseção com os arcos parametrizadores. Logo, não é legítimo extrair dela coordenadas exatas ou declarar uma isotopia por inspeção visual.

O fato de a legenda destacar a invariância de \(\mathbf r_n(0)\), mas não de \(\mathbf s_{2n}(0)\), também não é uma prova de não invariância da curva especial.

## 4. Diagnóstico e próximo passo

Para \(n=1\), precisamos de uma descrição combinatória explícita de \(\widetilde{\mathbf s}_2(0)\): sequência ordenada de punctures, segmentos/arcos entre eles, conectividade dos dois blocos e identificação dos lados da conexão central. Com esses dados, podemos:
1. aplicar \(D\) à sequência de vértices;
2. comparar a sequência de punctures atravessados e os números de rotação dos laços;
3. testar isotopia regular no plano perfurado;
4. somente se houver isotopia, comparar a decoração bigraduada.

Sem a parametrização combinatória, uma simulação com coordenadas aproximadas da imagem não seria uma prova.

## 5. Fonte primária

Kotelskiy, A.; Lidman, T.; Moore, A. H.; Watson, L.; Zibrowius, C. “Cosmetic operations and Khovanov multicurves”. *Mathematische Annalen* 389 (2024), p. 2912, Figura 5 e Definição 2.4. DOI: https://doi.org/10.1007/s00208-023-02697-5. PDF: https://link.springer.com/content/pdf/10.1007/s00208-023-02697-5.pdf.
