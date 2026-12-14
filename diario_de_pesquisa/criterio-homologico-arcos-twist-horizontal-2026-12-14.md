# Critério homológico para a ação do twist nos arcos parametrizadores — 14/12/2026

**Autor:** Leandro Sabino dos Santos  
**Estado:** fórmula estrutural estabelecida; números de interseção dos arcos da Figura 13(c) ainda não extraídos.

## 1. Novo refinamento: substituir a contagem visual pelo número algébrico de interseção

A pergunta relevante não é apenas se um arco cruza geometricamente o anel do twist, mas qual é sua classe relativa depois da ação. Para isso, use-se homologia relativa.

Seja (S=S^2_{4,*}), seja (P) o conjunto dos punctures que podem servir de extremidades dos arcos parametrizadores, e seja (C\subset S\setminus P) a curva essencial que é o core do twist. Considere um arco próprio orientado \(\alpha\) com extremidades em (P\), transversal a (C\).

A fórmula de transvecção para um Dehn twist em uma superfície orientada é
\[
(T_C)_* [\alpha]=[\alpha]+\varepsilon\,([\alpha]\cdot[C])[C]
\quad\text{em }H_1(S,P;\mathbb Z),
\]
onde \([\alpha]\cdot[C]\) é o número algébrico de interseção e \(\varepsilon=+1\) ou \(-1\) conforme a convenção de twist à direita/esquerda e a orientação escolhida para \(C\).

A fórmula decorre de decompor \(\alpha\) em trechos fora do anel e travessias transversais do anel: cada travessia acrescenta uma volta longitudinal orientada em torno do core; travessias de sinais opostos se cancelam na classe homológica.

## 2. Critério imediato de obstrução

Se
\[
([\alpha]\cdot[C])[C]\ne 0
\quad\text{em }H_1(S,P;\mathbb Z),
\]
então \([T_C(\alpha)]\ne[\alpha]\), logo os arcos não são homólogos relativamente às extremidades e, em particular, não são homotópicos relativamente às extremidades.

A recíproca não vale em geral: interseção algébrica zero não garante isotopia, pois travessias geométricas opostas podem cancelar homologia e ainda deixar informação não abeliana em \(\pi_1\). Portanto, o teste homológico é uma obstrução suficiente, não uma classificação completa.

## 3. Aplicação ao problema Khovanov

A fonte primária estabelece que a parametrização usada para \(\widetilde{Kh}\) consiste nos dois arcos pontilhados da Figura 13(c); as interseções mínimas com esses arcos codificam geradores, e os caminhos entre interseções codificam diferenciais. A Figura 13(d) mostra os arcos no recobrimento, com extremidades nos vértices dos quadrados que representam o puncture especial. A Figura 14(d), por sua vez, mostra os levantamentos das curvas \(s_{2n}(0)\) e \(r_n(0)\), não uma sobreposição explícita dos arcos parametrizadores com o core do twist.

Isso impede atribuir, apenas pela legenda ou pela leitura isolada da Figura 14, os números \([a_j]\cdot[C]\) dos dois arcos. A etapa combinatória correta passa a ser:

1. fixar a identificação de punctures e o core \(C\) do twist horizontal no mesmo modelo da Figura 13(c);
2. orientar cada arco \(a_1,a_2\) e contar suas interseções assinadas com \(C\);
3. calcular \((T_C)_*[a_j]-[a_j]\) pela fórmula acima;
4. se o resultado homológico for zero, prosseguir ao teste não abeliano em \(\pi_1(S,P)\), sem concluir isotopia por homologia.

## 4. O que este critério não resolve

Mesmo que os dois arcos tenham classe relativa alterada, isso ainda não fornece o shift absoluto de \(\delta\). A graduação é calculada a partir dos domínios efetivos entre geradores; a fórmula local da fonte é
\[
\delta(x')-\delta(x)=-2e(\varphi).
\]
Logo, depois de identificar a ação nos arcos, ainda será necessário construir os domínios \(\varphi\), calcular suas medidas de Euler e acompanhar os rótulos dos morfismos da álgebra \(\mathcal B\).

## 5. Classificação do avanço

**Estabelecido:** há um teste homológico explícito e computável para detectar que um arco parametrizador não pode ser isotópico à sua imagem pelo twist.

**Não estabelecido:** os números de interseção assinada dos dois arcos concretos da Figura 13(c); a ação não abeliana completa; a equivalência bigraduada; qualquer valor do shift absoluto.

**Próxima tarefa:** reconstruir o core \(C\) e os dois arcos na mesma carta de \(S^2_{4,*}\), extrair as interseções assinadas e só então decidir se o teste homológico já obstrui a isotopia ou se será necessário calcular palavras em \(\pi_1\).

## Referência

Kotelskiy, A.; Watson, L.; Zibrowius, C., *Thin links and Conway spheres*, Compositio Mathematica 160 (2024), §§5.1 e 6.1, Figuras 13(c)–(d), 14(d), DOI: 10.1112/S0010437X24007152.
