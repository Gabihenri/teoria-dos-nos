# Bigraduação da multicurva: função nos arcos parametrizadores e deslocamento global

**Autor:** Leandro Sabino dos Santos  
**Data:** 14/12/2026  
**Estado:** consequência direta da Seção 2.3 da fonte primária; aplicação ao twist especial ainda em aberto.

## 1. Definição algébrica exata

Na Seção 2.3 de *Cosmetic operations and Khovanov multicurves*, seja \(G(\gamma)\) o conjunto dos pontos de interseção da multicurva \(\gamma\) com os dois arcos parametrizadores. A bigraduação é uma função
\[
\psi:G(\gamma)\longrightarrow\mathbb Z^2,
\qquad \psi(x)=(q(x),h(x)),
\]
sujeita às condições de compatibilidade que garantem que o diferencial preserve a graduação quântica e aumente a homológica em uma unidade.

Logo, a graduação não é simplesmente um rótulo atribuído à curva como subconjunto da superfície: ela está codificada nos pontos de interseção com os arcos parametrizadores.

## 2. Ambiguidade global

O artigo afirma que, para um tanglo não orientado, a bigraduação é apenas relativa: \(\psi\) está definida até adicionar uma função constante. Uma orientação do tanglo fixa esse deslocamento global.

Assim, há duas perguntas matemáticas distintas:
1. a curva não graduada \(D(\gamma)\) é regularmente homotópica/isotópica a \(\gamma\)?
2. sob uma identificação geométrica entre os conjuntos de interseção com os arcos parametrizadores, as funções \(\psi_D\) e \(\psi\) coincidem, ou diferem por uma constante determinada?

A segunda pergunta exige normalização de orientação e transporte coerente dos arcos e dos pontos de interseção.

## 3. Aplicação a \(\mathbf s_{2n}(0)\)

Mesmo que se prove
\[
D(\mathbf s_{2n}(0))\simeq \mathbf s_{2n}(0)
\]
como curvas imersas, a igualdade graduada não decorre automaticamente. É preciso construir a bijeção entre os pontos de interseção com os arcos parametrizadores antes e depois da ação e comparar os pares \((q,h)\).

O Teorema 2.5 classifica as componentes por tipo, inclinação, comprimento e bigraduação, mas admite deslocamento de bigraduação. Portanto, tipo especial, inclinação zero e comprimento \(2n\) não determinam sozinhos a igualdade graduada.

## 4. Protocolo de cálculo

Para o caso-base \(n=1\):
1. fixar os dois arcos parametrizadores e sua orientação;
2. listar, em ordem, os pontos de interseção de \(\widetilde{\mathbf s}_2(0)\) com os lifts desses arcos;
3. aplicar \(D\) à curva e transportar também os arcos pela ação, ou, alternativamente, fixar os arcos e isotopar a curva;
4. identificar a correspondência de geradores;
5. calcular a diferença de graduação quântica e homológica em cada gerador;
6. verificar se a diferença é uma constante global ou se varia entre geradores.

Se a diferença for constante, ela é o deslocamento global a determinar pela orientação. Se variar entre geradores, a identificação proposta não preserva a estrutura bigraduada.

## 5. Resultado e limite

**Resultado demonstrado:** a bigraduação da multicurva é uma função nos pontos de interseção com os arcos parametrizadores; para tanglos não orientados, há ambiguidade por translação constante, eliminada ao fixar orientação.

**Ainda aberto:** a isotopia não graduada de \(D(\mathbf s_{2n}(0))\), a bijeção dos geradores e o deslocamento graduado correspondente.

## 6. Fonte primária

Kotelskiy, A.; Lidman, T.; Moore, A. H.; Watson, L.; Zibrowius, C. “Cosmetic operations and Khovanov multicurves”. *Mathematische Annalen* 389 (2024), Seção 2.3, pp. 2910–2911, e Teorema 2.5, p. 2912. DOI: https://doi.org/10.1007/s00208-023-02697-5.
