# Auditoria corretiva: figuras de s₂, s₄ e invariância pelo twist — 14/12/2026

**Autor:** Leandro Sabino dos Santos  
**Estado:** correção de registros anteriores; modelo graduado de s₂ e estabilização geométrica de s₂ₙ não demonstrados por aquelas figuras.

## 1. Correção sobre *Khovanov homology and strong inversions*

A leitura da fonte primária mostra:
- A Figura 6 apresenta o tipo D simetricamente bigraduado da curva especial \(s_{4n}(\infty)\), com parâmetro \(n=1\) no caso ilustrado. O texto informa que o número de geradores no idempotente indicado é \(8n\), e que os extremos homológicos e quânticos são normalizados por \(\pm(2n+1)\) e \(\pm(4n+1)\).
- A Figura 7 calcula a graduação associada ao espaço de Floer de dimensão quatro \(\mathrm{HF}(a(0),s_4(\infty))\), conforme o Lema 2.5.
- Portanto, a fonte não fornece, nessas figuras, um tipo D de \(s_2(\infty)\) com doze geradores.

A tabela de doze geradores que apareceu no registro anterior como se fosse o modelo de \(s_2(\infty)\) não está fundamentada nessa fonte. Ela deve ser retirada do cálculo e não pode ser usada para inferir qualquer shift de \(s_2\).

Referência: Kotelskiy, Watson e Zibrowius, *Khovanov homology and strong inversions*, Open Book Series 5 (2022), pp. 223–242, DOI 10.2140/obs.2022.5.223, Figuras 6–7 e Lema 2.5.

## 2. Correção sobre a legenda da Figura 5

A legenda da Figura 5 de *Cosmetic operations and Khovanov multicurves* diz que as curvas \(r_n(0)\) são invariantes pelo Dehn twist que intercambia os dois punctures inferiores. A legenda não enuncia a invariância das curvas \(s_{2n}(0)\).

Consequência lógica: não se pode usar a legenda como prova de invariância de \(s_{2n}(0)\). Tampouco a ausência de menção prova que elas não sejam invariantes. O estado correto é: a invariância das curvas especiais precisa ser estabelecida diretamente a partir dos levantamentos da Figura 5(d), da Figura 14(d) de *Thin links and Conway spheres* e de um representante explícito do twist.

Em particular, o argumento anterior de “suporte disjunto” permanece incompleto até que se mostre, no modelo da esfera pontuada ou no recobrimento, que a curva especial inteira está fora do anel de suporte do twist. A mera impressão visual de que ela fica na região superior não basta.

Referência: Kotelskiy et al., *Cosmetic operations and Khovanov multicurves*, Math. Ann. 389 (2024), 2903–2930, Definição 2.4 e Figura 5, DOI 10.1007/s00208-023-02697-5.

## 3. O que segue válido

1. A matriz do twist horizontal, na convenção adotada, é \(D_0=\begin{pmatrix}1&2\\0&1\end{pmatrix}\).
2. A conjugação por \(J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}\) dá \(JD_0J^{-1}=\begin{pmatrix}1&0\\-2&1\end{pmatrix}\).
3. A família \(s_{2n}(p/q)\) é definida por ação de \(PSL(2,\mathbb Z)\) sobre \(s_{2n}(0)\).
4. Para calcular graduação Khovanov, são necessários os dois arcos parametrizadores, os geradores de interseção e os rótulos dos morfismos. A naturalidade geométrica, isoladamente, não fornece shift absoluto.

## 4. Próximo cálculo confiável

O trabalho deve retornar à definição do lift \(\widetilde s_{2n}(0)\) e à localização exata do anel de suporte do twist no mesmo recobrimento. Para \(n=1\):
- extrair da figura a topologia combinatória da curva, sem inventar coordenadas;
- identificar quais punctures são os dois punctures inferiores permutados;
- determinar se a curva intersecta o anel de suporte;
- se disjunta, provar a invariância por isotopia suportada no complemento; se não, calcular a imagem do lift;
- só depois procurar uma realização de tangle cujo invariante contenha \(s_2\) e construir seu complexo graduado.

Não usar a Figura 6–7 de *Khovanov homology and strong inversions* como modelo de \(s_2\): ela trata de \(s_4\).

## 5. Referências primárias

- Kotelskiy, Watson e Zibrowius, *Khovanov homology and strong inversions*, DOI 10.2140/obs.2022.5.223.
- Kotelskiy et al., *Cosmetic operations and Khovanov multicurves*, DOI 10.1007/s00208-023-02697-5.
- Kotelskiy, Watson e Zibrowius, *Thin links and Conway spheres*, DOI 10.1112/S0010437X24007152.

**Conclusão:** retiramos a falsa identificação da Figura 7 com \(s_2\) e suspendemos a prova de estabilização de \(s_{2n}\) até verificar o suporte no levantamento. Nenhum shift bigradual foi calculado.
