# Etapa 91 — Inspeção do diagrama publicado de T_b — 14/12/2026

## 1. Fonte visual primária

Foi inspecionada a página impressa 1519 de Kotelskiy–Watson–Zibrowius, *Thin links and Conway spheres*, PDF integral, página 53 (índice zero-based). A Tabela 2 apresenta os diagramas de \(T_a\) e \(T_b\), os invariantes de Khovanov e os espaços de fillings finitos.

A legenda informa que os cálculos foram feitos com o programa citado pelos autores e que os dados brutos e as orientações de tangle usadas para fixar a graduação absoluta \(\delta\) estão em KWZ21a.

Fonte: https://www.cambridge.org/core/services/aop-cambridge-core/content/view/7E6B29AF00C22F45123EED9AE7F1EEA8/S0010437X24007152a.pdf/thin_links_and_conway_spheres.pdf
Página impressa 1519, Tabela 2.

## 2. Dados legíveis para T_b

A tabela apresenta:
\[
\widetilde{Kh}(T_b)=
\left\{
\begin{aligned}
&s_4(\infty): 4\delta_-^{11/2}+12\delta_-^{9/2}+8\delta_-^{7/2},\\
&s_4(4): \delta_{|}^{3}+\delta_{|}^{4},\\
&r_1(15/4):\delta_{|}^{3}
\end{aligned}
\right.
\]
e
\[
\Theta_{Kh}(T_b)=\varnothing.
\]
A notação foi transcrita da tabela; ela não é usada aqui para inferir uma rotação ou uma marcação de fronteira.

## 3. O que o desenho acrescenta

A tabela fornece uma representação diagramática do tangle final \(T_b\), permitindo uma comparação visual com a apresentação combinatória reconstruída do atlas kht++. Isso é evidência visual adicional sobre o tangle final, não uma descrição completa da construção por rotação.

O parágrafo de §7.8 na página anterior diz que \(T_b\) é a soma de duas cópias de \(T_{4_1}\), com uma girada por \(\pi/2\). A figura da Tabela 2 não desenha a operação em duas etapas, não marca os endpoints da cópia antes da rotação, não marca o eixo e não identifica o puncture especial da parametrização Khovanov.

Portanto, o desenho não seleciona sozinho uma das oito bijeções de endpoints compatíveis com os pareamentos Morse, nem determina a classe de mapeamento em \(\operatorname{Mod}(S^2_{4,*})\).

## 4. Relação com a reconstrução kht++

Permanece confirmado, pela reconstrução da palavra Morse nas Etapas 72–73, que:
- \(T_{4_1}\) tem pareamento superior-superior e inferior-inferior;
- \(T_b\) tem pareamento superior-inferior, com índices da esquerda para a direita.

Esses pareamentos são combinatórios e independem da leitura visual da tabela. O diagrama publicado de \(T_b\) não deve ser usado para atribuir rótulos \(A_3,B_2,C_2,C_3,D_2,E_2,E_3\) sem uma correspondência documentada entre as duas apresentações.

## 5. Próximo passo

A referência indicada na legenda, KWZ21a, é a fonte prioritária para verificar se há diagramas completos, orientações e dados de entrada adicionais para os dois tangles. Deve-se procurar especificamente uma figura ou arquivo que documente a construção de \(T_b\) a partir de \(T_{4_1}\), e não apenas os resultados finais de kht++.

## 6. Classificação

- **Confirmado na fonte primária:** Tabela 2 desenha \(T_b\) e registra seus invariantes.
- **Confirmado na legenda:** orientações e dados brutos estão em KWZ21a.
- **Não mostrado pela Tabela 2:** eixo da rotação, mapa dos endpoints antes/depois e transporte do puncture especial.
- **Não determinado:** matriz de slopes da rotação efetiva.
- **Sem alegação de novidade.**
