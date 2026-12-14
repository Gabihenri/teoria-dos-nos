# Graduação relativa e shift absoluto sob o twist horizontal — 14/12/2026

**Autor:** Leandro Sabino dos Santos  
**Estado:** redução estrutural demonstrada sob a ação natural em multicurvas bigraduadas; shift absoluto ainda não calculado.

## 1. O que a literatura efetivamente define

Em *Cosmetic operations and Khovanov multicurves*, §2.3, a bigraduação de uma multicurva \(\Gamma\) é uma função
\[
\psi:\mathcal G(\Gamma)\longrightarrow\mathbb Z^2,
\]
onde \(\mathcal G(\Gamma)\) é o conjunto de interseções de \(\Gamma\) com os dois arcos parametrizadores. A compatibilidade exige que os diferenciais preservem a graduação quântica e aumentem a homológica em uma unidade. Para tangles não orientados, a bigraduação é apenas relativa: \(\psi\) é determinada a menos de adição de uma função constante. Uma orientação fixa o shift global.

O Teorema 2.5 classifica as componentes de \(\widetilde{Kh}(T)\) por tipo, inclinação, comprimento e bigraduação, mas explicitamente **até um shift de bigraduação**. Fonte: Kotelskiy et al., *Cosmetic operations and Khovanov multicurves*, §2.3, Teorema 2.5, DOI 10.1007/s00208-023-02697-5.

## 2. Efeito do representante de suporte disjunto

Considere uma curva especial \(\gamma=s_{2n}(0)\) e um representante de \(D\) que seja identidade em uma vizinhança aberta \(N(\gamma)\). A aplicação fixa ponto a ponto:
- a imersão e seus ramos;
- os pontos duplos e suas incidências;
- os segmentos de curva contidos em \(N(\gamma)\);
- os domínios locais de conexão inteiramente contidos em \(N(\gamma)\), incluindo suas medidas de Euler e cantos.

A fórmula Khovanov da Seção 6.1 de *Thin links and Conway spheres* é
\[
\delta(x')-\delta(x)=-2e(\varphi).
\]
Logo, para quaisquer dois geradores cuja comparação seja realizada por um domínio local transportado dentro de \(N(\gamma)\), a diferença de graduação é preservada. Os rótulos locais de diferenciais também permanecem iguais, pois o difeomorfismo é identidade em toda a região onde os caminhos relevantes são realizados.

Isso dá a invariância dos **dados relativos locais** da curva. O argumento não depende de escolher coordenadas ou de reconstruir uma palavra de grupo livre.

## 3. O que não segue

A função \(\psi\) é definida nos pontos de interseção com os arcos parametrizadores, não apenas nos pontos geométricos da curva. O representante de \(D\) pode mover esses arcos. Portanto, para comparar os complexos apresentados na parametrização fixa, ainda é preciso identificar os pontos de interseção e os caminhos correspondentes.

Mesmo quando todas as diferenças entre geradores são preservadas, duas funções de graduação que têm as mesmas diferenças podem diferir por uma constante em cada componente conexa do grafo de geradores/diferenciais. A literatura confirma que esse shift global é precisamente a ambiguidade para tangles não orientados.

Assim, a conclusão rigorosa é:
- a ação preserva a curva imersa subjacente;
- preserva os dados locais e as diferenças de graduação transportadas junto à curva;
- a possível diferença restante é um shift global (em cada componente), cuja normalização absoluta requer orientação e identificação dos arcos.

Não afirmamos que o shift absoluto seja zero. Também não afirmamos que haja shift não nulo.

## 4. Consequência para o problema

A pergunta sobre estabilização deve ser dividida:

1. **Estabilizador geométrico:** o twist horizontal fixa \(s_{2n}(0)\) como imersão, pelo representante de suporte disjunto.
2. **Estabilizador relativamente bigraduado:** os dados de graduação relativos transportados pela ação são preservados.
3. **Estabilizador absolutamente bigraduado:** resta determinar a constante global na normalização induzida pela orientação do tangle e pela parametrização fixa.

Esta redução é mais forte que a conclusão anterior de que seria necessário recalcular todos os domínios locais: sob o representante identidade perto da curva, os domínios locais não mudam. O cálculo que falta é a identificação/normalização global dos geradores pelos dois arcos.

## 5. Próximo cálculo verificável

Para resolver o shift absoluto, fixar:
- a orientação do tangle que produz a componente \(s_{2n}(0)\);
- o gerador-base correspondente a uma interseção com cada arco;
- a convenção de origem da graduação homológica e quântica;
- a identificação entre os geradores após o transporte de ambos os arcos por \(D\).

Então comparar a graduação de um único gerador-base. Como as diferenças relativas já são preservadas, esse único valor determina a constante global em cada componente, desde que o grafo de geradores/diferenciais seja conexo. A conectividade deve ser verificada para a componente em questão, não presumida.

## 6. Referências primárias

- Kotelskiy et al., *Cosmetic operations and Khovanov multicurves*, §2.3 e Teorema 2.5, DOI 10.1007/s00208-023-02697-5.
- Kotelskiy, Watson e Zibrowius, *Thin links and Conway spheres*, §§5.1 e 6.1, especialmente a parametrização por dois arcos e Lema 6.1, DOI 10.1112/S0010437X24007152.

**Conclusão:** a parte relativa da graduação é transportada sem alteração quando o twist é representado por identidade numa vizinhança da curva. O único dado graduado ainda não determinado é a constante absoluta, a ser fixada por orientação e por um gerador-base. Nenhum valor de shift é conjecturado neste registro.
