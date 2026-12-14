# Ação do Dehn twist sobre componentes especiais

**Autor:** Leandro Sabino dos Santos  
**Data:** 14/12/2026  
**Estado:** auditoria bibliográfica e redução estrutural; cálculo explícito da órbita especial pendente.

## 1. Dados publicados

Para o invariante \(\widetilde{\mathrm{Kh}}(T)\) de um tangle de Conway apontado, cada componente é de tipo racional \(\mathbf r_n(p/q)\) ou especial \(\mathbf s_{2n}(p/q)\), a menos de deslocamento de bigraduação. Os autores definem ambas as famílias como imagens de \(\mathbf r_n(0)\) e \(\mathbf s_{2n}(0)\) sob a ação de \(\operatorname{Mod}(S^2_{4,*})\cong PSL(2,\mathbb Z)\). Os sistemas locais são triviais.

A legenda da Figura 5 de Kotelskiy–Lidman–Moore–Watson–Zibrowius afirma expressamente que as curvas \(\mathbf r_n(0)\) são invariantes sob o Dehn twist que envolve os dois pontos inferiores. A legenda não faz essa afirmação para \(\mathbf s_{2n}(0)\).

Fonte primária: “Cosmetic operations and Khovanov multicurves”, *Mathematische Annalen* 389 (2024), §2.4, Definition 2.4, Figure 5 e Theorem 2.5. DOI: https://doi.org/10.1007/s00208-023-02697-5.

## 2. O que a classificação permite concluir

A classificação por tipo, inclinação, comprimento e bigraduação não significa que todo elemento do grupo de mapeamento preserve cada representante canônico. A ação é por homeomorfismos da superfície perfurada. Para verificar que uma componente é estabilizada, é necessário comparar a curva resultante com a curva original como objeto geométrico apropriado, não apenas comparar a inclinação.

Se \(\tau\) é o Dehn twist considerado e \(C=\mathbf s_{2n}(0)\), a pergunta precisa é:
\[
\tau(C)\stackrel{?}{\simeq} C
\]
na categoria de curvas imersas usada para o invariante, preservando as estruturas relevantes. O fato de \(\tau\) fixar a inclinação \(0\) não resolve essa igualdade.

A legenda da Figura 5 constitui evidência positiva para \(\mathbf r_n(0)\), mas silêncio quanto a \(\mathbf s_{2n}(0)\) não é prova de não invariância. Não inferimos o resultado apenas pela legenda ou pela aparência do desenho.

## 3. Critério de estabilização da multicurva completa

Se \(\mathcal C=\widetilde{\mathrm{Kh}}(T)\) é uma multicurva finita, então \(\tau\mathcal C=\mathcal C\) exige uma permutação das componentes que preserve:
- tipo racional ou especial;
- inclinação;
- comprimento;
- bigraduação, considerada com a convenção de orientação e deslocamentos globais admissíveis.

Como os sistemas locais das componentes classificadas no Teorema 2.5 são triviais, não há aqui uma representação local adicional a comparar para essas componentes. Isso não elimina a condição de bigraduação.

Para uma ação parabólica não trivial em \(PSL(2,\mathbb Z)\), o conjunto finito de inclinações estabilizado só pode conter o ponto fixo racional da parábola. Portanto, qualquer candidato tem inclinação única. Esse critério é necessário, mas não suficiente: ainda é preciso verificar a órbita geométrica das componentes especiais e as graduações.

## 4. Estado da questão

Não foi demonstrado que \(\mathbf s_{2n}(0)\) seja fixada ou movida pelo Dehn twist específico. Não foi produzido um exemplo de tangle cuja multicurva completa seja estabilizada por esse twist e cuja classe topológica não o seja.

A próxima prova deve trabalhar diretamente com o levantamento de \(\mathbf s_{2n}(0)\) ao recobrimento planar \(\mathbb R^2\setminus\mathbb Z^2\), identificado na Figura 5(d), e calcular a imagem pelo levantamento do Dehn twist. É necessário comparar a classe de imersão/regular homotopia e, depois, a bigraduação. Uma diferença de desenho não basta; uma igualdade de inclinação tampouco.

## 5. Referência

A. Kotelskiy, T. Lidman, A. H. Moore, L. Watson e C. Zibrowius, “Cosmetic operations and Khovanov multicurves”, *Mathematische Annalen* 389 (2024), 2903–2930. DOI: https://doi.org/10.1007/s00208-023-02697-5.
