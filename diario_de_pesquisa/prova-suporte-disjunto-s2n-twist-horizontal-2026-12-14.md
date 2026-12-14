# Suporte do twist horizontal e invariância geométrica de s_{2n}(0) — 14/12/2026

**Autor:** Leandro Sabino dos Santos  
**Estado:** argumento geométrico estabelecido no modelo diagramático padrão; não determina, por si só, o shift bigradual de Khovanov.

## 1. Configuração topológica

Considere a parametrização de \(S^2_{4,*}\) usada na definição das multicurvas Khovanov. Na Figura 14 de Kotelskiy–Watson–Zibrowius, a esfera é desenhada com um equador \(E\) que separa:
- o puncture especial \(*\) e um puncture ordinário na região superior;
- os dois punctures ordinários inferiores na região inferior.

A curva especial \(s_{2n}(0)\), nos modelos exibidos para \(n=1,2,3\), está inteiramente na região superior: seus ramos e laços não atravessam o equador. A Figura 14(d) registra o padrão dos levantamentos para \(n\) geral, com os punctures especiais representados por quadrados marcados e os demais por pontos da rede.

O Dehn twist horizontal considerado é o twist em torno da classe do equador, isto é, a classe que separa os dois punctures inferiores dos dois superiores. Escolha um representante \(D_0\) cujo suporte esteja contido em um anel aberto \(A\) suficientemente estreito em torno de \(E\).

## 2. Lema de suporte

**Lema.** Seja \(\gamma\) uma curva imersa representada inteiramente em uma das componentes de \(S^2_{4,*}\setminus E\). Então o representante \(D_0\) acima fixa \(\gamma\) ponto a ponto.

**Prova.** Como \(\gamma\) é compacta e disjunta de \(E\), existe um anel aberto \(A\) em torno de \(E\) disjunto de \(\gamma\). Escolha o representante do Dehn twist com suporte em \(A\). Fora de \(A\), esse representante é a identidade; logo sua restrição a \(\gamma\) é a identidade. \(\square\)

## 3. Aplicação à família especial

Na representação superior da Figura 14(a)–(c), \(s_2(0),s_4(0),s_6(0)\) satisfazem a hipótese do lema. Portanto, para esses modelos, a ação do twist horizontal é literalmente trivial sobre os representantes desenhados, e em particular
\[
D_0(s_{2n}(0))=s_{2n}(0)
\]
como classe de isotopia sempre que o padrão geral de \(s_{2n}(0)\) é tomado na mesma região superior, como prescrito pela construção da Figura 14.

A razão pela qual a legenda da Figura 5 destaca \(r_n(0)\) é compatível com essa distinção: a família \(r_n(0)\) está na região inferior e sua invariância não decorre de suporte disjunto do anel em torno do equador; para ela é necessário um argumento adicional. Não se deve transferir esse argumento especial para \(s_{2n}(0)\).

## 4. O que foi e o que não foi concluído

**Concluído geometricamente:** com a escolha padrão do representante do twist, a família especial desenhada na região superior é fixa ponto a ponto, pois o suporte pode ser escolhido no anel equatorial disjunto da curva.

**Não concluído:** isso não prova que a ação induzida nos arcos parametrizadores da construção Khovanov seja literalmente a identidade, nem fixa automaticamente o shift absoluto da bigraduação. A naturalidade do invariante garante compatibilidade da ação topológica, mas a comparação graduada ainda requer acompanhar os dois arcos parametrizadores, os geradores e os rótulos dos morfismos.

Também não se conclui invariância de \(r_n(0)\) pelo mesmo argumento: seus representantes estão na região inferior e podem encontrar o anel de suporte.

## 5. Referências primárias

1. A. Kotelskiy, L. Watson e C. Zibrowius, *Thin links and Conway spheres*, Compositio Math. 160 (2024), Figura 14 e §5.3, DOI: 10.1112/S0010437X24007152. A Figura 14 mostra \(s_{2n}(0)\) na região superior, \(r_n(0)\) na inferior, e os respectivos levantamentos.
2. A. Kotelskiy et al., *Cosmetic operations and Khovanov multicurves*, Math. Ann. 389 (2024), Definição 2.4 e Figura 5, DOI: 10.1007/s00208-023-02697-5. A legenda declara explicitamente a invariância de \(r_n(0)\) sob o twist que intercambia os punctures inferiores.
3. Kotelskiy–Watson–Zibrowius, *Thin links and Conway spheres*, Teorema 5.2: naturalidade de \(\widetilde{\mathrm{Kh}}\) sob a ação de \(\operatorname{Mod}(S^2_4)\).

**Próxima etapa:** determinar a ação induzida sobre os arcos parametrizadores da construção Khovanov e comparar os rótulos dos geradores para decidir se o isomorfismo graduado tem shift absoluto zero.
