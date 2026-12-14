# Etapa 86 — Distinção entre equivariância geral e coordenadas de slope — 14/12/2026

## 1. Correção importante da leitura da Etapa 85

A leitura direta da seção 5.1–5.3 de KWZ24 exige separar duas afirmações:

- **Teorema 5.2 (p. 1498):** para todo \(\tau\in\operatorname{Mod}(S^2_4)\), vale
  \[
  \widetilde{\operatorname{Kh}}(\tau(T))=
  \tau(\widetilde{\operatorname{Kh}}(T)),
  \qquad
  \widetilde{\operatorname{BN}}(\tau(T))=
  \tau(\widetilde{\operatorname{BN}}(T)).
  \]
  A formulação usa o grupo de mapeamentos da esfera com quatro punctures, sem escrever o estabilizador do puncture especial.
- **Definição dos slopes na seção 5.3 (p. 1500):** as curvas \(r_n(p/q)\) e \(s_{2n}(p/q)\) são obtidas pela ação de matrizes no grupo \(\operatorname{Mod}(S^2_{4,*})\cong PSL(2,\mathbb Z)\), descrito explicitamente como o grupo de classes que fixam o puncture especial \(*\).

Portanto, uma reparametrização que mova o puncture especial ainda pode ser tratada pela equivariância geral do Teorema 5.2, mas não pode ser identificada sem mais dados com uma transformação de slopes dentro do chart apontado de §5.3. É necessário transportar também o puncture especial e, ao voltar ao chart padrão, especificar a nova identificação.

Fontes:
- KWZ24, §5.1, linhas 1270–1295, especialmente Teorema 5.2 e Remark 5.3: https://www.cambridge.org/core/journals/compositio-mathematica/article/thin-links-and-conway-spheres/7E6B29AF00C22F45123EED9AE7F1EEA8
- KWZ24, §5.3, linhas 1334–1337: mesma fonte.

## 2. Efeito sobre a hipótese da rotação de T_b

A rotação de \(\pi/2\) em §7.8 pode, em princípio, mover o endpoint distinguido. Isso não invalida a construção nem a equivariância do invariante. Invalida, porém, a aplicação automática da matriz \(J\) como transformação de slopes na parametrização apontada original.

Temos de distinguir três operações:
1. rotação espacial do tangle dentro da bola;
2. ação induzida na esfera de quatro punctures e transporte do puncture especial;
3. reexpressão da multicurva no chart padrão \(S^2_{4,*}\), que pode exigir uma identificação adicional.

A Etapa 85 havia formulado a condição “se a rotação não fixa \(*\), não pertence ao grupo de mapeamentos relevante” de maneira excessivamente forte. A correção é: a rotação continua admissível no Teorema 5.2, mas não necessariamente no subgrupo apontado usado para parametrizar slopes. A equivariância geral e o chart de slopes são afirmações diferentes.

## 3. O que ainda sabemos geometricamente

A Figura 13(a) identifica o endpoint especial \(*\) no diagrama de parametrização do tangle de referência; a Figura 13(c) fornece os dois arcos parametrizadores e a Figura 13(d) seu levantamento ao plano. A seção 7.8, por sua vez, afirma apenas que uma cópia de \(T_{4_1}\) é girada por \(\pi/2\) antes da soma vertical. O texto não fornece, por si só, a permutação dos quatro endpoints nem a identificação dos arcos parametrizadores sob essa rotação.

Assim, ainda não está demonstrado que a rotação concreta seja \(J\), \(J^{-1}\), ou uma conjugada. A permutação \((2\;4)\) e a fórmula \(s\mapsto-1/s\) permanecem resultados condicionais do modelo toroidal escolhido na Etapa 85.

## 4. Consequência metodológica

Não devemos tentar inferir a rotação apenas dos slopes tabelados de \(T_{4_1}\) e \(T_b\). O caminho correto é recuperar o diagrama espacial/parametrizado do atlas original e determinar:
- qual endpoint é o especial antes da rotação;
- onde esse endpoint vai depois da rotação;
- como os dois arcos de parametrização são transportados;
- qual identificação reconduz o tangle rotacionado ao chart padrão usado na tabela.

Somente então será legítimo escrever uma matriz de slopes.

## 5. Estado e classificação

- **Fato textual:** Teorema 5.2 usa \(\operatorname{Mod}(S^2_4)\); §5.3 define slopes pelo grupo apontado que fixa \(*\).
- **Correção:** mover o puncture especial não impede a equivariância geral, mas exige cuidado ao comparar coordenadas de slope.
- **Condicional:** \(J\) e \(s\mapsto-1/s\) continuam válidos no chart toroidal padrão da Etapa 85.
- **Não determinado:** ação efetiva da rotação concreta da seção 7.8 sobre os quatro endpoints, os arcos e o puncture especial.

Nenhuma alegação de novidade.
