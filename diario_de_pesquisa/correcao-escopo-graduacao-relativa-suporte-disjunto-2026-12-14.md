# Correção de escopo: graduação relativa e suporte disjunto — 14/12/2026

**Autor:** Leandro Sabino dos Santos  
**Estado:** correção de escopo baseada em auditoria cruzada das entradas anteriores; shift absoluto e comparação global permanecem em aberto.

## 1. Motivação da correção

As entradas *Graduação relativa e shift absoluto sob o twist horizontal* e *Revisão: graduação, morfismos e ação do twist* não devem ser lidas como se o suporte disjunto já demonstrasse a preservação de todas as diferenças de graduação entre os geradores da apresentação Khovanov. A segunda entrada é a auditoria corretiva mais restritiva e está correta quanto a esse limite.

A afirmação de preservação local só é válida para domínios de conexão efetivamente contidos na vizinhança onde o representante do twist é identidade. Não foi demonstrado que todos os domínios necessários para comparar todos os geradores tenham essa propriedade.

## 2. Fato bibliográfico confirmado

Em *Cosmetic operations and Khovanov multicurves*, §2.3, a bigraduação é uma função nos geradores definidos pelas interseções com os dois arcos parametrizadores. Para um tangle não orientado, essa bigraduação é definida apenas relativamente: a função pode ser alterada pela adição de uma constante global. Uma orientação do tangle fixa esse shift global. O Teorema 2.5 classifica componentes apenas até shift de bigraduação.

Esse fato tem duas consequências distintas:

1. Sem orientação e convenção de normalização, não há um valor absoluto canônico a comparar.
2. Mesmo depois de escolher orientação, ainda é necessário calcular a identificação dos geradores e dos diferenciais para determinar o shift induzido pelo twist.

A ambiguidade de normalização não demonstra que o shift geométrico seja não nulo; tampouco permite concluir que seja zero.

## 3. Alcance exato do argumento de suporte

Se (D) é identidade numa vizinhança (U) da imagem de (gamma=s_{2n}(0)), então ficam fixados ponto a ponto a curva, seus germes e qualquer domínio geométrico inteiramente contido em (U).

Isso não resolve, por si só, a comparação da apresentação Khovanov na parametrização fixa:
- os geradores são interseções com os arcos parametrizadores, não pontos escolhidos independentemente desses arcos;
- os arcos podem sair de (U) e ser movidos por (D);
- os domínios que conectam geradores podem atravessar regiões fora de (U);
- a graduação quântica e a homológica dependem da apresentação graduada, não apenas da igualdade da imagem da curva.

Portanto, não se pode inferir preservação global das diferenças relativas a partir da identidade local na curva.

## 4. Estado corrigido das conclusões

**Demonstrado geometricamente, sob a identificação do mapping class:** o representante escolhido fixa (s_{2n}(0)) ponto a ponto por suporte disjunto.

**Demonstrado pela literatura:** a bigraduação é atribuída aos geradores determinados pelos arcos parametrizadores; para tangles não orientados ela é apenas relativa, e a orientação fixa a normalização global.

**Válido apenas localmente:** qualquer domínio de conexão inteiramente contido na região onde (D) é identidade conserva sua geometria e sua medida de Euler.

**Não demonstrado:** preservação de todas as diferenças de graduação na apresentação fixa; shift absoluto nulo; equivalência bigraduada de grau zero.

## 5. Próximo cálculo legítimo

O avanço deve começar por fixar um tangle orientado (T) que realize a componente especial, a parametrização por dois arcos (a_1,a_2) e as convenções de normalização. Em seguida, deve-se:

1. descrever explicitamente (D(a_1),D(a_2)) e suas interseções mínimas com (s_{2n}(0));
2. estabelecer uma bijeção entre os geradores antes e depois do twist;
3. calcular os domínios/rótulos algébricos que conectam cada par correspondente;
4. comparar as graduações homológica e quântica de um gerador-base e verificar que a diferença obtida é constante nos demais geradores;
5. somente então declarar o shift da equivalência.

Sem esses dados, atribuir um número ao shift seria especulativo.

## Referências

- Kotelskiy, T.; Lidman, T.; Moore, A. H.; Watson, L.; Zibrowius, C., *Cosmetic operations and Khovanov multicurves*, §2.3, Definição 2.4 e Teorema 2.5, DOI: 10.1007/s00208-023-02697-5.
- Kotelskiy, A.; Watson, L.; Zibrowius, C., *Thin links and Conway spheres*, §§5.1 e 6.1, Lemas 6.1–6.2, DOI: 10.1112/S0010437X24007152.

**Correção final:** a invariância geométrica da curva não resolve a invariância graduada. O resultado relativo global e o shift absoluto permanecem em aberto; apenas a preservação de domínios locais contidos na vizinhança fixa está justificada.
