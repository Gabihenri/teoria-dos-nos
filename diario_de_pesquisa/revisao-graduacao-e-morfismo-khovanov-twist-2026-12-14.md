# Revisão: graduação, morfismos e ação do twist — 14/12/2026

**Autor:** Leandro Sabino dos Santos  
**Estado:** auditoria corretiva; não há cálculo de shift concluído.

## 1. Definição algébrica da graduação (fonte primária)

Em Kotelskiy–Lidman–Moore–Watson–Zibrowius, *Cosmetic operations and Khovanov multicurves*, §2.3, a multicurva \(\Gamma\) é apresentada por um complexo sobre a álgebra \(\mathcal B\), usando os dois arcos pontilhados que parametrizam \(S^2_{4,*}\). Os geradores são os pontos de \(\mathcal G(\Gamma)=\Gamma\cap(a_1\cup a_2)\); caminhos na curva codificam diferenciais.

A graduação da álgebra é
\[
q(D_\bullet)=q(D_\circ)=-2,\qquad
q(S_\bullet)=q(S_\circ)=-1,\qquad h(\alpha)=0.
\]
Se um diferencial contém \(x\xrightarrow{\alpha}y\), então
\[
q(\alpha)+q(y)-q(x)=0,\qquad h(y)-h(x)=1.
\]
Para um tangle não orientado, a graduação da multicurva é relativa, definida a menos de uma constante global; uma orientação fixa essa normalização.

Mais decisivo para o cálculo: a graduação de um gerador de Floer entre duas multicurvas é lida da graduação do morfismo correspondente no complexo de morfismos. Para um morfismo \({}^{b}x\xrightarrow{\alpha}{}^{a}y\),
\[
q(\text{morfismo})=a-b+q(\alpha),
\]
e há fórmula análoga para a graduação homológica. Isso mostra que a graduação não pode ser obtida apenas da posição visual da curva: precisamos dos complexos graduados e dos rótulos algébricos dos morfismos.

## 2. Consequência para o twist

A definição de \(s_{2n}(0)\) como classe de curva, mesmo acompanhada de seu lift, não especifica por si só:
- um complexo graduado \(X\) que realize a componente;
- a graduação dos geradores de \(X\);
- a identificação de geradores induzida pelo twist;
- os rótulos \(\alpha\in\mathcal B\) dos morfismos correspondentes.

Portanto, o argumento de suporte disjunto não determina o shift absoluto. Tampouco, sem uma identificação explícita dos geradores e diferenciais, demonstra a preservação das diferenças relativas da graduação na apresentação parametrizada.

A naturalidade da multicurva sob a ação do grupo de mapeamento garante a transformação geométrica do invariante, mas não fornece automaticamente uma identificação graduada canônica com shift zero. A classificação de componentes no Teorema 2.5 é explicitamente “up to some bigrading shift”.

## 3. Correção de estado

A conclusão anterior de que “os dados de graduação relativos são preservados pelo suporte disjunto” deve ser tratada como **não demonstrada**. O que permanece estabelecido geometricamente é a afirmação de estabilização apenas se o representante de twist usado tiver sido efetivamente provado identidade numa vizinhança da curva. Esse fato geométrico não substitui o cálculo algébrico da graduação.

Também não se deve inferir da legenda da Figura 5 que \(s_{2n}(0)\) é ou não é invariante: a legenda afirma explicitamente a invariância de \(r_n(0)\), mas não enuncia o resultado para \(s_{2n}(0)\). A imagem esquemática não autoriza completar essa lacuna.

## 4. Programa de cálculo correto

Para \(n=1\), primeiro obter um tangle explícito \(T\) cuja multicurva contenha \(s_2(0)\), e construir o complexo reduzido \(X\) sobre \(\mathcal B\) a partir do diagrama de tangle. Em seguida:

1. reduzir \(X\) por equivalências homotópicas graduadas, sem descartar os shifts;
2. identificar o summand/componente que corresponde a \(s_2(0)\);
3. escrever todos os geradores e diferenciais com rótulos em \(\mathcal B\);
4. construir a ação induzida do twist no modelo algébrico ou uma equivalência explícita entre os complexos;
5. comparar os graus dos geradores sob essa equivalência.

Se a equivalência for homogênea, o grau de um gerador-base determina o shift da componente. Só depois de verificar o modelo para \(s_2\) será legítimo formular uma conjectura para \(s_{2n}\).

## 5. Fontes

- Kotelskiy, Lidman, Moore, Watson e Zibrowius, *Cosmetic operations and Khovanov multicurves*, §2.1–2.3, Definição 2.4 e Teorema 2.5, DOI 10.1007/s00208-023-02697-5.
- Kotelskiy, Watson e Zibrowius, *Thin links and Conway spheres*, §§5–6, DOI 10.1112/S0010437X24007152.

**Resultado desta auditoria:** temos a fórmula algébrica que determina a graduação, mas não os dados do complexo graduado de \(s_2(0)\). O shift e até a preservação relativa na identificação parametrizada permanecem em aberto neste estágio.
