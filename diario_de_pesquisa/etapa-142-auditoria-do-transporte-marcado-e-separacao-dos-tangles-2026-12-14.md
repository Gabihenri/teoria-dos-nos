# Etapa 142 — Auditoria do transporte marcado e separação dos tangles — 14/12/2026

## 1. Objetivo

A Etapa 141 encontrou em Lewark–Zibrowius (2024), §5.2, a convenção de escolher o extremo superior esquerdo como puncture especial \(*\). A pergunta desta etapa é se essa convenção identifica automaticamente um dos quatro pontos de ramificação do nosso modelo de SnapPy/Kang–Rubinstein para a strong inversion do figure-eight.

A resposta, após confrontar as definições dos dois artigos, é: **não automaticamente**. A convenção geométrica está comprovada, mas o transporte até os quatro pontos \(Q_0,Q_2,m_4,m_{11}\) continua sem uma identificação marcada.

## 2. O que Lewark–Zibrowius efetivamente fixam

Em §5.2, Lewark–Zibrowius distinguem:
- a esfera abstrata \(S^2_{4,*}\), usada para as multicurvas;
- a esfera física \(\partial B^3\), com quatro extremos localizados em \(\{\pm e^{\pm i\pi/4}\}\times\{0\}\).

Eles escolhem
\[
(-e^{-i\pi/4},0)
\]
como o ponto especial \(*\), que é o extremo superior esquerdo na figura. Em seguida, identificam as duas esferas usando a identidade no círculo unitário e estendendo o disco unitário à parte frontal da esfera física.

Esse dado é exato e publicado. Não há ambiguidade quanto ao puncture especial **na parametrização de fronteira adotada por Lewark–Zibrowius**.

## 3. O objeto tangle usado no artigo de 2024

É necessário, porém, ler essa convenção junto à definição do tangle tratado no artigo.

Em §3.9, Lewark–Zibrowius definem \(T_K\), o *double tangle* de um nó orientado \(K\), a partir da união de \(K\) com uma longitude zero-framed. Eles observam que a cobertura dupla ramificada de \(B^3\) por esse tangle é o exterior de \(K\#K\), e não o exterior de \(K\) com uma strong inversion escolhida.

Assim:
\[
\Sigma(B^3,T_K)\cong E(K\#K).
\]
Esse é um objeto diferente do tangle \(T_{K,h}\) associado a uma strong inversion de \(K\), cuja cobertura dupla é \(E(K)\).

A convenção noroeste de §5.2 é uma convenção legítima para a parametrização da fronteira usada no artigo e para a definição do invariante homológico ali tratado. Mas a presença dessa convenção não fornece, sozinha, um mapa marcado entre o double tangle \(T_K\) e o tangle quociente \(T_{K,h}\).

## 4. O que KWZ fixam para o tangle de strong inversion

Em *Khovanov homology and strong inversions* (2022), §1, os autores definem o tangle quociente \(T_{K,h}=(B^3,\tau)\) como o quociente do exterior do nó pela involução. A equivalência natural considerada para esses tangles permite homeomorfismos de \((B^3,\tau)\) que preservam a fronteira apenas como conjunto.

Os autores distinguem expressamente essa equivalência da equivalência de tangles *framed*, que fixa a fronteira ponto a ponto. A escolha do representante preferido é feita por condições de fechamento racional:
- \(\tau(0)\) corresponde à cirurgia pela longitude de Seifert;
- \(\tau(\infty)\) corresponde à cirurgia que produz \(S^3\), e \(\tau(\infty)\) é o unknot.

Essas condições fixam o enquadramento necessário às operações de cirurgia e ao cálculo do invariante. Elas não apresentam, no trecho consultado, uma identificação dos quatro extremos com os quatro pontos geométricos do modelo de Lewark–Zibrowius.

O artigo de KWZ também registra duas strong inversions do figure-eight, \(4_1^1\) e \(4_1^2\), com invariantes graduados diferentes. A numeração dos sobrescritos segue Sakuma; não é uma numeração dos extremos nem uma indicação de \(*\).

## 5. Auditoria do arquivo do kht++

O SVG docs/images/4_1-1.svg no repositório kht++ contém um diagrama gerado a partir do caminho de exemplo examples/strong_inversions/2-bridge_knots/4_1-1/4_1-1.svg. O arquivo permite reconhecer a representação diagramática e as setas de orientação, mas não traz uma tabela que associe cada extremo do desenho:
1. a um vértice global de Kang–Rubinstein;
2. a um dos quatro pontos fixos no link cusp;
3. ao ponto \((-e^{-i\pi/4},0)\) da parametrização de Lewark–Zibrowius.

A imagem, isoladamente, não resolve o transporte marcado. A posição gráfica de um extremo no SVG não pode ser identificada com o noroeste do modelo de Lewark–Zibrowius sem uma declaração de como a fronteira do diagrama foi parametrizada.

Também não se deve confundir esse SVG com a página examples/braids/4_1, que é um exemplo de fechamento de uma trança para o nó \(4_1\), e não a página do tangle quociente de uma strong inversion.

## 6. Resultado lógico

A cadeia de inferências válida é:

1. **Demonstrado:** o toro periférico do modelo da Etapa 139, quocientado pela involução, é uma esfera com quatro pontos de ramificação.
2. **Demonstrado:** esses quatro pontos são as imagens de \(Q_0,Q_2,m_4,m_{11}\).
3. **Demonstrado:** Lewark–Zibrowius escolhem o extremo superior esquerdo como \(*\) na sua parametrização padrão da fronteira da bola.
4. **Demonstrado:** o artigo de 2024 trata o double tangle \(T_K\), cuja cobertura dupla é o exterior de \(K\#K\).
5. **Demonstrado:** KWZ tratam \(T_{K,h}\), cujo recobrimento é o exterior de \(K\), e sua equivalência não marcada fixa a fronteira apenas set-wise.
6. **Não demonstrado:** a identificação do extremo noroeste de Lewark–Zibrowius com qualquer um dos quatro pontos \(\pi(Q_0),\pi(Q_2),\pi(m_4),\pi(m_{11})\) do modelo da strong inversion.

Portanto, a Etapa 141 deve ser lida com uma restrição: ela encontrou uma convenção noroeste na tecnologia de multicurvas, mas não provou que o SVG específico ou a parametrização específica de \(T_{4_1,h}\) emprega a mesma identificação marcada.

## 7. Próximo problema concreto

A Etapa 143 deve reconstruir o enquadramento de fronteira do exemplo \(T_{4_1^1}\) ou \(T_{4_1^2}\) diretamente a partir dos dados do artigo KWZ/kht++:
- recuperar o diagrama de entrada e sua palavra de Morse;
- identificar os quatro extremos no diagrama e as duas conexões do eixo;
- determinar qual fechamento racional é chamado \(0\) e qual é chamado \(\infty\);
- construir o mapa da esfera de fronteira desse diagrama para o modelo \(S^2\) com extremos \(\pm e^{\pm i\pi/4}\);
- somente então transportar o extremo noroeste aos pontos fixos do modelo SnapPy/Kang–Rubinstein.

Se o material publicado não determinar o mapa até isotopia relativa aos quatro extremos, o resultado deverá ser uma ambiguidade residual, descrita pelo estabilizador da estrutura marcada, e não uma identificação arbitrária.

## 8. Referências

- L. Lewark e C. Zibrowius, “Rasmussen invariants of Whitehead doubles and other satellites”, *Journal für die reine und angewandte Mathematik* 816 (2024), 241–296, Definition 3.9 e §5.2. https://doi.org/10.1515/crelle-2024-0061
- A. Kotelskiy, L. Watson e C. Zibrowius, “Khovanov homology and strong inversions”, *Open Book Series* 5 (2022), 223–244, §1 e §3. https://doi.org/10.2140/obs.2022.5.223
- Repositório kht++: https://github.com/cbz20/khtpp
- SVG 4_1-1.svg: https://github.com/cbz20/khtpp/blob/main/docs/images/4_1-1.svg
- Diário de pesquisa, Etapas 138–141.
